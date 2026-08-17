---
name: fusion-data
description: >-
  Prepare, audit, or revise Data Availability statements, data repository plans, dataset citations,
  and FAIR metadata checklists for manuscripts — plus manage fusion-domain experimental data. Use
  when the user asks about data availability, research data sharing, repository selection, accession
  numbers, restricted or sensitive data, source data, supplementary datasets, DataCite-style dataset
  references, FAIR metadata for academic publication, or Chinese-to-English data availability
  wording; and for fusion data tasks such as reading core_profiles/equilibrium/summary via pyimas,
  navigating MDSplus shot/tree/node signal paths, managing eqdsk shot/time/equilibrium-version
  metadata, or applying fusion FAIR with shot+time dual keys.
  Also trigger on general academic-writing data needs even without a journal name, such as writing
  a data availability statement for any journal, code/data sharing sections, repository selection
  while writing a paper, and Chinese phrasings like 数据可用性声明、数据可用性、数据共享、代码可用性、
  学术写作数据声明、写数据声明、数据存放、数据仓库选择, and fusion-domain phrasings like
  IMAS 数据访问、IDS 读取、MDSplus、eqdsk 元数据、聚变数据 FAIR、放电数据管理、平衡数据、剖面数据、
  G-file、数据格式规范.
metadata:
  author: Yuan1z skill, refactored into static/dynamic layers; fusion domain injected
---

# Fusion Data — Router

This skill is split into two layers:

- A **static layer** under `static/` that holds versioned, reusable content fragments (the default stance and source hierarchy, the Chinese-user operating mode, and the workflow with output format).
- A **dynamic layer** (this file plus `manifest.yaml`) that loads the core every time and reaches for the deeper policy/repository/FAIR references — and the fusion data-format references — only when a step needs them.

The fusion-domain layer links to the shared knowledge base rather than duplicating it: IMAS/IDS, MDSplus, and eqdsk field conventions live in `../fusion-shared/core/data-formats.md` (sections 2–3), with terminology in `../fusion-shared/core/terminology-ledger.md` and parameter definitions in `../fusion-shared/core/parameter-definitions.md`. The skill-level references under `references/` expand the shared conventions into operational checklists.

Do not try to apply the data-availability logic from memory or from this router. Always load fragments from disk as described below.

## Routing protocol

Follow these four steps every time the skill is invoked.

### 1. Load the manifest and the core layer

Read [manifest.yaml](manifest.yaml). Then read every file listed under `always_load`:

- `static/core/stance.md` — what the data-availability package is, the default stance, and the source hierarchy.
- `static/core/chinese-mode.md` — how to operate when the user writes in Chinese (accept Chinese, draft English, convert terms precisely).
- `static/core/workflow.md` — the eight-step workflow and the output format.

### 2. No content axis — confirm journal and language inline

Unlike fusion-writing or fusion-figure, fusion-data has no fragment axis. Its variation is handled at runtime, not by loading different content bodies:

- **journal/article type** — if journal-specific instructions conflict with this skill, follow the journal.
- **access route** — each dataset is classified into one route (public repository, controlled access, within paper, reused public, third-party restricted, justified request, or not applicable).
- **user language** — if the user writes Chinese, follow `core/chinese-mode.md` and add the 中文核对 block.

### 3. Run the workflow

Follow the eight-step workflow in `core/workflow.md`: identify the journal, inventory every supporting dataset, classify each into one access route, choose repository and identifier strategy before drafting, draft the statement with explicit dataset-to-location mapping, add formal dataset citations, run the FAIR/metadata audit, and return ready-to-paste text plus unresolved fields.

Do not invent DOIs, accession numbers, repository names, licences, embargo dates, ethics approvals, access committees, or data-use conditions. Flag "available upon request" as weak unless there is a specific legal, ethical, commercial, or third-party restriction.

### 4. Reach for references only when needed

The files under `references/` are deep references, not defaults. Open them on demand per the `references.on_demand` table in the manifest — for example `references/policy-principles.md` for the governing rules and edge cases, `references/repository-and-identifiers.md` for repository/accession/DOI choices, `references/statement-patterns.md` for ready-to-adapt statements, `references/fair-metadata-checklist.md` for the FAIR audit, `references/chinese-author-alignment.md` for Chinese wording, and `references/source-basis.md` to justify a rule with its official source.

When the target is the flagship journal Nature, also open
`references/nature-article-requirements.md` for statement placement,
mandatory-deposition routing, central-code review access, materials and
structure-file checks. ("nature" here names the journal, not the skill family.)

For fusion-domain data tasks, reach for the four fusion references on demand:
`references/imas-access.md` (IMAS/IDS access via pyimas), `references/mdsplus-tree.md`
(MDSplus shot/tree/node navigation), `references/eqdsk-metadata.md` (eqdsk metadata
management), and `references/fusion-fair.md` (fusion FAIR with shot+time dual keys).
Open the shared `../fusion-shared/core/data-formats.md` first whenever a field
convention is in question.

## Why this split

- The static layer is versioned and reviewable; the core stays small for a normal statement.
- The dynamic layer keeps each invocation cheap: the policy, repository, and FAIR depth load only when a step needs them.
- The router itself is short on purpose. Update fragments and references, not this file, when adding scope.
- This structure mirrors `fusion-writing`, `fusion-polishing`, `fusion-reader`, `fusion-figure`, `fusion-academic-search`, and `fusion-response`.
