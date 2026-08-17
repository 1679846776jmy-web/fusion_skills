# `fusion-shared` Shared Knowledge Base

[中文说明](README.md)

`fusion-shared` is the shared reference knowledge base for the fusion-domain research skill library and its **single source of truth**. It is not a standalone workflow — other `fusion-*` skills load a specific file on demand.

## What It Contains

- `core/terminology-ledger.md` — 353 bilingual fusion terms + symbol conventions.
- `core/physics-constants.md` — physical constants, fusion reaction energies, unit conventions & conversions.
- `core/parameter-definitions.md` — standard plasma parameter definitions (β_N, q_95, τ_E, n_GW, λ_q, …).
- `core/data-formats.md` — eqdsk/G-file, MDSplus, IMAS/IDS, HDF5/NetCDF field conventions.
- `core/machine-database.md` — machine parameter DB (EAST, DIII-D, NSTX-U, KSTAR, W7-X, JET, ITER, CFETR).
- `core/consistency-sweep.md` — manuscript consistency audit (terminology/unit/number/figure reconciliation).
- `journal-formats/` — 7 fusion journal formats (NF/PPCF/PoP/FED/PST/NME/FST).
- `scripts/check_consistency.py` — standalone terminology-variant scanner.

## How To Use It

- Load only the exact file requested; do not preload the whole package.
- Treat `core/` and `journal-formats/` as shared definitions, not standalone workflows.
- Terminology, symbols, units, parameter definitions, and machine parameters are authoritative here.

## Referencing Rule

- Other skills load these files via relative paths `../fusion-shared/core/...` or `../fusion-shared/journal-formats/...`.
- Do not copy this package's content into individual skills — that causes drift.
