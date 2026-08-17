---
name: fusion-diagnostics
description: >-
  Calibrate, invert, and propagate uncertainty for fusion plasma diagnostic
  measurements across the eight standard diagnostics: Thomson scattering
  (Thomson散射 / 汤姆逊散射), electron cyclotron emission (ECE, 电子回旋辐射),
  charge exchange recombination spectroscopy (CXRS, 电荷交换复合光谱),
  bolometry (辐射热测量 / bolometry), neutron diagnostics (中子诊断), Motional
  Stark Effect (MSE, 运动斯塔克效应), reflectometry (反射仪), and Langmuir probes
  (朗缪尔探针). Use when the user asks about diagnostic calibration (标定/校准),
  wavelength calibration (波长校准), temperature or density profile inversion
  (温度/密度剖面反演), radiation temperature (辐射温度), optically thick/thin ECE
  (光厚/光学薄判定), Abel inversion (Abel反演), radiated power reconstruction
  (辐射功率重建), Z_eff estimation (Z_eff 估计), neutron yield (中子产额), DD/DT
  discrimination (DD/DT 中子甄别), fast-ion loss (快离子损失), pitch angle (螺距角),
  cutoff density (截止密度), plasma position tracking (等离子体位置追踪),
  turbulence spectra (湍流谱), I-V characteristic fitting (I-V 特性拟合),
  SOL/divertor parameters (SOL/偏滤器参数), uncertainty propagation (不确定度/误差
  传播), or cross-diagnostic validation (跨诊断交叉校验). Also trigger on Chinese
  phrasings like 诊断标定、反演、误差传播、剖面重建、辐射功率、离子温度、旋转速度、
  杂质密度、电子温度剖面、密度剖面、被动分量扣除、中子产额标定、辐射温度标定.
---

# Fusion Diagnostics Analysis — Router

This skill is split into two layers:

- A **static layer** under `static/` that holds versioned, reusable content
  fragments: the common diagnostic stance and workflow (`static/core/`), plus one
  fragment per diagnostic (`static/fragments/`) covering physics, calibration,
  inversion/fit, uncertainty, and pitfalls.
- A **dynamic layer** (this file plus `manifest.yaml`) that detects which
  diagnostic(s) the request concerns and loads only the matching fragment(s).

Do not apply diagnostic logic from memory or from this router. Always load
fragments from disk as described below.

## Routing protocol

Follow these five steps every time the skill is invoked.

### 1. Load the manifest and the core layer

Read [manifest.yaml](manifest.yaml). It declares the single content axis
(`diagnostic`), the eight allowed values, the fragment each value maps to, and the
on-demand references.

Also read every file listed under `always_load`:

- `../fusion-shared/core/terminology-ledger.md` — canonical bilingual terminology and symbol conventions.
- `../fusion-shared/core/parameter-definitions.md` — standard plasma parameter definitions.
- `../fusion-shared/core/physics-constants.md` — physical constants, unit conventions, fusion reaction energies.
- `static/core/stance.md` — diagnostics red lines (calibration traceability, resolution/error reporting, inversion declaration, units, shot+time keys, active/passive separation).
- `static/core/workflow.md` — the six-step common diagnostics workflow and output format.

### 2. Detect the `diagnostic` axis

Decide which diagnostic(s) the request concerns using the manifest's `detect:`
hint. State the detected value(s) in one short line to the user before analyzing,
so they can correct you cheaply. `diagnostic` is `multi: true`: a request may span
several diagnostics (e.g. cross-checking `T_e` from TS and ECE, or validating
`n_e` from reflectometry against Thomson scattering). Load every fragment whose
content would materially change the analysis.

### 3. Load the matching fragment(s)

For each detected value, Read the file mapped under `axes.diagnostic.values`. Do
**not** read every fragment in `static/fragments/` — load only what step 2
selected. If the diagnostic is genuinely ambiguous and the choice changes the
analysis, ask the user a single targeted question rather than guessing.

### 4. Run the workflow

Follow the six-step workflow in `static/core/workflow.md` for each diagnostic:
identify diagnostic + measurand + geometry/LOS → load raw signal + calibration →
invert/fit to the physical quantity → propagate uncertainty → cross-check against
an independent diagnostic → report quantity + uncertainty + provenance.

Apply the loaded fragment's physics, calibration, inversion/fit, and pitfall
sections in that order. Do not invent calibration constants, cross-sections,
rate coefficients, cutoff values, or geometry numbers — take them from the
loaded shared core files or flag them as missing inputs.

### 5. Reach for references only when needed

The files under `references/` are deep references, not defaults. Open them on
demand per the `references.on_demand` table in the manifest — for example
`references/calibration-principles.md` when absolute vs relative calibration or
calibration drift must be decided, `references/inversion-methods.md` when an
Abel/deconvolution/tomography step must be chosen, and
`references/uncertainty-propagation.md` when propagating calibration error to a
physical quantity or building profile error bars. Load
`../fusion-shared/core/machine-database.md` when machine parameters (`B_t`, `R_0`,
`a`) are needed to map frequency→position or evaluate cutoff/cyclotron conditions,
and `../fusion-shared/core/data-formats.md` when raw-signal access (MDSplus,
HDF5/NetCDF, IMAS/IDS) or `(shot, time)` metadata conventions are involved.

## Boundary

- `fusion-diagnostics` owns the **diagnostic measurement chain**: calibration,
  inversion, uncertainty, and cross-diagnostic validation.
- Route equilibrium reconstruction, profile fitting/transport, and MHD stability
  analysis to `fusion-data-analysis`.
- Route machine parameters, discharge scenarios, and disruption analysis to
  `fusion-machine-ops`.
- Route manuscript writing/polishing of a diagnostic paper to `fusion-writing` /
  `fusion-polishing`.

## Why this split

- The static layer is versioned and reviewable; adding a new diagnostic is one
  fragment plus one manifest line.
- The dynamic layer keeps each invocation cheap: only the fragments relevant to
  this request enter context.
- The router itself is short on purpose. Update fragments and references, not
  this file, when adding scope.
- Shared knowledge lives in `fusion-shared`, never copied here; load it by
  relative path so one update applies everywhere.
