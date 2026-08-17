# 剖面拟合误差估计 (Profile Fit Error Estimation)

Use this file when the manuscript fits radial profiles (T_e, T_i, n_e, rotation) with polynomial,
tanh, or Gaussian functions and needs to report fit residuals, confidence intervals, and gradient
errors such as R/L_T. Load `../../fusion-shared/core/parameter-definitions.md` for the definition
R/L_T = −R ∇T/T and the pedestal parameters (T_ped, n_ped, Δ_ped, p_ped), and
`../../fusion-shared/core/terminology-ledger.md` for symbol conventions.

## 1. 拟合函数族 (Fitting function families)

- Polynomial: y(ρ) = Σ_k a_k ρ^k. Stable only at low order; high-order polynomials oscillate
  between points and give unreliable gradients. State the order and justify it.
- tanh (pedestal): the standard pedestal model

  y(ρ) = (A − B)/2 · tanh((ρ_mid − ρ)/w) + (A + B)/2

  where A and B are the pedestal top and bottom values, ρ_mid the pedestal location, and w the
  half-width. Δ_ped is proportional to w (state the proportionality used, e.g., Δ_ped = 4w or the
  full-width convention).
- Gaussian: y(ρ) = y₀ exp(−ρ² / w²) (or with a peak location), used for peaked profiles or a
  localized feature.

State the function, the free parameters, and the radial coordinate (ρ_tor, ρ_pol, or r/a).

## 2. 残差与拟合优度 (Residuals and goodness of fit)

- Residuals: rᵢ = yᵢ − f(ρᵢ). Plot them; systematic structure in the residuals means the model
  form is wrong, not just noisy.
- Weighted sum of squares: χ² = Σᵢ (yᵢ − f(ρᵢ))² / σᵢ², with σᵢ the per-point measurement error.
- Reduced chi-squared: χ²/ndf, with ndf = N_points − N_params. χ²/ndf ≈ 1 indicates the model and
  the error bars are consistent; χ²/ndf ≫ 1 means under-fitting or underestimated errors; χ²/ndf ≪ 1
  means overestimated errors or over-fitting.

Report χ²/ndf and show residuals (or state them). A fit without χ²/ndf is not auditable.

## 3. 置信区间 (Confidence intervals)

- From the fit covariance C = (Jᵀ W J)⁻¹, the 1σ uncertainty on parameter p_k is σ_{p_k} = √(C_{kk}).
- A confidence interval on a derived quantity g(p) uses the same covariance:

  σ_g² = ∇gᵀ C ∇g

  where ∇g is the gradient of g with respect to the parameters.

- For small N_points, replace the normal 1σ with a Student-t interval using ndf degrees of freedom
  when the residuals justify it.

Report the confidence interval source (covariance from the fit, or bootstrap) and its level (1σ,
95%).

## 4. R/L_T 梯度误差 (R/L_T gradient error)

For a temperature profile T(ρ), the normalized gradient is R/L_T = −R (dT/dρ)(dρ/dr) / T (with
R/L_T = −R ∇T/T in the definition file; state the coordinate form used).

Propagating fit errors:

- If dT/dρ comes from the fit parameters, compute σ_{dT/dρ} from the parameter covariance, then
  combine with σ_T:

  (σ_{R/L_T} / (R/L_T))² ≈ (σ_{dT/dρ} / (dT/dρ))² + (σ_T / T)²

- Near the pedestal, the gradient is steep and both dT/dρ and its uncertainty are large; near the
  axis, the gradient is small and the relative gradient error diverges.

Always quote the gradient together with its error and the radial location where it is evaluated.
A gradient value without an error is the single most common reviewer objection in transport papers.

## 5. 台基参数误差 (Pedestal parameter errors)

For the tanh fit, report the pedestal top A (T_ped or n_ped), the width w (→ Δ_ped), and their
1σ uncertainties from the covariance. Because A and w are correlated, report both values with the
covariance-derived error, not independent guesses:

- σ_{T_ped} = √(C_AA)
- σ_{Δ_ped} from σ_w and the width convention.
- Note the A–w correlation when quoting p_ped = n_ped · T_ped, since p_ped uncertainty depends on
  the covariance of n_ped and T_ped fits.

## 6. 稳健性 (Robustness)

- Bootstrap: resample the measured points (or the shots) with replacement, refit, and report the
  spread of the fitted parameters. This is the recommended way to combine fit uncertainty with
  shot-to-shot scatter.
- Monte Carlo: perturb each measured point by its error σᵢ, refit many times, and take the
  distribution of parameters.
- Report which method produced the quoted confidence interval.

## 7. 报告清单 (Reporting checklist)

- Fit function, free parameters, and radial coordinate.
- Per-point error σᵢ used for weighting.
- χ²/ndf and a residual statement or plot.
- Parameter values with 1σ (or 95%) uncertainties from the covariance or bootstrap.
- Gradient R/L_T (or R/L_n) with its error and the radial location.
- Pedestal parameters (T_ped, n_ped, Δ_ped, p_ped) with covariance-derived errors.

## 8. 审稿风险提示 (Reviewer-risk notes)

- A gradient without an error is a Major concern in transport conclusions.
- Over-fitting with a high-order polynomial inflates gradient error; prefer a justified low-order
  form or a regularized fit.
- Reporting Δ_ped without stating the width convention (half-width vs full-width vs 4w) is
  ambiguous.
- A χ²/ndf far from 1 without discussion signals unstated systematic error.
