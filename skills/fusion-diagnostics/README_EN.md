# `fusion-diagnostics` Skill

[中文说明](README.md)

`fusion-diagnostics` covers the full "calibration → inversion → uncertainty → analysis" chain for 8 major fusion-plasma diagnostics. It is responsible only for turning raw signals into physical quantities with uncertainties. Equilibrium/profile/transport/MHD analysis belongs to `fusion-data-analysis`; machine parameters and discharge design belong to `fusion-machine-ops`.

## What To Use It For

- Perform absolute/relative calibration, inversion, and uncertainty propagation on diagnostic signals.
- Extract physical quantities from raw signals: temperature, density, rotation velocity, radiated power, neutron yield, density profiles, etc.
- Determine measurement conditions (e.g. ECE optically-thick/thin), subtract passive/active components, and align spatially.

| Diagnostic | Fragment | Core analysis |
|------------|----------|---------------|
| Thomson scattering (TS) | `static/fragments/thomson-scattering.md` | Wavelength calibration, Te/ne inversion, error propagation, spatial alignment |
| ECE radiometry | `static/fragments/ece.md` | Radiated-temperature calibration, thick/thin judgment, Te profile, modes analysis |
| CXRS | `static/fragments/cxrs.md` | Charge-exchange spectrum fitting, Ti/rotation/impurity density, passive subtraction |
| Bolometry | `static/fragments/bolometry.md` | Radiated-power inversion (Abel), profile reconstruction, Z_eff estimate |
| Neutron diagnostics | `static/fragments/neutron.md` | Yield calibration, DD/DT discrimination, fast-ion loss analysis |
| MSE | `static/fragments/mse.md` | Motional Stark Effect polarimetry, E-field profile, corrections |
| Reflectometry | `static/fragments/reflectometry.md` | Density-profile inversion, position tracking, turbulence spectra |
| Langmuir probe | `static/fragments/langmuir-probe.md` | I-V fitting, Te/ne extraction, SOL/divertor parameters |

## Typical Requests

- "Invert this Thomson-scattering signal for Te/ne and propagate the uncertainties."
- "Extract the Te profile from ECE and judge thick vs thin."
- "Abel-invert the bolometry signal, reconstruct the radiated profile, and estimate Z_eff."
- "Extract Te/ne and SOL parameters from a Langmuir-probe I-V curve."

## What You Need To Provide

- Raw signals + time base + shot/time, diagnostic geometry, and lines of sight (LOS).
- Calibration information (absolute/relative calibration, calibration version).
- Measurement conditions (density range, magnetic field, passive/active components).

## Outputs

- Physical quantities with uncertainties (T_e, n_e, T_i, v_φ, P_rad, Y_n, …).
- The inversion/fitting method, an uncertainty budget, and provenance (shot/time/calibration version).

## Boundaries

- Does not fabricate calibration coefficients, signals, or inversion results; uncertainties are mandatory.
- "Signal → physics" only — does not replace `fusion-data-analysis` for downstream physics.

## Related Skills

- `fusion-data-analysis`: use diagnostic outputs for equilibrium/profile/transport/MHD analysis.
- `fusion-machine-ops`: machine parameters and discharge design.
- `fusion-figure`: plot diagnostic profiles.
