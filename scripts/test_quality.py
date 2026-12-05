#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Imprint release & strict iLang v5.0 grammar gate. Standard library only, no network."""
import contextlib
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import imprint as imp  # noqa: E402

fails = []

def check(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else "  " + str(detail)[:300]))
    if not cond:
        fails.append(name)

def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()

def jload(rel):
    return json.loads(read(rel))

V = imp.VERSION
versions = {
    "imprint.py": V,
    "skills/imprint/SKILL.md": re.search(r"^version:\s*(\S+)", read("skills/imprint/SKILL.md"), re.M).group(1),
    "CITATION.cff": re.search(r'^version:\s*"?([^"\s]+)"?', read("CITATION.cff"), re.M).group(1),
    ".zenodo.json": jload(".zenodo.json").get("version"),
    "gemini-extension.json": jload("gemini-extension.json").get("version"),
    ".claude-plugin/plugin.json": jload(".claude-plugin/plugin.json").get("version"),
    ".claude-plugin/marketplace.json": jload(".claude-plugin/marketplace.json")["plugins"][0].get("version"),
    ".cursor-plugin/plugin.json": jload(".cursor-plugin/plugin.json").get("version"),
    ".cursor-plugin/marketplace.json": jload(".cursor-plugin/marketplace.json")["plugins"][0].get("version"),
    "README.md badge": re.search(r"badge/version-([\w.\-]+)-", read("README.md")).group(1),
}
mism = {k: v for k, v in versions.items() if v != V}
check("one version everywhere (%s)" % V, not mism, mism)

# Strict canonical iLang v5.0 validator check across SKILL.md, README.md, and karpathy template!
validator = os.path.join(ROOT, "vendor", "ilang_grammar_validator.py")
targets = [
    os.path.join(ROOT, "skills", "imprint", "SKILL.md"),
    os.path.join(ROOT, "README.md"),
    os.path.join(ROOT, "templates", "karpathy-mode.dna.md"),
]
r = subprocess.run([sys.executable, validator, "--lint"] + targets + ["--strict"], capture_output=True, encoding="utf-8", errors="replace")
check("strict iLang v5.0 grammar validator passes with 0 errors / 0 warnings", r.returncode == 0, (r.stdout + r.stderr)[-500:])

# Zero forbidden prose dashes in README.md and docs/README.zh.md
for doc in ("README.md", "docs/README.zh.md", "skills/imprint/SKILL.md"):
    body = read(doc)
    bad = [ch for ch in ("—", "–") if ch in body]
    check("zero em/en dashes in %s" % doc, not bad, bad)

# Fake-home installer matrix across linux, darwin, win32 (including Antigravity & Codex)
@contextlib.contextmanager
def captured():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        yield buf

def run(*argv):
    with captured() as out:
        rc = imp.main(list(argv))
    return rc, out.getvalue()

for platform in ("linux", "darwin", "win32"):
    tmp = tempfile.mkdtemp(prefix="imprint-gate-")
    try:
        os.makedirs(os.path.join(tmp, ".codex"))
        os.makedirs(os.path.join(tmp, ".gemini", "antigravity"))
        base = ["--home", tmp, "--platform", platform]
        rc, out = run(*base, "setup", "--yes")
        check("[%s] setup installs into codex and antigravity" % platform,
              rc == 0 and os.path.isfile(os.path.join(tmp, ".codex", "skills", "imprint", "SKILL.md"))
              and os.path.isfile(os.path.join(tmp, ".gemini", "config", "skills", "imprint", "SKILL.md")), out[-300:])
        rc, out = run(*base, "doctor")
        check("[%s] doctor healthy after setup" % platform, rc == 0 and "needs attention" not in out, out[-300:])
        os.chmod(os.path.join(tmp, ".codex", "skills", "imprint"), stat.S_IREAD | stat.S_IEXEC)
        rc, out = run(*base, "uninstall", "--yes")
        check("[%s] uninstall removes read-only skill folders cleanly" % platform,
              rc == 0 and not os.path.exists(os.path.join(tmp, ".codex", "skills", "imprint")), out[-300:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

shutil.rmtree(os.path.join(ROOT, "__pycache__"), ignore_errors=True)
print("%d failure(s)" % len(fails))
sys.exit(1 if fails else 0)
