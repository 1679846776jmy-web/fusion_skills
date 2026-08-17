# 聚变领域审稿门控 (Fusion Domain Review Gates)

Use this file inside `fusion-reviewer` after the shared manuscript fact base is clear. These are
claim-dependent stress tests for fusion / plasma-physics manuscripts, organized into four gate
families. They do not create specialist reviewer identities and do not replace the source-grounded
review axes (originality, significance, interdisciplinary readership, technical soundness,
readability).

Apply only the gate families triggered by the manuscript. Convert each gate into normal reviewer
prose and do not expose gate names, routing tables, or this file's internal structure in the final
report. For symbol conventions and canonical spellings, load
`../../fusion-shared/core/terminology-ledger.md`; for parameter definitions (q_95, β_N, τ_E, λ_q,
R/L_T …), load `../../fusion-shared/core/parameter-definitions.md`; for units and conversions, load
`../../fusion-shared/core/physics-constants.md`.

A concern is `Major` only when it affects the central contribution or the reader's confidence in the
evidence chain. Use `Minor` for terminology, local clarity, figure/table presentation, or
non-central reporting gaps. Never invent a gate failure that the supplied material does not show.

## 1. 等离子体物理门控 (Plasma physics gates)

Use for manuscripts whose claims rest on equilibrium reconstruction, power balance, confinement,
stability, edge physics, or transport.

### 1.1 平衡一致性 (equilibrium consistency: q-profile / β / geometry self-consistency)

Check:

- Are the equilibrium inputs and outputs internally consistent? q_95, q_0, β_N, β_p, β_t, l_i, κ,
  δ, R_axis, and the separatrix geometry must all come from the same equilibrium reconstruction.
- Is the reconstruction code and version named (EFIT / LIUQE / other), and are the magnetic
  constraints stated (magnetic probes, MSE, polarimetry, motional Stark effect)?
- Is β_N = β_t[%] · a[m] · B_t[T] / I_p[MA] consistent with the quoted β_t, a, B_t, and I_p? A
  mismatch across the abstract, table, and figure is a Major reconciliation failure.
- Does the q-profile support the claimed rational surfaces (q = m/n) for any mode analysis?

Typical revision direction: report the equilibrium code, version, and constraints; reconcile β,
β_N, q_95, and geometry values across text, tables, and figures; show the flux-surface geometry
(κ, δ, X-point) used for profile mapping.

### 1.2 能量守恒 (power balance closure)

Check:

- Is the power balance written and closed to a stated tolerance?
  P_ohm + P_aux = dW/dt + P_rad + P_loss. Confirm P_ohm, P_aux (NBI + ECRH + ICRH + LHCD absorbed
  power), P_rad (bolometry), dW/dt (from W_MHD), and P_loss are all quoted with consistent units
  (MW, MJ).
- Is τ_E defined explicitly as W_MHD / P_loss or W_th / (P_heat − dW/dt)? The two are different and
  must not be interchanged (see parameter-definitions red lines).
- If H98(y,2) or another confinement enhancement factor is quoted, is the reference scaling law and
  its version stated?

Typical revision direction: state the full power-balance table with source of each term, define
τ_E, and give the closure residual and its uncertainty. A manuscript that quotes τ_E without a
defensible P_loss is not yet established.

### 1.3 边界条件 (boundary conditions: SOL / divertor / limiter)

Check:

- For diverted discharges, is the strike-point / X-point configuration, LCFS, and separatrix stated?
- Are SOL and divertor quantities (λ_q, q_peak, q_∥, detachment state, T_e,target) reported with the
  diagnostic that measured them (Langmuir probes, IR thermography, bolometry)?
- Are limiter discharges distinguished from diverted discharges, and is the boundary condition
  (limiter vs divertor vs detached) matched to the profile and transport claims?
- If H-mode pedestal parameters (T_ped, n_ped, Δ_ped, p_ped) are quoted, is the pedestal location
  tied to the equilibrium (ψ_ped) and not assumed?

Typical revision direction: specify the boundary configuration, quote λ_q / q_peak with uncertainty
and diagnostic, and reconcile edge parameters with the equilibrium and the confinement analysis.

## 2. 诊断门控 (Diagnostic gates)

Use for manuscripts whose central claims depend on measured profiles, gradients, or derived
quantities.

### 2.1 标定溯源性 (calibration traceability)

Check:

- Is each diagnostic's calibration type (absolute vs relative), calibration source, date, and
  calibration-to-measurement time gap stated?
- Is the calibration traceable to a standard (e.g., a tungsten strip lamp for spectroscopy, a
  Rayleigh scattering signal for Thomson, a known neutron source for neutron yield)?
- Is calibration drift or in-situ re-calibration addressed?

Typical revision direction: report calibration source, date, and drift; for derived absolute
quantities (n_e, T_e, P_rad, Y_n), show the calibration chain and its uncertainty.

### 2.2 分辨率 (resolution)

Check:

- Are spatial resolution ΔR and temporal resolution Δt stated for every diagnostic that produces a
  profile or time series?
- Do the quoted resolutions support the claimed scale lengths? A gradient scale length L_T or λ_q
  shorter than the spatial resolution cannot be measured without deconvolution; flag the mismatch.
