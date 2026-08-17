# 系综平均方法 (Ensemble Averaging)

Use this file when the manuscript averages over "similar discharges" (an ensemble) to produce a mean
profile, a mean time trace, or a conditional-average around an event (ELM, sawtooth, L-H transition).
Load `../../fusion-shared/core/terminology-ledger.md` for canonical event names and
`../../fusion-shared/core/parameter-definitions.md` for the profile quantities (T_e, n_e, T_i, v_φ).

## 1. 为什么要系综平均 (Why ensemble-average)

A single shot is noisy and non-stationary. Averaging over an ensemble of matched shots suppresses
random (shot-to-shot and within-shot) fluctuations while preserving the reproducible component.
The cost is that the ensemble average is only meaningful if the shots are drawn from the same
scenario, so the matching criteria from `shot-to-shot-variability.md` apply first.

## 2. 时间对齐 (Time alignment)

Averaging time traces requires a common time axis. Choose and state the alignment:

- Discharge-time alignment: t = 0 at plasma breakdown (or at current flat-top start). Simple but
  sensitive to ramp jitter.
- Event alignment: t = 0 at the L-H transition time, the ELM onset, or the sawtooth crash, when the
  analysis targets that event.
- Normalized-time alignment: t/τ where τ is a characteristic duration (e.g., flat-top length), when
  comparing shots of different lengths.

Report the alignment reference; a reviewer cannot reproduce an event-aligned average without the
event-detection rule.

## 3. 平均与误差棒 (Averaging and error bars)

For a quantity x measured as a function of time t (or radius ρ) over N shots:

- Ensemble mean:

  ⟨x⟩(t) = (1/N) Σᵢ xᵢ(t)

- Ensemble standard deviation (discharge-to-discharge spread):

  σ(t) = √[ (1/(N−1)) Σᵢ (xᵢ(t) − ⟨x⟩(t))² ]

- Standard error of the mean at each point:

  SEM(t) = σ(t) / √N

Plot the mean with ±σ (to show shot-to-shot spread) or ±SEM (to show precision of the mean), and
state which is used. For profiles, quote both the radial value and the spread.

For an ensemble of fitted parameters (e.g., the tanh pedestal width Δ_ped fitted per shot), report
the mean and standard deviation of the fitted parameter across shots, not the fit error of a single
shot.

## 4. 加权平均 (Weighted averaging)

If shots have unequal measurement quality, use inverse-variance weighting:

- Weights: wᵢ = 1/σᵢ², where σᵢ is the per-shot measurement uncertainty.
- Weighted mean: ⟨x⟩_w = Σᵢ wᵢ xᵢ / Σᵢ wᵢ
- Weighted standard error: SEM_w = 1 / √(Σᵢ wᵢ)

Only weight when σᵢ is genuinely per-shot (e.g., per-shot SNR or fit uncertainty). Equal weighting
is the default and must be stated if weights are used.

## 5. 条件平均 (Conditional averaging)

For event-triggered averages (ELM cycle, sawtooth cycle):

- Define the trigger and the phase: e.g., ELM onset from the Dα signal, phase relative to the ELM
  period; or the sawtooth crash from SXR.
- Align each event to its trigger time before averaging (event alignment above).
- Report the number of events N_events and the number of shots they came from; averaging many ELMs
  from one shot is a different quantity from averaging across shots.
- Conditional averages of the pedestal (T_ped, n_ped just before and after an ELM) should state
  the ELM-phase window.

## 6. 报告清单 (Reporting checklist)

- Ensemble definition: how shots were matched (scenario criteria) and how many shots N.
- Time alignment method and reference time.
- Mean, spread (σ or SEM), and which is plotted.
- Weighting method (equal or inverse-variance) and the per-shot uncertainty source if weighted.
- For event averages: trigger definition, phase window, N_events, and N_shots.

## 7. 审稿风险提示 (Reviewer-risk notes)

- Averaging over non-matched shots (different I_p, B_t, density, or wall state) can hide real
  physics and is a common Major concern; state the matching criteria.
- An error bar whose meaning (σ vs SEM) is not stated is ambiguous.
- Conditional averaging without a stated trigger definition is not reproducible.
- Mixing intra-shot and inter-shot statistics (many events from one shot vs many shots) must be
  called out explicitly.
