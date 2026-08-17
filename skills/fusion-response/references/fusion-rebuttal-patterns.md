# 聚变审稿回复模式 (Fusion Rebuttal Patterns)

Use this file when drafting or auditing a response to fusion / plasma-physics reviewer comments. It
echoes the gate families in `fusion-reviewer/references/fusion-domain-review-gates.md`, so the same
vocabulary the reviewer used (功率平衡不闭合, 平衡不一致, 诊断标定不足, 网格收敛不足) maps to a
concrete, evidence-first response pattern. Load `../../fusion-shared/core/terminology-ledger.md`
for canonical symbol spelling (H-mode, ELM, SOL, q_95, β_N, T_e, n_e) and
`../../fusion-shared/core/parameter-definitions.md` for definition red lines before drafting.

Keep the general rules from `static/core/stance.md` and `references/tone-and-stance.md`: never say
"we already stated this", never invent results or line numbers, map every change to a manuscript
location or a visible placeholder, and separate the response action from verified work status.

## Pattern key

For each gate family, the pattern is: reviewer comment → author-side action → weak "before" reply →
strong "after" reply → manuscript change. Use the "after" shape only when the author supplied the
fact; otherwise keep placeholders and mark `AUTHOR_INPUT_NEEDED`.

## 1. 等离子体物理门控 (plasma physics gate responses)

### 1.1 "功率平衡不闭合" (power balance does not close)

Reviewer comment example: "The quoted τ_E is not supported because the power balance does not
close; P_rad and dW/dt are not accounted for."

Author-side action: produce a full power-balance table with the source of each term
(P_ohm, P_aux absorbed power, P_rad from bolometry, dW/dt from W_MHD), define τ_E = W_MHD / P_loss,
and state the closure residual.

Weak before:

```text
We already accounted for radiated power in our analysis.
```

Strong after:

```text
We thank the reviewer for this point. We have added a complete power-balance table to Section 3
(Methods) stating P_ohm, P_aux, P_rad, and dW/dt for the reference discharge. The energy
confinement time is defined as τ_E = W_MHD / P_loss with P_loss = P_ohm + P_aux − dW/dt − P_rad.
The residual closes to within [X]% and the uncertainty on each term is [source].
```

Manuscript change: Methods power-balance subsection plus a table; the τ_E definition and closure
residual appear in the text and the table.

### 1.2 "平衡不一致" (equilibrium inconsistency: q-profile / β / geometry)

Reviewer comment example: "The β_N quoted in the abstract is inconsistent with the β_t, a, B_t, and
I_p given in Table 1, and the q-profile does not match the stated q_95."

Author-side action: reconcile β_N = β_t[%] · a[m] · B_t[T] / I_p[MA], restate the equilibrium code
and version (EFIT / LIUQE) and constraints, and regenerate the q-profile figure.

Weak before:

```text
The beta value is correct.
```

Strong after:

```text
We agree that the beta values should be reported from a single consistent equilibrium. We have
reconciled β_t, β_p, and β_N from the same EFIT reconstruction (code and version stated in
Section 2) and corrected Table 1 so that β_N = β_t[%] · a[m] · B_t[T] / I_p[MA] holds. The
q-profile figure now matches the q_95 quoted in the abstract.
```

Manuscript change: corrected Table 1, the equilibrium reconstruction description (code, version,
constraints), and the q-profile figure.

### 1.3 "边界条件不清" (boundary conditions / SOL / divertor not specified)

Reviewer comment example: "The SOL and divertor conditions are not specified, so the edge boundary
used in the transport analysis is unclear."

Author-side action: state the magnetic configuration (diverted vs limiter, X-point, strike point),
quote λ_q and q_peak with the measuring diagnostic, and reconcile edge parameters with the
equilibrium.

Strong after:

```text
We have added the boundary configuration to Section 2: the discharge is lower-single-null with the
strike point on the outer divertor target. The power decay length λ_q and peak target heat flux
q_peak are measured by [Langmuir probes / IR thermography] and quoted in Table 2 with their
uncertainty. These values are used as the boundary condition for the transport analysis.
```

Manuscript change: boundary-configuration paragraph plus an edge-parameter table.

## 2. 诊断门控 (diagnostic gate responses)

### 2.1 "诊断标定不足" (insufficient diagnostic calibration)

Reviewer comment example: "The absolute calibration of the [Thomson scattering / bolometry /
neutron] diagnostic is not described, so the quoted absolute densities and powers are unsupported."

Author-side action: state calibration type (absolute vs relative), calibration source, date, and the
calibration-to-measurement time gap, and propagate the calibration uncertainty into the profile.

Weak before:

```text
The diagnostic was calibrated before the experiment.
```

Strong after:

```text
We have expanded Section 2 to describe the calibration. The [diagnostic] was absolutely calibrated
on [date] using [calibration source]; the calibration-to-measurement gap was [X] days and the
calibration drift was [Y]%. We propagated this calibration uncertainty into the reconstructed
profile, giving an absolute uncertainty of [Z]% on n_e and T_e.
```

Manuscript change: calibration subsection (type, source, date, drift) plus an uncertainty statement
on the derived profile.

### 2.2 "剖面反演不确定度未给" (profile inversion uncertainty not reported)

