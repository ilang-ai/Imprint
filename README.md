---
language:
  - en
  - zh
tags:
  - skill
  - agent-skill
  - imprint
  - claude-code
  - codex
  - antigravity
  - cursor
  - copilot
  - gemini
  - hermes
  - hermes-agent
  - windsurf
  - memory
  - judgment
  - ai-collaboration
  - portable-profile
license: mit
---

<div align="center">

<img src="https://raw.githubusercontent.com/ilang-ai/Imprint/main/imprint-banner.png" alt="Imprint · Your working imprint, portable across every agent." width="100%"/>

# Imprint

### *Your working imprint, portable across every AI agent.*

[![Stars](https://img.shields.io/github/stars/ilang-ai/Imprint?style=for-the-badge&color=d4a858&labelColor=0b0f1a)](https://github.com/ilang-ai/Imprint/stargazers)
[![Version](https://img.shields.io/badge/version-2.4.0-d4a858?style=for-the-badge&labelColor=0b0f1a)](https://github.com/ilang-ai/Imprint/releases)
[![CI Gate](https://img.shields.io/github/actions/workflow/status/ilang-ai/Imprint/gate.yml?branch=main&style=for-the-badge&label=Gate&labelColor=0b0f1a)](https://github.com/ilang-ai/Imprint/actions)
[![Agents](https://img.shields.io/badge/13%2B_Agents-Native_Setup-0b0f1a?style=for-the-badge&labelColor=d4a858)](#install)
[![iLang v5.0](https://img.shields.io/badge/iLang-v5.0_Strict-1e3a8a?style=for-the-badge)](https://github.com/ilang-ai/ilang-spec)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22865141.svg)](https://doi.org/10.5281/zenodo.22865141)

**English** · **[🇨🇳 中文使用指南](docs/README.zh.md)**

</div>

---

> **Imprint**, *verb.* To stamp a mark that cannot be erased.
> *noun.* The mark itself: permanent, portable, unmistakably yours.
>
> Switch models. Switch IDEs. Switch harnesses. How *you* debug, plan, review, and draw safety lines travels with you in a single `<500 token` file.

---

## Install

### Universal One-Command Setup (13+ Agents, Zero Dependencies)

Installs cleanly into **Claude Code, Codex, Google Antigravity, Cursor, Gemini CLI, Hermes Agent, Windsurf, OpenCode, CodeBuddy, Qwen Code, Trae, OpenClaw, and Muse** with automatic backups:

```bash
git clone https://github.com/ilang-ai/Imprint.git && cd Imprint
python3 imprint.py setup          # detects installed agents, shows plan, installs in one confirmation
python3 imprint.py doctor         # read-only verification across all installed clients
python3 imprint.py uninstall      # clean removal; preserves any skill files you customized
```

### Native Marketplace & Extension Routes

* **Claude Code**:
  ```text
  /plugin marketplace add ilang-ai/Imprint
  /plugin install imprint@ilang-plugins
  ```
* **Hermes Agent**:
  ```bash
  hermes skills install ilang-ai/Imprint
  ```
* **VS Code / Cursor / Windsurf Extensions**:
  * [VS Code Marketplace (`ILang.imprint`)](https://marketplace.visualstudio.com/items?itemName=ILang.imprint)
  * [Open VSX Registry (`ILang/imprint`)](https://open-vsx.org/extension/ILang/imprint)
  * [Cursor Directory (`imprint`)](https://cursor.directory/plugins/imprint)

---

## Why Imprint Instead of Static `CLAUDE.md` / `.cursorrules` Files?

| Dimension | Static Rules (`CLAUDE.md` / `.cursorrules`) | **Imprint (`v2.4.0`)** |
|-----------|---------------------------------------------|------------------------|
| **How it is written** | You write and maintain prose boilerplate by hand | **Learned from conversation** (one question at a time on first run, refined from real corrections) |
| **Cross-tool portability** | Locked to one vendor's config filename | **One `.dna.md` file** portable across 13+ coding and reasoning agents |
| **Action boundaries** | Blindly executes or nags on everything | **iLang v5.0 Judgment**: zero-latency fast path on safe edits; escalates irreversible or conflicting calls (`M1..M8`) |
| **Conflict handling** | Contradictory rules cause silent model drift | **5 deterministic conflict rules** (`repo linter > personal habit`, conditional `when:` splitting, cross-agent reconciliation) |
| **Grammar & token budget** | Bloats to thousands of tokens of repetitive prose | **Strict `::ILANG::v5.0` validated** (`0 errors / 0 warnings`), stays lean under `~500 tokens` |

---

## What One Imprint Skill Replaces

| Separate single-purpose skills | How Imprint handles it natively |
|--------------------------------|---------------------------------|
| `claude-mem` / chat memory | Stores **how you work and verified facts**, not noisy chat logs |
| Token compression wrappers | Compact `::ILANG::v5.0` genes are the native storage representation |
| Project onboarding skills | Extracts repo stack and conventions automatically on first touch |
| Generic code-review checklists | Self-reviews inline against **your** anti-patterns and past `::LESSONS` |
| Rigid planning frameworks | Adapts to your rhythm (build-first, spec-first, or hybrid) |
| Preset engineering discipline | Ships [`templates/karpathy-mode.dna.md`](templates/karpathy-mode.dna.md) ready to drop into any repo |

---

## Canonical `.dna.md` Example (`::ILANG::v5.0`)

```ilang
::ILANG::v5.0
::STATE{@USER_DNA, schema:"2.4", owner:@SELF}

::GENE{surgical_code|conf:confirmed|scope:global}
  T:conclusions_first
  T:minimum_code_that_solves_the_stated_problem
  A:speculative_abstraction_for_single_use=>reject

::JUDGE{@USER_DNA|profile:v5.0|bias:cautious}
  BOUNDARY:never_force_push_main
  BOUNDARY:never_touch_production_without_confirm
```

---

## Changelog

### v2.4.0 (2026-12-05)
- **Universal CLI Installer (`imprint.py`)**: One-command `setup / doctor / uninstall / clients` across 13+ agents including **Google Antigravity**, Claude Code, Codex, Cursor, Gemini CLI, Hermes, and Windsurf, with Windows synced/read-only folder immunity.
- **100% Canonical `::ILANG::v5.0` Alignment**: Upgraded `skills/imprint/SKILL.md`, `templates/karpathy-mode.dna.md`, and documentation to pass `ilang_grammar_validator.py --lint --strict` with **0 errors and 0 warnings**.
- **Cross-Platform CI Gate (`gate.yml`)**: Automated quality and strict iLang grammar gate running on Linux, macOS, and Windows.
- **Bilingual Documentation**: Added complete Chinese guide ([`docs/README.zh.md`](docs/README.zh.md)).

### v2.3.0 (2026-09-20)
- Added iLang v5.0 judgment layer, user-set hard boundaries, and Zenodo DOI archival.

---

## iLang Ecosystem Companions

* **[ilang-ai/autocode](https://github.com/ilang-ai/autocode)**: 11-skill, 7-stage autonomous shipping pipeline (`see -> study -> plan -> build -> verify -> ship`). Pair with Imprint so AutoCode builds and ships in your exact engineering style.
* **[ilang-ai/Mem-Forever](https://github.com/ilang-ai/Mem-Forever)**: Sovereign cross-model persistent project memory.
* **[ilang-ai/ilang-spec](https://github.com/ilang-ai/ilang-spec)**: Official iLang v5.0 protocol specification and validators.

[![Star History Chart](https://api.star-history.com/svg?repos=ilang-ai/Imprint&type=Date)](https://star-history.com/#ilang-ai/Imprint&Date)

---

## Citation & Links

[CITATION.cff](CITATION.cff); Zenodo Concept DOI [10.5281/zenodo.22865141](https://doi.org/10.5281/zenodo.22865141).

<div align="center">

[ilang.ai](https://ilang.ai) · [Hugging Face](https://huggingface.co/datasets/i-Lang/Imprint) · [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ILang.imprint) · [@ilanginc](https://x.com/ilanginc)

**MIT License · iLang Inc. · Canada**

</div>
