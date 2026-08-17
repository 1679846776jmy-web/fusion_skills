# 放电间重复性分析 (Shot-to-Shot Variability)

Use this file when the manuscript reports a result averaged over several discharges ("shots") of the
same scenario, or when a reviewer challenges whether a single-shot result generalizes. Load
`../../fusion-shared/core/parameter-definitions.md` for the scenario-defining parameters (I_p, B_t,
n_e target, P_aux, q_95, β_N) and `../../fusion-shared/core/terminology-ledger.md` for canonical
spelling (H-mode, L-mode, ELM, shot, flat-top).

## 1. 什么是"同一放电场景" (What counts as the same discharge scenario)

Before computing variability, define the scenario and the time window:

- Machine-state matching: wall conditioning (boronization, lithium coating), divertor
  configuration, and recent disruptions change the wall state and therefore the edge conditions.
- Control matching: I_p, B_t, line-averaged density target ⟨n_e⟩, auxiliary power P_aux, and
  magnetic configuration (κ, δ, SN/DN) must match to the stated tolerance.
- Time-window selection: quote quantities in the current flat-top or in a stated phase (before or
  after the L-H transition); do not average across an ELM burst or a sawtooth without stating it.

A "scenario" is only as homogeneous as these matching criteria. Report them; do not assume them.

## 2. 统计量与公式 (Summary statistics)

For N shots of the same scenario, measuring a scalar quantity x (e.g., W_MHD, τ_E, β_N, λ_q,
q_peak, Y_n):

- Sample mean:

  x̄ = (1/N) Σᵢ xᵢ

- Sample variance (Bessel-corrected):

  s² = [1/(N−1)] Σᵢ (xᵢ − x̄)²

- Sample standard deviation:

  s = √(s²)

- Standard error of the mean (the appropriate error bar when the claim is about the scenario mean):

  SEM = s / √N

- Coefficient of variation (dimensionless scatter):

  CV = s / x̄

Report mean ± s (or mean ± SEM) and state which one the error bar represents. Use s when the claim
is about shot-to-shot spread; use SEM when the claim is about the precision of the scenario mean.
Never label an error bar without defining it.

## 3. 散布与分布 (Spread and distribution)

- Quote min–max range, interquartile range (IQR), or percentiles for skewed quantities such as
  ELM energy loss ΔW_ELM or peak heat flux q_peak.
- With small N (typical tokamak datasets have N = 3–20 shots), a normal approximation is often
  unjustified; report the actual values or a box plot rather than a parametric confidence interval.
- Distinguish discharge-to-discharge scatter (the ensemble spread) from within-shot measurement
  noise (the diagnostic error on a single shot). They are different quantities and both must be
  reported where relevant.

## 4. Outlier shot 剔除准则 (Outlier shot rejection criteria)

Only exclude a shot with a documented, preferably physics-based, reason. Silent exclusion is a
Major reporting failure.

### 4.1 Physics-based exclusion (preferred)

Exclude and document when the shot left the scenario:

- disruption or VDE during the analysis window;
- H-L back transition, impurity influx, or radiative collapse;
- loss of a heating source (NBI trip, ECRH fault) that changed P_aux;
- massive gas injection (MGI) or shattered pellet injection (SPI) trigger;
- a diagnostic failure on that shot (e.g., a channel out of range).

State the exclusion criterion and the number excluded: "3 of 15 shots were excluded because of a
disruption during the analysis window."

### 4.2 Statistical detection (use only with a declared threshold)

- Modified Z-score (robust to outliers):

  Mᵢ = 0.6745 · (xᵢ − median(x)) / MAD, where MAD = median(|xᵢ − median(x)|).
  Flag |Mᵢ| > 3.5 as a candidate outlier.

- Grubbs' test (for suspected single outlier):

  G = maxᵢ |xᵢ − x̄| / s, compared to the Grubbs critical value at the chosen α for N.

- Chauvenet's criterion (use with caution at small N): reject a point whose two-sided probability
  of occurrence, given the sample mean and s, is below 1/(2N).

Statistical flagging identifies a candidate, but the final exclusion still needs a physics reason.
Report the test, threshold, and which shots were excluded and why.

## 5. 报告清单 (Reporting checklist)

- Number of shots N and the scenario-matching criteria (I_p, B_t, n_e, P_aux, configuration, wall
  state).
- Analysis time window (flat-top, or phase relative to L-H transition).
- Mean ± s and/or SEM, with the error-bar definition stated.
- Scatter (range or IQR) and any notable skew.
- Number of excluded shots, the exclusion criterion, and the test/threshold if a statistical test
  was used.
- Whether the claim is about the scenario mean or the spread; do not overstate a small-N mean.

## 6. 审稿风险提示 (Reviewer-risk notes)

- "N = 1" central claim is the most common Major concern; a reviewer will ask for the scan and the
  repeatability.
- An error bar that is neither s nor SEM is ambiguous; label it.
- Excluding an outlier without a documented reason is treated as potential cherry-picking.
- A conclusion about the scenario requires N ≥ 3 and a stated spread; single-shot claims must be
  framed as single-shot.
