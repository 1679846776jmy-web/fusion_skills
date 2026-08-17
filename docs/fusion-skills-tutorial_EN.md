# Fusion Skills Tutorial

This tutorial is for fusion researchers. It covers how to install, trigger, and use the 16 skills in `fusion_skills`, spanning the full research workflow: literature search, paper reading, data analysis, writing, figure generation, and reviewer response.

## Table of Contents

- [1. Installation](#1-installation)
- [2. Skill Overview](#2-skill-overview)
- [3. The fusion-shared Knowledge Base](#3-the-fusion-shared-knowledge-base)
- [4. Writing Chain: writing → polishing → figure](#4-writing-chain-writing--polishing--figure)
- [5. Literature Chain: academic-search → literature-pipeline → reader](#5-literature-chain-academic-search--literature-pipeline--reader)
- [6. Review Chain: reviewer → response → statistics](#6-review-chain-reviewer--response--statistics)
- [7. Data Chain: data → experiment-log → proposal](#7-data-chain-data--experiment-log--proposal)
- [8. Analysis Chain: data-analysis → diagnostics → machine-ops](#8-analysis-chain-data-analysis--diagnostics--machine-ops)
- [9. FAQ](#9-faq)

---

## 1. Installation

### 1.1 Prerequisites

- An agent that supports `SKILL.md` (Claude Code, Codex, OpenClaw, OpenCode, etc.).
- Python 3.8+ when running scripts (`fusion-data-analysis` scripts are pure stdlib — no extra deps).
- For `fusion-academic-search`'s MCP search service, install its dependencies and configure `PUBMED_EMAIL`.

### 1.2 Install

Recommended with `npx skills` (Node.js 18+):

```bash
# list installable skills
npx skills add 1679846776jmy-web/fusion_skills --list

# install everything into Codex
npx skills add 1679846776jmy-web/fusion_skills --global --agent codex --skill '*' --yes --copy
```

Or clone and copy manually (Claude Code):

```bash
git clone https://github.com/1679846776jmy-web/fusion_skills.git
```

**Key rule**: copy or reference the whole skill directory, not just `SKILL.md`. Many skills depend on `references/`, `static/`, `manifest.yaml`, scripts, and the `fusion-shared/` shared files.

---

## 2. Skill Overview

| Chain | Skill | One-line purpose |
|-------|-------|------------------|
| Writing | `fusion-writing` | Draft/rebuild manuscript sections and submission materials |
| Writing | `fusion-polishing` | Polish/translate into fusion-journal English |
| Writing | `fusion-figure` | Publication-grade fusion figures |
| Literature | `fusion-academic-search` | Multi-source fusion literature search & verification |
| Literature | `fusion-literature-pipeline` | Automated literature push pipeline |
| Literature | `fusion-reader` | Full-paper reading & parameter extraction |
| Review | `fusion-reviewer` | Simulated fusion peer review |
| Review | `fusion-response` | Respond to reviewer comments |
| Review | `fusion-statistics` | Discharge statistics & uncertainty |
| Data | `fusion-data` | Data availability / IMAS / MDSplus / FAIR |
| Data | `fusion-experiment-log` | Discharge logging |
| Data | `fusion-proposal` | Fusion grant proposals |
| Analysis | `fusion-data-analysis` | Equilibrium/profile/transport/MHD/edge analysis |
| Analysis | `fusion-diagnostics` | 8 diagnostic analyses |
| Analysis | `fusion-machine-ops` | Machine operations & discharge design |
| Shared | `fusion-shared` | Terminology/constants/parameters/formats/machine DB (shared, not triggered standalone) |

---

## 3. The fusion-shared Knowledge Base

`fusion-shared` is the single source of truth. Other skills load it on demand by relative path — **never copy its content**.

| File | Purpose |
|------|---------|
| `core/terminology-ledger.md` | 353 fusion terms (bilingual) + symbol conventions (H-mode, ELM, SOL, q_95, β_N, T_e, …) |
| `core/physics-constants.md` | Physical constants, fusion reaction energies, unit conventions & conversions |
| `core/parameter-definitions.md` | Standard parameter definitions (β_N, q_95, τ_E, n_GW, λ_q, …) |
| `core/data-formats.md` | eqdsk/G-file, MDSplus, IMAS/IDS, HDF5/NetCDF field conventions |
| `core/machine-database.md` | Machine parameter DB (EAST, DIII-D, NSTX-U, KSTAR, W7-X, JET, ITER, CFETR) |
| `core/consistency-sweep.md` | Manuscript consistency audit (terminology/unit/number/figure reconciliation) |
| `journal-formats/*.md` | 7 fusion journal formats |

**Example**: unsure whether it is `H-mode` or `H mode`, `ELMs` or `ELM's`? Ask the agent to load `terminology-ledger.md`. Citing machine parameters? Cross-check `machine-database.md`.

---

## 4. Writing Chain: writing → polishing → figure

### 4.1 Draft from results (fusion-writing)

`fusion-writing` loads different rules by the `paper_type` axis:

- `experimental`: device description (machine parameters, configuration, heating), discharge selection logic, reproducibility.
- `simulation`: model equations, numerical method, grid/convergence, benchmark validation.
- `diagnostic`: system design, calibration, resolution/field of view, typical results.
- `material`: material/sample, irradiation/dpa, tritium retention, characterization.

**Example prompt**:

```text
From these EAST discharge results and figures, use fusion-writing to draft a Nuclear Fusion-style abstract and experimental-methods section.
Device: EAST, I_p=0.6 MA, B_t=2.5 T, LSN configuration, NBI+LHCD heating.
```

### 4.2 Polish into journal English (fusion-polishing)

```text
Polish this Chinese discharge result into PPCF-style English, keeping the academic meaning unchanged and normalizing terminology (H-mode, ELMs, q_95, β_N, T_e).
```

### 4.3 Generate figures (fusion-figure)

```text
From this radial-profile CSV (rho, Te, ne, q), use fusion-figure to generate a publication-grade three-panel Te/ne/q profile figure and export SVG and PNG.
```

Figure-type guidance is in `references/fusion-figure-types.md`; plotting tools in `references/fusion-python-tools.md`.

---

## 5. Literature Chain: academic-search → literature-pipeline → reader

### 5.1 Search fusion literature (fusion-academic-search)

Keyword routing per subfield is in `references/fusion-keyword-routing.md`; sources in `references/fusion-sources.md` (IAEA INIS, ITER Publications, PPPL Publications, NF online-first, etc.).

```text
Search recent tokamak divertor-detachment literature, routed by subfield keywords, with Tier1/2/3 classification and a citation-metrics table.
```

### 5.2 Automated push (fusion-literature-pipeline)

```text
Set up a fusion literature push pipeline: daily search for new tokamak MHD-stability and divertor-physics papers, score by journal weight, and push to local archive.
```

### 5.3 Read & extract parameters (fusion-reader)

```text
Turn this Nuclear Fusion paper into a figure-aware Chinese-English reader, extracting I_p, B_t, n_e, T_e, q_95, β_N, τ_E and associating them with the machine.
```

See `references/fusion-paper-anatomy.md` and `references/fusion-parameter-extraction.md`.

---

## 6. Review Chain: reviewer → response → statistics

### 6.1 Simulated review (fusion-reviewer)

`fusion-reviewer` checks four gate families (see `references/fusion-domain-review-gates.md`): plasma physics, diagnostics, simulation, engineering.

```text
Review this manuscript from a Nuclear Fusion referee's perspective across the four gates and produce three mutually-blinded reviewer reports.
```

### 6.2 Respond to reviewers (fusion-response)

```text
From this revision email, write a point-by-point response and cover letter for each reviewer, marking where the revised manuscript should be redlined.
```

Templates are in `references/fusion-rebuttal-patterns.md`.

### 6.3 Statistics & uncertainty (fusion-statistics)

```text
Analyze the shot-to-shot variability of these 20 similar discharges (mean, variance, error bars); estimate the R/L_T gradient error for the Te profile fit.
```

See `references/shot-to-shot-variability.md`, `ensemble-averaging.md`, `diagnostic-uncertainty.md`, `profile-fit-errors.md`.

---

## 7. Data Chain: data → experiment-log → proposal

### 7.1 Data availability & metadata (fusion-data)

```text
Write a Data Availability statement for this EAST paper, describing the MDSplus tree, eqdsk equilibrium, and IMAS metadata storage and access.
```

See `references/imas-access.md`, `mdsplus-tree.md`, `eqdsk-metadata.md`, `fusion-fair.md`.

### 7.2 Discharge log (fusion-experiment-log)

```text
Log today's EAST discharges: shot numbers, Ip/Bt/κ/δ, heating power, density target, configuration, and enabled diagnostics.
```

Templates in `templates/discharge-log.md`, `shot-index.md`, `anomaly-log.md`.

### 7.3 Grant proposal (fusion-proposal)

```text
Draft the research-plan section of a Chinese MOST fusion-special proposal, highlighting novelty and feasibility.
```

See `references/doe-ofes-proposal.md`, `eurofusion-proposal.md`, `most-fusion-proposal.md` (Chinese).

---

## 8. Analysis Chain: data-analysis → diagnostics → machine-ops

These three fusion-specific skills cover the full data-to-physics analysis chain.

### 8.1 Data analysis (fusion-data-analysis)

```text
Read this G-file (g060000.03000), compute ψ_N, ρ_tor, q-profile, and magnetic shear; then fit Te/ne profiles and compute power balance to check energy-conservation closure.
```

- Equilibrium: `static/fragments/equilibrium.md`; G-file format in `references/gfile-format.md`.
- Profiles: `static/fragments/profile.md`.
- Transport: `static/fragments/transport.md`; formulas in `references/power-balance-formula.md`.
- MHD stability: `static/fragments/mhd-stability.md`.
- Edge plasma: `static/fragments/edge-plasma.md`.
- OMFIT integration: `references/omfit-workflow-templates.md`.

**Reusable scripts** (pure stdlib):

```bash
python skills/fusion-data-analysis/scripts/read_eqdsk.py g060000.03000
python skills/fusion-data-analysis/scripts/fit_profile.py --help
python skills/fusion-data-analysis/scripts/power_balance.py --help
```

### 8.2 Diagnostics (fusion-diagnostics)

```text
Invert this Thomson-scattering signal for Te/ne and provide uncertainty propagation and spatial alignment.
```

Per-diagnostic workflows in `static/fragments/*.md`; shared methods in `references/calibration-principles.md`, `inversion-methods.md`, `uncertainty-propagation.md`.

### 8.3 Machine operations (fusion-machine-ops)

```text
Design an EAST H-mode discharge scenario: Ip/Bt/κ/δ, NBI+LHCD heating, density target, LSN configuration; mark the β_N and n/n_GW operating point.
```

Scenario templates in `references/scenario-templates.md`; disruption analysis in `static/fragments/disruption.md` + `references/disruption-mitigation.md`.

---

## 9. FAQ

**Q1: Why do some skills load `fusion-shared` when triggered?**
A: Terminology, constants, parameter definitions, data formats, and machine parameters are centralized in `fusion-shared`; skills load them on demand to avoid duplication and keep consistency.

**Q2: Do `fusion-data-analysis` scripts need numpy/MDSplus?**
A: No. `read_eqdsk.py`, `fit_profile.py`, and `power_balance.py` are pure stdlib and run directly.

**Q3: `H-mode` or `H mode`?**
A: `H-mode` (hyphenated); `ELMs` (plural, no apostrophe); `SOL` (all caps); `q_95`, `β_N`, `T_e` use subscripts. See `fusion-shared/core/terminology-ledger.md`.

**Q4: How do I keep terminology/units/numbers consistent?**
A: Use `fusion-polishing`, or run `python skills/fusion-shared/scripts/check_consistency.py <manuscript.md>` to scan variants, combined with `core/consistency-sweep.md`.

**Q5: What is authoritative for machine parameters?**
A: `fusion-shared/core/machine-database.md` is the single source of truth; re-check official documentation or the latest literature before submission.

**Q6: How do I extend a fusion subfield skill?**
A: Follow the contributing flow in the README: create `skills/fusion-<topic>/`, write `SKILL.md` + bilingual `README`, put fusion knowledge in `fusion-shared`, then update the skill index table.
