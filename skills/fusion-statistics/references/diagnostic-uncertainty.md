# 诊断测量不确定度传播 (Diagnostic Measurement Uncertainty Propagation)

Use this file when the manuscript reports a measured profile, power, or yield and needs to propagate
calibration and inversion errors into the derived quantity. Load
`../../fusion-shared/core/terminology-ledger.md` for diagnostic and calibration terms (absolute vs
relative calibration, Abel inversion, LOS, SNR) and `../../fusion-shared/core/physics-constants.md`
for unit conversions (keV, MW, m^-3).

## 1. 不确定度传播通则 (General error propagation)

For a derived quantity y = f(x₁, x₂, …, x_k) with independent inputs:

- Variance propagation:

  σ_y² = Σᵢ (∂y/∂xᵢ)² σ_{xᵢ}²

- If inputs are correlated with covariance Cov(xᵢ, xⱼ), add the cross terms:

  σ_y² = Σᵢ (∂y/∂xᵢ)² σ_{xᵢ}² + 2 Σ_{i<j} (∂y/∂xᵢ)(∂y/∂xⱼ) Cov(xᵢ, xⱼ)

- Relative error for multiplicative forms: if y = a·b/c, then (σ_y/y)² ≈ (σ_a/a)² + (σ_b/b)² +
  (σ_c/c)².

State which inputs are treated as independent and which are correlated. Calibration and signal
errors are usually independent; two channels sharing one calibration source are correlated.

## 2. 标定误差 → 剖面误差 (Calibration error to profile error)

For a linear calibration T_e = a·S + b, where S is the measured signal and (a, b) are the
calibration coefficients with uncertainties σ_a and σ_b, and σ_S is the signal (photon/voltage)
uncertainty:

- σ_T² = S² σ_a² + a² σ_S² + σ_b²

So a relative calibration error of 5% on a (σ_a/a = 0.05) contributes roughly 5% to T_e, added in
quadrature with the signal noise. Report σ_a, σ_S, and σ_b separately; do not fold them into a
single unexplained number.

## 3. Abel 反演误差 (Abel inversion error)

Line-integrated diagnostics (interferometry for density, bolometry for radiated power, SXR for
emissivity) invert an integral along the line of sight. Common approaches and their error behavior:

- Onion-peeling / discretized Abel: error propagates from the outermost channel inward and is
  amplified toward the magnetic axis; the inner-channel error can be several times the outer-channel
  error.
- Tikhonov regularization: trades noise amplification against resolution; the regularization
  parameter λ must be chosen and justified (L-curve, generalized cross-validation, or a stated
  noise floor). Too little regularization amplifies noise near the axis; too much over-smooths the
  profile.

Report:

- the inversion method and, for regularization, the parameter and its selection rule;
- the propagated profile uncertainty as a function of radius, especially near the axis;
- the effect of the inversion on the gradient R/L_T = −R ∇T/T, since gradient error is what enters
  transport conclusions.

## 4. 拟合误差 (Fit error from least squares)

When the profile is parameterized and fitted (polynomial, tanh, Gaussian), the parameter
uncertainties come from the fit covariance matrix C = (Jᵀ W J)⁻¹, where J is the Jacobian of the
model with respect to the parameters and W = diag(1/σᵢ²) are the per-point weights.

- Parameter uncertainty: σ_{p_k} = √(C_{kk})
- Parameter correlation: ρ_{ij} = C_{ij} / √(C_{ii} C_{jj})
- Goodness of fit: reduced χ² = χ²/ndf = (1/ndf) Σᵢ (yᵢ − f(xᵢ))² / σᵢ², with ndf = (number of
  points − number of parameters).

Report σ_{p_k} from the covariance, not a guessed "±10%", and report χ²/ndf so the reader can judge
whether the model actually describes the data.

## 5. 各诊断的典型误差项 (Diagnostic-specific error terms)

- Thomson scattering (TS): relative channel calibration, Rayleigh-scattering absolute calibration,
  stray light subtraction, detector noise per channel.
- ECE radiometer: radiation-temperature calibration, optically-thick assumption, channel-to-channel
  relative calibration, and (for T_e) the optical-depth correction at the edge.
- CXRS: active-vs-passive separation, spectral fit error, beam attenuation, and the charge-exchange
  cross-section used to convert intensity to density.
- Bolometry: foil calibration, Abel inversion (section 3), and the geometric emissivity assumption.
- Neutron yield: detector absolute calibration to a known source, detector efficiency, and the
  DD/DT branching assumption when the fuel mix is not measured.

## 6. 报告清单 (Reporting checklist)

- Calibration type, source, date, and its uncertainty (σ_a, σ_b) for every calibrated diagnostic.
- Inversion method and regularization (or channel-error propagation) with the radial error profile.
- Fit method, parameter covariance, and reduced χ² where a model is fitted.
- A single combined uncertainty on each headline quantity (T_e, n_e, P_rad, Y_n, q_peak), plus a
  statement of which term dominates.

## 7. 审稿风险提示 (Reviewer-risk notes)

- "Error bars" without a source (calibration vs signal vs fit vs shot-to-shot) are the most common
  reviewer challenge; label the source.
- Inversion uncertainty omitted near the axis is a Major concern for any on-axis claim.
- A fit uncertainty that ignores parameter correlation (e.g., pedestal width and top in a tanh fit)
  can understate the true error; use the covariance.
- Do not report measurement uncertainty and shot-to-shot scatter as if they were the same quantity.