Reviewer comment example: "The line-integrated measurement is inverted without stating the
inversion method or its uncertainty, especially near the axis."

Author-side action: name the inversion method (Abel inversion / onion peeling / Tikhonov), state the
regularization, and propagate inversion uncertainty to the profile and gradient.

Strong after:

```text
We used [Abel inversion with Tikhonov regularization], with the regularization strength chosen to
match the [χ² / noise floor]. We propagated the inversion uncertainty into the profile and into
the gradient R/L_T; near the magnetic axis the uncertainty increases to [X]%, which we now state
explicitly in Figure [n].
```

Manuscript change: inversion-method paragraph plus error bars or an uncertainty band on the profile
figure.

## 3. 模拟门控 (simulation gate responses)

### 3.1 "网格收敛不足" (insufficient grid convergence)

Reviewer comment example: "The simulation results are not shown to be converged with respect to the
grid resolution."

Author-side action: run a convergence study (result vs grid size) and state the production-grid
resolution and tolerance.

Weak before:

```text
The grid was fine enough.
```

Strong after:

```text
We added a grid-convergence study to Section 4. The [key observable] changes by less than [X]% when
the [radial/poloidal/toroidal] resolution is doubled, so the production grid of [spec] is converged
at the quoted tolerance. The convergence curve is shown in Figure [n].
```

Manuscript change: convergence-study figure plus a resolution statement in the methods.

### 3.2 "缺基准验证" (missing benchmark validation)

Reviewer comment example: "The code is not benchmarked against an analytic limit, another code, or
experimental data."

Author-side action: add a benchmark comparison with stated agreement, or narrow the claim.

Strong after:

```text
We agree that benchmark validation strengthens confidence in the simulation. We have added a
benchmark against [analytic limit / code X / experimental shot Y] in Section 4, with agreement of
[Z]% for [observable]. We also note the model validity limits in the same section.
```

Manuscript change: benchmark subsection and a comparison figure or table.

### 3.3 "代码版本未给" (code version not stated)

Reviewer comment example: "The code name and version are not stated, so the result is not
reproducible."

Author-side action: state code name, version (or commit hash), and key input settings.

Strong after:

```text
We have stated the code and version in Section 4: [code] version [v], commit [hash]. The key input
settings that determine the result ([setting 1], [setting 2]) are listed in Table [n].
```

Manuscript change: code-and-version statement plus a key-settings table.

## 4. 工程门控 (engineering gate responses)

### 4.1 "设计余量不足" (design margin not demonstrated)

Reviewer comment example: "The design does not state the margin between the operating load and the
allowable limit."

Author-side action: define the requirement, quote the load and the allowable, and state the margin.

Strong after:

```text
We have added the design requirements to Section 2. The peak [stress/temperature] under the
specified load is [L], the allowable is [A], and the margin is [A−L]/A = [M]%. The off-normal
(disruption / VDE) case is analyzed separately in Section 5.
```

Manuscript change: requirement/load/allowable/margin table plus an off-normal load case.

### 4.2 "材料辐照工况不匹配" (material irradiation conditions do not match service)

Reviewer comment example: "The material data are not matched to the expected neutron fluence and
dpa."

Author-side action: state fluence, dpa, temperature, and He/dpa ratio, and match the data or model
to those conditions.

Strong after:

```text
We agree that the irradiation conditions should be explicit. We have stated the expected neutron
fluence [n/m²], dose [dpa], irradiation temperature [K], and He/dpa ratio in Section 3, and we
selected material data that correspond to these conditions. Where data were extrapolated, we now
state the extrapolation range and its uncertainty.
```

Manuscript change: irradiation-conditions table plus a statement of data-to-condition matching.

## 5. 中文作者对齐 (Chinese-author alignment for fusion terminology)

When the author writes in Chinese, map their notes to concrete evidence requirements and keep the
terminology red lines from the ledger.

| Chinese note | Risk | Better handling |
|---|---|---|
| `功率平衡已经闭合` | Unsupported | Request the full P_ohm / P_aux / P_rad / dW/dt table and the closure residual |
| `平衡是 EFIT 算的` | Missing version/constraints | Request code version, magnetic constraints, and the β_N reconciliation |
| `诊断已经标定` | Missing traceability | Request calibration source, date, drift, and propagated uncertainty |
| `网格已经收敛` | Unsupported | Request the convergence study (result vs grid size) and production resolution |
| `放电间重复性没问题` | Missing statistics | Request shot list, mean ± std (or SEM), and any outlier-shot exclusion |
| `剖面拟合得很好` | Missing residuals | Request fit function, χ²/ndf, residuals, and gradient error R/L_T |

Terminology red lines to preserve in every reply:

- H-mode / L-mode / I-mode with hyphen; ELMs (not ELM's); SOL uppercase.
- Subscripts canonical: T_e, T_i, n_e, n_i, q_95, β_N, τ_E, Z_eff, λ_q; never Te, q95, beta N.
- β_t, β_p, β_N are three different quantities; do not interchange them in a reply.
- τ_E definition must be stated (W_MHD/P_loss vs W_th/(P_heat−dW/dt)).
- Unit consistency: MW for power, MJ for stored energy, T for field, MA for current, MW/m² for heat
  flux; keep the same unit in the reply and the manuscript.
