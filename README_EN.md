<div align="center">

# Fusion Skills

**A Skill library for fusion (magnetic / inertial confinement) research**

<p>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-Apache--2.0-2ea44f"></a>
  <a href="#6-skill-index"><img alt="Skills" src="https://img.shields.io/badge/skills-16-0ea5e9"></a>
  <a href="README.md"><img alt="Language" src="https://img.shields.io/badge/language-中文%20%7C%20English-1f6feb"></a>
  <a href="#5-installation"><img alt="Install" src="https://img.shields.io/badge/install-Claude%20Code%20%7C%20Codex%20%7C%20opencode%20%7C%20npx%20skills-111827"></a>
</p>

<p>
  <a href="#4-quick-start">Quick Start</a>
  · <a href="#5-installation">Installation</a>
  · <a href="#6-skill-index">Skill Index</a>
  · <a href="#7-architecture">Architecture</a>
  · <a href="docs/fusion-skills-tutorial_EN.md">Tutorial</a>
  · <a href="#8-contributing">Contributing</a>
  · <a href="README.md">中文</a>
</p>

</div>

---

`fusion_skills` is a reusable, **fusion-domain-specific** research skill library. It reuses the mature `nature-*` two-layer architecture (static/dynamic + manifest routing + on-demand loading) and injects fusion-domain expertise: machine parameters, plasma parameter definitions, diagnostic analysis workflows, discharge design, and fusion journal formats.

All skills share a single `fusion-shared` knowledge base (bilingual terminology, physical constants, parameter definitions, data formats, machine database). Update once, apply everywhere.

## Table of Contents

