#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Imprint installer: install the Imprint skill and managed persona block into any supported agent.

Standard library only, Python 3.8+. Reads agents.json next to this file.

  python3 imprint.py setup      [--client ID ...] [--dry-run] [--yes] [--force]
  python3 imprint.py doctor     [--client ID ...] [--json]
  python3 imprint.py uninstall  [--client ID ...] [--yes]
  python3 imprint.py clients
"""
import argparse
import datetime
import hashlib
import json
import os
import shutil
import stat
import sys

VERSION = "2.4.0"
HERE = os.path.dirname(os.path.abspath(__file__))
AGENTS_FILE = os.path.join(HERE, "agents.json")
SKILLS_SRC = os.path.join(HERE, "skills")
PERSONA_SRC = os.path.join(HERE, "persona", "IMPRINT.md")
BEGIN, END = "<!-- imprint:begin", "<!-- imprint:end -->"


class Context:
    def __init__(self, home=None, platform=None):
        self.home = os.path.abspath(home or os.path.expanduser("~"))
        self.platform = platform or sys.platform
        env = os.environ
        if self.platform == "win32":
            self.appdata = env.get("APPDATA") if not home else os.path.join(self.home, "AppData", "Roaming")
            self.appdata = self.appdata or os.path.join(self.home, "AppData", "Roaming")
            self.xdg_config = self.appdata
        else:
            self.xdg_config = (env.get("XDG_CONFIG_HOME") if not home else None) or os.path.join(self.home, ".config")
            self.appdata = self.xdg_config
        self.imprint_home = os.path.join(self.home, ".imprint")
        self.manifest_path = os.path.join(self.imprint_home, "installed.json")

    def resolve(self, template):
        if not template:
            return None
        p = template.replace("{home}", self.home).replace("{appdata}", self.appdata).replace("{xdg_config}", self.xdg_config)
        return os.path.normpath(p)


def load_agents():
    with open(AGENTS_FILE, encoding="utf-8") as f:
        return json.load(f)["agents"]


def agent_paths(agent, ctx):
    spec = dict(agent)
    override = (agent.get("paths") or {}).get("win32" if ctx.platform == "win32" else "darwin" if ctx.platform == "darwin" else "linux")
    if override:
        spec.update(override)
    return {
        "marker": ctx.resolve(spec.get("marker")),
        "skills_dir": ctx.resolve(spec.get("skills_dir")),
        "persona_file": ctx.resolve(spec.get("persona_file")),
    }


def detected(agent, ctx):
    p = agent_paths(agent, ctx)
    return bool(p["marker"]) and os.path.isdir(p["marker"])


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha_tree(path):
    h = hashlib.sha256()
    for root, dirs, files in os.walk(path):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for name in sorted(files):
            if name.endswith(".pyc"):
                continue
            full = os.path.join(root, name)
            h.update(os.path.relpath(full, path).replace(os.sep, "/").encode("utf-8"))
            h.update(b"\0")
            h.update(sha_file(full).encode("ascii"))
            h.update(b"\n")
    return h.hexdigest()


def make_writable(path):
    try:
        os.chmod(path, os.stat(path).st_mode | stat.S_IWUSR)
    except OSError:
        pass


def make_dirs_writable(path):
    for root, _, _ in os.walk(path):
        make_writable(root)


def remove_tree(path):
    for root, _, files in os.walk(path):
        make_writable(root)
        for name in files:
            make_writable(os.path.join(root, name))
    shutil.rmtree(path)


def source_skills():
    out = []
    for name in sorted(os.listdir(SKILLS_SRC)):
        d = os.path.join(SKILLS_SRC, name)
        if os.path.isdir(d) and os.path.exists(os.path.join(d, "SKILL.md")):
            out.append(name)
    return out


def persona_block(ctx, skills_dir):
    with open(PERSONA_SRC, encoding="utf-8") as f:
        body = f.read().strip()
    body = body.replace("{skills_dir}", skills_dir or "<your agent's skills folder>").replace("{imprint_home}", ctx.imprint_home)
    return "%s v%s -->\n%s\n%s" % (BEGIN, VERSION, body, END)


def split_block(text):
    i = text.find(BEGIN)
    if i < 0:
        return text, "", ""
    j = text.find(END, i)
    if j < 0:
        return text, "", ""
    j += len(END)
    return text[:i], text[i:j], text[j:]


def load_manifest(ctx):
    if os.path.exists(ctx.manifest_path):
        with open(ctx.manifest_path, encoding="utf-8") as f:
            return json.load(f)
    return {"version": VERSION, "clients": {}}


def save_manifest(ctx, m):
    os.makedirs(ctx.imprint_home, exist_ok=True)
    with open(ctx.manifest_path, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)


def backup(ctx, client_id, path):
    if not os.path.exists(path):
        return None
    bdir = os.path.join(ctx.imprint_home, "backups", client_id)
    os.makedirs(bdir, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = os.path.join(bdir, "%s.%s" % (os.path.basename(path), stamp))
    shutil.copy2(path, dest)
    return dest


def plan_client(agent, ctx, manifest):
    p = agent_paths(agent, ctx)
    cid = agent["id"]
    rec = manifest["clients"].get(cid, {})
    steps = []
    if not p["skills_dir"]:
        steps.append(("manual", "skills", agent.get("notes", "copy skills/imprint by hand")))
    else:
        for name in source_skills():
            dest = os.path.join(p["skills_dir"], name)
            src_sha = sha_tree(os.path.join(SKILLS_SRC, name))
            if not os.path.exists(dest):
                steps.append(("create", "skill", dest, src_sha))
            else:
                ours = rec.get("skills", {}).get(name)
                cur = sha_tree(dest)
                if cur == src_sha:
                    steps.append(("keep", "skill", dest, src_sha))
                elif ours and ours.get("sha") == cur:
                    steps.append(("update", "skill", dest, src_sha))
                else:
                    steps.append(("conflict", "skill", dest, src_sha))
    if not p["persona_file"]:
        steps.append(("manual", "persona", agent.get("notes", "paste persona/IMPRINT.md into the agent's rules")))
    else:
        block = persona_block(ctx, p["skills_dir"])
        if os.path.exists(p["persona_file"]):
            with open(p["persona_file"], encoding="utf-8", errors="replace") as f:
                text = f.read()
            _, old, _ = split_block(text)
            if old == block:
                steps.append(("keep", "persona", p["persona_file"]))
            elif old:
                steps.append(("replace-block", "persona", p["persona_file"]))
            else:
                steps.append(("append-block", "persona", p["persona_file"]))
        else:
            steps.append(("create", "persona", p["persona_file"]))
    return p, steps


def apply_plan(agent, p, steps, ctx, manifest, force):
    cid = agent["id"]
    rec = manifest["clients"].setdefault(cid, {"skills": {}, "persona": None, "installed_at": None})
    for s in steps:
        act, kind = s[0], s[1]
        if kind == "skill":
            dest, src_sha = s[2], s[3]
            name = os.path.basename(dest)
            if act in ("create", "update") or (act == "conflict" and force):
                if os.path.exists(dest):
                    backup_dir = os.path.join(ctx.imprint_home, "backups", cid, "skills")
                    os.makedirs(backup_dir, exist_ok=True)
                    shutil.move(dest, os.path.join(backup_dir, "%s.%s" % (name, datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))))
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copytree(os.path.join(SKILLS_SRC, name), dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
                make_dirs_writable(dest)
                rec["skills"][name] = {"path": dest, "sha": src_sha}
            elif act == "keep":
                rec["skills"][name] = {"path": dest, "sha": src_sha}
        elif kind == "persona" and act != "manual":
            path = s[2]
            block = persona_block(ctx, p["skills_dir"])
            if act == "keep":
                rec["persona"] = {"path": path, "sha": hashlib.sha256(block.encode("utf-8")).hexdigest()}
                continue
            b = backup(ctx, cid, path)
            if os.path.exists(path):
                with open(path, encoding="utf-8", errors="replace") as f:
                    text = f.read()
                before, old, after = split_block(text)
                if old:
                    new = before + block + after
                else:
                    new = text.rstrip("\n") + ("\n\n" if text.strip() else "") + block + "\n"
            else:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                new = block + "\n"
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            rec["persona"] = {"path": path, "sha": hashlib.sha256(block.encode("utf-8")).hexdigest(), "backup": b}
    rec["installed_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rec["version"] = VERSION
    rec["skills_dir"] = p["skills_dir"]
    manifest["version"] = VERSION


def select_clients(args, ctx, agents, need_detected=True):
    if args.client:
        wanted = []
        for cid in args.client:
            m = [a for a in agents if a["id"] == cid]
            if not m:
                sys.exit("unknown client %r; see: imprint.py clients" % cid)
            wanted.append(m[0])
        return wanted
    found = [a for a in agents if a["id"] != "generic" and detected(a, ctx)]
    if not found and need_detected:
        print("no supported agent detected under %s; name one with --client (see: imprint.py clients)" % ctx.home)
    return found


def cmd_clients(args, ctx, agents):
    for a in agents:
        p = agent_paths(a, ctx)
        print("%-14s %-36s %s" % (a["id"], a["display_name"], "detected" if detected(a, ctx) else ("manual" if not p["marker"] else "not found")))
    return 0


def cmd_setup(args, ctx, agents):
    chosen = select_clients(args, ctx, agents)
    if not chosen:
        return 1
    manifest = load_manifest(ctx)
    plans = []
    print("Imprint %s setup plan (home: %s, platform: %s)" % (VERSION, ctx.home, ctx.platform))
    for a in chosen:
        p, steps = plan_client(a, ctx, manifest)
        print("== %s (%s)" % (a["display_name"], a["id"]))
        for s in steps:
            print("   %-13s %s: %s" % (s[0], s[1], s[2]))
        plans.append((a, p, steps))
    changes = sum(1 for _, _, steps in plans for s in steps if s[0] in ("create", "update", "replace-block", "append-block") or (s[0] == "conflict" and args.force))
    if args.dry_run:
        print("dry run: %d change(s) would be made, nothing written" % changes)
        return 0
    if changes == 0:
        print("nothing to do: everything is already installed and current")
        return 0
    if not args.yes:
        try:
            ans = input("apply %d change(s)? [y/N] " % changes).strip().lower()
        except EOFError:
            ans = ""
        if ans not in ("y", "yes"):
            print("aborted, nothing written")
            return 1
    for a, p, steps in plans:
        apply_plan(a, p, steps, ctx, manifest, args.force)
    save_manifest(ctx, manifest)
    print("done: %d change(s) applied; record in %s" % (changes, ctx.manifest_path))
    return 0


def cmd_doctor(args, ctx, agents):
    manifest = load_manifest(ctx)
    chosen = select_clients(args, ctx, agents, need_detected=False)
    if not chosen:
        chosen = [a for a in agents if a["id"] in manifest["clients"]]
    report = {"version": VERSION, "home": ctx.home, "platform": ctx.platform, "clients": []}
    healthy_all = True
    for a in chosen:
        p = agent_paths(a, ctx)
        rec = manifest["clients"].get(a["id"])
        checks = []
        def c(name, ok, fix=""):
            checks.append({"check": name, "ok": bool(ok), "fix": fix if not ok else ""})
        c("agent directory present", not p["marker"] or os.path.isdir(p["marker"]), "run the agent once")
        c("setup record present", bool(rec), "run: python3 imprint.py setup --client %s" % a["id"])
        if p["skills_dir"]:
            for name in source_skills():
                dest = os.path.join(p["skills_dir"], name)
                src_sha = sha_tree(os.path.join(SKILLS_SRC, name))
                c("skill %s installed" % name, os.path.isdir(dest), "run setup")
                if os.path.isdir(dest):
                    c("skill %s matches v%s" % (name, VERSION), sha_tree(dest) == src_sha, "differs; run setup")
        if p["persona_file"]:
            present, current = False, False
            if os.path.exists(p["persona_file"]):
                with open(p["persona_file"], encoding="utf-8", errors="replace") as f:
                    _, old, _ = split_block(f.read())
                present = bool(old)
                current = old == persona_block(ctx, p["skills_dir"])
            c("persona block present", present, "run setup")
            c("persona block current (v%s)" % VERSION, current, "run setup")
        ok_client = all(x["ok"] for x in checks)
        healthy_all = healthy_all and ok_client
        report["clients"].append({"id": a["id"], "display_name": a["display_name"], "healthy": ok_client, "checks": checks})
    report["healthy"] = healthy_all and bool(report["clients"])
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for cl in report["clients"]:
            print("== %s: %s" % (cl["display_name"], "healthy" if cl["healthy"] else "needs attention"))
            for x in cl["checks"]:
                print("   %s %s" % ("ok  " if x["ok"] else "FAIL", x["check"]))
    return 0 if report["healthy"] else 1


def cmd_uninstall(args, ctx, agents):
    manifest = load_manifest(ctx)
    chosen = select_clients(args, ctx, agents, need_detected=False) if args.client else [a for a in agents if a["id"] in manifest["clients"]]
    if not chosen:
        print("nothing recorded as installed")
        return 0
    actions = []
    for a in chosen:
        rec = manifest["clients"].get(a["id"])
        if not rec:
            continue
        for name, info in rec.get("skills", {}).items():
            path = info["path"]
            if not os.path.isdir(path):
                continue
            if sha_tree(path) == info["sha"]:
                actions.append(("remove-skill", a["id"], path))
            else:
                actions.append(("keep-edited", a["id"], path))
        if rec.get("persona") and os.path.exists(rec["persona"]["path"]):
            actions.append(("remove-block", a["id"], rec["persona"]["path"]))
    todo = [x for x in actions if x[0] != "keep-edited"]
    if todo and not args.yes:
        try:
            ans = input("remove %d item(s)? [y/N] " % len(todo)).strip().lower()
        except EOFError:
            ans = ""
        if ans not in ("y", "yes"):
            return 1
    for act, cid, path in todo:
        if act == "remove-skill":
            remove_tree(path)
        elif act == "remove-block":
            backup(ctx, cid, path)
            with open(path, encoding="utf-8", errors="replace") as f:
                before, old, after = split_block(f.read())
            new = (before.rstrip("\n") + ("\n" if before.strip() else "") + after.lstrip("\n")) if old else before + after
            if new.strip():
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new if new.endswith("\n") else new + "\n")
            else:
                os.remove(path)
    for a in chosen:
        manifest["clients"].pop(a["id"], None)
    save_manifest(ctx, manifest)
    print("uninstalled")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home")
    ap.add_argument("--platform", choices=["win32", "darwin", "linux"])
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("setup"); s.add_argument("--client", action="append"); s.add_argument("--dry-run", action="store_true")
    s.add_argument("--yes", action="store_true"); s.add_argument("--force", action="store_true")
    d = sub.add_parser("doctor"); d.add_argument("--client", action="append"); d.add_argument("--json", action="store_true")
    u = sub.add_parser("uninstall"); u.add_argument("--client", action="append"); u.add_argument("--yes", action="store_true")
    sub.add_parser("clients")
    args = ap.parse_args(argv)
    if not args.cmd:
        ap.print_help()
        return 1
    ctx = Context(args.home, args.platform)
    agents = load_agents()
    return {"setup": cmd_setup, "doctor": cmd_doctor, "uninstall": cmd_uninstall, "clients": cmd_clients}[args.cmd](args, ctx, agents)


if __name__ == "__main__":
    sys.exit(main())