- Is the line-of-sight (LOS) geometry and any chord-to-profile mapping stated?

Typical revision direction: state ΔR / Δt, justify that measured features are resolvable, and
describe LOS geometry or channel layout.

### 2.3 系统误差 (systematic error)

Check:

- Are systematic effects (channel-to-channel relative gain, stray light, vignetting, alignment,
  calibration drift, background subtraction, passive vs active component) identified and propagated?
- For CXRS, is the passive contribution subtracted and its uncertainty propagated?
- For ECE, is the optically-thick assumption checked and is the radiometer cross-calibrated?

Typical revision direction: separate systematic from random error, propagate both, and state which
systematics dominate the final profile uncertainty.

### 2.4 剖面反演不确定度 (profile inversion uncertainty)

Check:

- For line-integrated data (interferometry, bolometry, SXR), is the inversion method (Abel
  inversion, onion peeling, Tikhonov regularization) named, and is the regularization strength
  justified?
- Is inversion uncertainty propagated into the reconstructed profile, especially near the magnetic
  axis where inversion error is amplified?
- Is the inversion error carried through to derived gradients such as R/L_T?

Typical revision direction: state the inversion method and regularization, propagate inversion
uncertainty to the profile and its gradient, and report the uncertainty near the axis.

## 3. 模拟门控 (Simulation gates)

Use for manuscripts whose claims depend on numerical simulation (equilibrium, transport, MHD,
gyrokinetic, edge, or whole-device codes).

### 3.1 网格收敛性 (grid convergence)

Check:

- Is grid convergence demonstrated (grid refinement, Richardson extrapolation, or an explicit
  statement that results are insensitive to mesh resolution at the quoted tolerance)?
- Are radial, poloidal, toroidal, and velocity-space resolutions stated where relevant?

Typical revision direction: show a convergence study (result vs grid size) and state the
production-grid resolution and tolerance.

### 3.2 模型适用性 (model applicability)

Check:

- Is the physical regime consistent with the model? Ideal vs resistive MHD, fluid vs gyrokinetic,
  collisionless vs collisional, Maxwellian vs non-Maxwellian.
- Are the model's validity limits (β, collisionality, ρ*, wave frequency) stated and respected?
- Are the closure models or transport models (TGLF, NEO, BOUT++, SOLPS, etc.) appropriate for the
  reported regime?

Typical revision direction: justify model applicability to the regime, state the validity limits,
and acknowledge where the model is used beyond its tested range.

### 3.3 基准验证 (benchmark validation)

Check:

- Is the code benchmarked against an analytic limit, another code (code-code comparison), or
  experimental data?
- Are benchmark cases and their agreement (or discrepancy) reported quantitatively?

Typical revision direction: add benchmark comparisons with stated agreement, or narrow the claim
when a benchmark is absent.

### 3.4 代码版本 (code version)

Check:

- Is the code name, version (or commit hash), and key input settings stated?
- Are input files or a reproducibility archive referenced?

Typical revision direction: state code and version, and make inputs available or summarize the key
settings that drive the result.

## 4. 工程门控 (Engineering gates)

Use for manuscripts whose central contribution is a component, system, or device design (magnets,
blanket, divertor, PFC, vacuum vessel, heating systems, tritium systems).

### 4.1 设计余量 (design margin)

Check:

- Are design requirements defined before performance is interpreted?
- Are structural, thermal, and electromagnetic loads quantified, and is the margin to the limit
  stated (e.g., stress vs allowable, temperature vs limit)?

Typical revision direction: define the requirement, quote the load and the allowable, and state the
margin explicitly.

### 4.2 安全裕度 (safety margin)

Check:

- Are off-normal and accident loads addressed (disruption loads, VDE, runaway electrons, MGI / SPI,
  loss of cooling, seismic)?
- Are safety factors or design limits stated against the relevant code or standard?

Typical revision direction: add off-normal load cases and state the safety factor or code basis.

### 4.3 可制造性 (manufacturability)

Check:

- Are tolerances, material choices, joining/welding methods, and inspection stated?
- Is the claimed manufacturability demonstrated at the relevant scale (proof of concept vs
  production)?

Typical revision direction: state tolerances, joining, and inspection, or narrow the
manufacturability claim to the demonstrated scale.

### 4.4 材料辐照工况 (material irradiation conditions)

Check:

- Are the irradiation conditions (neutron fluence, dpa, temperature, He/dpa ratio) matched to the
  claimed service environment?
- Is the material response (swelling, He embrittlement, transmutation, tritium retention) supported
  by data or validated models?

Typical revision direction: state fluence/dpa/temperature and match the material data or model to
those conditions, or narrow the claim.

## 5. 门控在审稿流程中的用法 (How the gates plug into the reviewer workflow)

- Load this file only inside an isolated reviewer context, after the manuscript fact base is
  extracted.
- Map each triggered gate to a `technical-concern-taxonomy.md` axis and emit a concern only when the
  supplied material actually shows the gap.
- Anchor every concern with a stable ID, a faithful `claim_pointer`, and a verifiable
  `evidence_pointer` (section / figure / table, or `location not provided`).
- Convert gate findings into normal reviewer prose; never dump gate names into the report.