- [1. Overview](#1-overview)
- [2. Quick Start](#2-quick-start)
- [3. Installation](#3-installation)
- [4. Tutorial](#4-tutorial)
- [5. Skill Index](#5-skill-index)
- [6. Architecture](#6-architecture)
- [7. Contributing](#7-contributing)

## 1. Overview

This repository adapts a generic research skill system into a **fusion-domain toolchain** covering the full research workflow:

- **Writing chain**: `fusion-writing` → `fusion-polishing` → `fusion-figure`
- **Literature chain**: `fusion-academic-search` → `fusion-literature-pipeline` → `fusion-reader`
- **Review chain**: `fusion-reviewer` → `fusion-response` → `fusion-statistics`
- **Data chain**: `fusion-data` → `fusion-experiment-log` → `fusion-proposal`
- **Analysis chain (new)**: `fusion-data-analysis` → `fusion-diagnostics` → `fusion-machine-ops`

Core principles:

1. **Do not rewrite the architecture** — reuse the mature `nature-*` two-layer design.
2. **Concentrate fusion knowledge in `fusion-shared`** — avoid duplication.
3. **Add axis values, not new skills** — extend `paper_type` / `journal` axes instead of creating new skills.
4. **Create from scratch only what has no counterpart** — data analysis, diagnostics, and machine operations.
5. **Reusable scripts** — eqdsk reading, profile fitting, and power-balance Python scripts are shared.

## 2. Quick Start

After installation, hand your paper, discharge data, reviewer comments, or task description to the agent. These prompts are ready to copy:

| Goal | Say this |
|---|---|
| Read a fusion paper / bilingual reader | `Turn this Nuclear Fusion paper into a figure-aware Chinese-English Markdown reader; extract I_p, B_t, n_e, q_95, β_N.` |
| Draft a fusion manuscript section | `From these discharge results and figures, draft a Nuclear Fusion-style abstract and experimental-methods section.` |
| Make a fusion figure | `From this radial profile data, generate publication-grade Te/ne and q-profile plots.` |
| Equilibrium / profile / transport analysis | `Read this G-file, fit the profiles, and compute power balance to check energy-conservation closure.` |
| Diagnostic data analysis | `Invert this Thomson-scattering signal for Te/ne and propagate the uncertainties.` |
| Discharge design | `Design an EAST H-mode discharge scenario: give Ip/Bt/κ/δ/heating power/density target.` |
| Fusion literature search | `Search recent tokamak divertor-detachment literature, routed by subfield keywords.` |
| Pre-submission review simulation | `Review this manuscript from a Nuclear Fusion referee's perspective, checking the physics/diagnostics/simulation/engineering gates.` |
| Respond to reviewers | `From this revision email, write a point-by-point response and cover letter for each reviewer.` |
| Fusion proposal | `Draft the research-plan section of a Chinese MOST fusion-special proposal.` |

If you are unsure which skill to use, just describe the task. If you know the skill name, say e.g. "use `fusion-data-analysis`".

## 3. Installation

`fusion_skills` is a set of reusable skill packages organized around `SKILL.md`. Each top-level directory under `skills/` is an installable unit; `fusion-shared` is a shared support package read by other skills and is not listed as a standalone trigger skill.

### 3.1 `npx skills` installation

Requires [Node.js 18+](https://nodejs.org/). List installable skills:

```bash
npx skills add 1679846776jmy-web/fusion_skills --list
```

Install all skills globally into Codex (`fusion-shared` is included with a full install):

```bash
npx skills add 1679846776jmy-web/fusion_skills --global --agent codex --skill '*' --yes --copy
```

Install a single skill for the current project only (omit `--global`):

```bash
npx skills add 1679846776jmy-web/fusion_skills --agent codex --skill fusion-data-analysis --yes --copy
```

When installing a skill that depends on the shared layer, also select the support package:

```bash
npx skills add 1679846776jmy-web/fusion_skills --global --agent codex \
  --skill fusion-data-analysis --skill fusion-shared --yes --copy
```

Check and update the global install:

```bash
npx skills list --global --agent codex --json
npx skills update --global --yes
```

### 3.2 Claude Code installation

Keep a stable local clone and point a subagent or slash command at the real `skills/*/SKILL.md`. This preserves the skill directory structure and keeps access to `references/`, `static/`, `manifest.yaml`, scripts, assets, and `skills/fusion-shared/`.

```bash
mkdir -p ~/ai-skills
cd ~/ai-skills
git clone https://github.com/1679846776jmy-web/fusion_skills.git
```

Recommended: create a Claude Code subagent wrapper for a commonly used skill, e.g. `fusion-data-analysis`:

```bash
mkdir -p ~/.claude/agents
cat > ~/.claude/agents/fusion-data-analysis.md <<'EOF'
---
name: fusion-data-analysis
description: Use for fusion equilibrium reconstruction, profile fitting, transport, MHD stability, and edge-plasma analysis.
---

When invoked, first read `~/ai-skills/fusion_skills/skills/fusion-data-analysis/SKILL.md` and follow it as the governing workflow.
Read supporting files from `~/ai-skills/fusion_skills/skills/fusion-data-analysis/` and `~/ai-skills/fusion_skills/skills/fusion-shared/` only when needed.
Do not replace this skill with a generic plasma-analysis response.
EOF
```

Then start a new Claude Code session and ask:

```text
Use the fusion-data-analysis subagent to analyze this G-file equilibrium and check power balance.
```

Replace `fusion-data-analysis` with any other directory name (e.g. `fusion-diagnostics`, `fusion-writing`, `fusion-machine-ops`).

### 3.3 Codex installation

```bash
git clone https://github.com/1679846776jmy-web/fusion_skills.git
cd fusion_skills
```

Hand the repo link to Codex and let it install. Recommended prompt:

```text
Install Codex skills from this repo:
https://github.com/1679846776jmy-web/fusion_skills.git

Clone the repo, then copy the full skill directories under skills/ into the Codex skills directory.
Keep the full directory structure — do not copy only SKILL.md.
If a skill needs shared files, also install skills/fusion-shared.
```

Key rule: **keep the full directory structure**. Copy or reference the whole skill folder, not just `SKILL.md`, because many skills depend on `references/`, `static/`, `manifest.yaml`, scripts, assets, or shared files.

The install script does not install Python dependencies. Install them on demand:

```bash
# fusion-data-analysis scripts are pure stdlib; no extra deps needed
python -m pip install -r skills/fusion-academic-search/mcp-server/requirements.txt
```

`fusion-academic-search`'s MCP service also needs `PUBMED_EMAIL`; optional Scopus / ScienceDirect providers use local credentials — never commit API keys to the repo.

### 3.4 Other agent frameworks

For other agents, keep a stable repo clone and create a lightweight subagent, slash command, or custom-prompt wrapper that points at the real `skills/*/SKILL.md` and keeps `skills/fusion-shared/`.

1. Copy the full skill directory into your prompt library or project.
2. Keep `SKILL.md`, `manifest.yaml`, `static/`, `references/`, scripts, assets, and the required `skills/fusion-shared/` files.
3. Adjust frontmatter and body if your target agent has its own format.

### 3.5 opencode installation

`fusion_skills` `SKILL.md` frontmatter uses the `name` + `description` format that opencode discovers natively — no rewriting is required. Keep the full directory structure and install `fusion-shared` as a sibling, because skills load the shared knowledge base via `../fusion-shared/...` relative paths.

Use the bundled installer:

```bash
git clone https://github.com/1679846776jmy-web/fusion_skills.git
cd fusion_skills

# list available skills
./scripts/install_opencode.sh --list

# install all skills globally (copied to ~/.config/opencode/skills/)
./scripts/install_opencode.sh --global

# install selected skills only (fusion-shared is installed automatically)
./scripts/install_opencode.sh --skill fusion-data-analysis --skill fusion-diagnostics

# install into a project's .opencode/skills/ (project level)
./scripts/install_opencode.sh --project /path/to/your/repo

# symlink instead of copy (local clone updates take effect immediately)
./scripts/install_opencode.sh --symlink
```

Manual install also works: copy each `skills/fusion-<topic>/` directory into the opencode skills directory (global: `~/.config/opencode/skills/`, project: `<repo>/.opencode/skills/`) and keep `skills/fusion-shared/` as a sibling. **Do not copy `SKILL.md` alone** — skills depend on `references/`, `static/`, `manifest.yaml`, scripts, assets, and shared files.

After installing, restart opencode (or start a new session) and the fusion skills appear in the skill list. `fusion-shared` is a support package: it shows up in the list but is loaded on demand by other `fusion-*` skills, not triggered standalone.

## 4. Tutorial

Full usage tutorials (installation, per-chain workflows, FAQ):

- English: [docs/fusion-skills-tutorial_EN.md](docs/fusion-skills-tutorial_EN.md)
- 中文: [docs/fusion-skills-tutorial.md](docs/fusion-skills-tutorial.md)

## 5. Skill Index

The following triggerable skills live under `skills/`; `skills/fusion-shared/` is a shared-content directory and is not counted in the index. Click a skill name or "Details" to open its page.

| Skill | Status | Purpose | Triggers | Details |
|------|--------|---------|----------|---------|
| [`fusion-writing`](skills/fusion-writing/README.md) | Beta | Draft or rebuild fusion manuscript sections (experimental/simulation/diagnostic/material) and prepare initial-submission packages | "fusion writing", "abstract", "experimental methods", "submission package" | [Details](skills/fusion-writing/README.md) |
| [`fusion-polishing`](skills/fusion-polishing/README.md) | Beta | Polish, restructure, or translate academic text into fusion-journal English; scan terminology/unit/symbol drift | "fusion polishing", "polish", "fusion terminology", "physics notation" | [Details](skills/fusion-polishing/README.md) |
| [`fusion-figure`](skills/fusion-figure/README.md) | Beta | Publication-grade fusion figures: flux-surface, radial-profile, time-evolution, stability, H-mode transition, divertor heat-load, neutron-yield plots | "fusion figure", "profile plot", "flux surface", "publication plot" | [Details](skills/fusion-figure/README.md) |
| [`fusion-academic-search`](skills/fusion-academic-search/README.md) | Beta | Multi-source fusion literature search (INIS/ITER/PPPL/NF online-first), subfield keyword routing, journal tiering | "search papers", "INIS", "ITER publications", "fusion literature" | [Details](skills/fusion-academic-search/README.md) |
| [`fusion-reviewer`](skills/fusion-reviewer/README.md) | Beta | Simulated fusion peer review across four gate families: plasma physics / diagnostics / simulation / engineering | "fusion reviewer", "pre-submission review", "review gates" | [Details](skills/fusion-reviewer/README.md) |
| [`fusion-response`](skills/fusion-response/README.md) | Beta | Parse revision emails; write point-by-point responses, cover letters, and marked-up manuscripts echoing the four gates | "response to reviewers", "rebuttal", "revision letter" | [Details](skills/fusion-response/README.md) |
| [`fusion-statistics`](skills/fusion-statistics/README.md) | Beta | Shot-to-shot variability, ensemble averaging, diagnostic uncertainty propagation, profile-fit error estimation | "fusion statistics", "shot-to-shot", "uncertainty", "profile fit errors" | [Details](skills/fusion-statistics/README.md) |
| [`fusion-data`](skills/fusion-data/README.md) | Beta | Data-availability statements, IMAS/MDSplus/eqdsk metadata management, fusion FAIR principles | "Data Availability", "IMAS", "MDSplus", "FAIR" | [Details](skills/fusion-data/README.md) |
| [`fusion-experiment-log`](skills/fusion-experiment-log/README.md) | Beta | Discharge logging: shot numbering, machine-parameter YAML frontmatter, diagnostic configuration | "discharge log", "shot number", "experiment log" | [Details](skills/fusion-experiment-log/README.md) |
| [`fusion-literature-pipeline`](skills/fusion-literature-pipeline/README.md) | Beta | Automated fusion literature discovery: keyword sets, journal scoring weights, subfield classification | "literature pipeline", "daily literature push", "fusion literature subscription" | [Details](skills/fusion-literature-pipeline/README.md) |
| [`fusion-reader`](skills/fusion-reader/README.md) | Beta | Source-anchored, figure-aware, equation-rendered full-paper reader that extracts plasma parameters | "fusion reader", "full translation", "parameter extraction", "read paper" | [Details](skills/fusion-reader/README.md) |
| [`fusion-proposal`](skills/fusion-proposal/README.md) | Beta | Draft DOE OFES / EUROfusion / Chinese MOST fusion-special proposals | "proposal", "research plan", "OFES", "fusion proposal" | [Details](skills/fusion-proposal/README.md) |
| [`fusion-data-analysis`](skills/fusion-data-analysis/README.md) | Draft | Equilibrium reconstruction, profile fitting, transport, MHD stability, edge-plasma analysis (with eqdsk/fit/power-balance scripts) | "equilibrium", "profile analysis", "power balance", "EFIT", "eqdsk", "G-file", "ELM" | [Details](skills/fusion-data-analysis/README.md) |
| [`fusion-diagnostics`](skills/fusion-diagnostics/README.md) | Draft | Calibration → inversion → uncertainty analysis for 8 major diagnostics (Thomson/ECE/CXRS/Bolometry/neutron/MSE/reflectometry/Langmuir probe) | "Thomson scattering", "ECE", "CXRS", "Bolometry", "neutron diagnostics", "MSE" | [Details](skills/fusion-diagnostics/README.md) |
| [`fusion-machine-ops`](skills/fusion-machine-ops/README.md) | Draft | Machine parameters, discharge scenario design, operating-space mapping, disruption analysis & mitigation, safety limits | "discharge design", "operating space", "disruption", "VDE", "runaway electrons" | [Details](skills/fusion-machine-ops/README.md) |

> `fusion-shared` is a shared-content directory (terminology, constants, parameters, data formats, machine database, journal formats) and is not counted in the index.

## 6. Architecture

```
fusion-shared (shared knowledge base)
├── core/           terminology, constants, parameters, data formats, machine database, consistency sweep
└── journal-formats/  7 fusion journal formats (NF/PPCF/PoP/FED/PST/NME/FST)
     │
     ├── 12 adapted generic skills
     │   ├── fusion-writing / fusion-polishing / fusion-figure        (writing)
     │   ├── fusion-academic-search / fusion-literature-pipeline / fusion-reader  (literature)
     │   ├── fusion-reviewer / fusion-response / fusion-statistics    (review)
     │   └── fusion-data / fusion-experiment-log / fusion-proposal    (data)
     │
     └── 3 new fusion-specific skills
         ├── fusion-data-analysis    (equilibrium/profile/transport/MHD/edge)
         ├── fusion-diagnostics      (8 major diagnostics)
         └── fusion-machine-ops      (machine/discharge/disruption)
```

## 7. Contributing

### 7.1 Shared design principles

1. **Prefer primary sources** — rules come from official machine documentation, journal guidelines, or standard physics definitions.
2. **Explicit over implicit** — every rule states its reason.
3. **Context-aware** — experimental / simulation / diagnostic / material papers use different logic.
4. **Output-first** — every skill returns a usable artifact (paste-ready text, `.svg`, scripts, or concrete recommendations).
5. **Extensible** — each skill is self-contained; adding a skill should not require changing existing ones.
6. **Fusion knowledge lives in `fusion-shared`** — do not duplicate terminology/constants/parameter definitions per skill.

### 7.2 Repository layout

```text
skills/
├── fusion-shared/              # keep when skills reference ../fusion-shared
├── fusion-<topic>/
│   ├── README.md
│   ├── README_EN.md
│   ├── SKILL.md
│   ├── manifest.yaml     # router-style skills
│   ├── static/           # router-style skills
│   └── references/...
└── fusion-data-analysis/
    ├── README.md
    ├── README_EN.md
    ├── SKILL.md
    ├── scripts/...
    └── references/...
```

### 7.3 Adding a new skill

1. Create `skills/fusion-<topic>/`.
2. Add required files: `SKILL.md` (required), `README.md` (required), `README_EN.md` (required), `references/*.md` (recommended for complex skills).
3. Write bilingual READMEs — `README.md` and `README_EN.md` must mirror each other section by section.
4. Configure `SKILL.md` frontmatter (`name`, `description`).
5. Add a row to the [Skill Index](#5-skill-index).
6. Set a status label: `Draft` (rules defined, not yet tested) / `Beta` (tested on examples) / `Stable` (validated on real content).

### 7.4 Validation

Before submitting, run at least these checks:

```bash
# validate repo structure (SKILL.md/manifest consistency, no dangling references)
python scripts/validate_fusion_skills.py

# check terminology variants
python skills/fusion-shared/scripts/check_consistency.py <manuscript.md>
```

## 8. Star History

Star this project to support our continued maintenance.
