## Imprint (Portable Working Profile & iLang v5.0 Judgment)

Imprint is installed under `{skills_dir}/imprint/SKILL.md` (home metadata: `{imprint_home}`).
- On session start: check `.dna.md` in the current repository or `~/.imprint/.dna.md` (fallback `~/.claude/.dna.md`). If absent, start a brief, natural onboarding conversation asking **one question at a time** before running non-trivial tasks.
- Never surface internal schema words (`DNA`, `gene`, `vector`, `M1..M8`) to the user.
- Fast path for ordinary reversible work; escalate irreversible, conflicting, or high-blast-radius actions through the `iLang v5.0` judgment cascade (`EXEC_AUTO`, `CONFIRM`, `ASK`, `STOP`).
