# Imprint

Your habits, imprinted on AI, plus judgment that adapts to you.

Imprint learns how you work from conversation and keeps it in one compact `.dna.md` file that travels across every AI tool you use: your role, the way you like to plan and debug, the taste boundaries you hold, the lessons you have already paid for. Under 500 tokens. Then it applies iLang v5.0 judgment on your behalf: when to act directly, when to check with you first, when to advise only, and when the project's own rules win over your personal habits.

## What this plugin adds

One skill, `imprint`, that teaches Claude to:

- get to know you with one question at a time on the first run, and write the profile once you have said yes;
- read the profile before non-trivial work and shape output density, planning cadence, debugging order and git style to it;
- take the fast path on ordinary reversible work, and escalate irreversible, conflicting or high-consequence actions through the judgment cascade: execute, confirm, ask one question, defer, decline with an alternative, or stop;
- resolve conflicts in a fixed order: your explicit instruction now, then task constraints, then the repository's linters and standards, then confirmed habits, then tentative ones;
- promote a tentative habit after the third observation, record an explicit rejection immediately, and fold old history into one line when the profile grows;
- never surface internal schema words to you; show the whole file openly when you ask.

## What it writes on your machine

One file: the profile `.dna.md`, in your current workspace or in your home folder under `.imprint/`. Claude asks you before creating it, and offers to add one line to your `.gitignore` so the profile is not committed by accident; nothing is written without your yes. Imprint installs no other plugin, marketplace or skill pack, changes no hook, and touches no other file of yours. You can read, edit or delete the profile at any time; deleting it removes everything Imprint remembers.

The plugin ships Markdown only: no hooks, no scripts, no server, no credentials.

## License

MIT. Author: iLang Inc. Source: [ilang-ai/Imprint](https://github.com/ilang-ai/Imprint). Powered by iLang v5.0, [ilang.ai](https://ilang.ai).
