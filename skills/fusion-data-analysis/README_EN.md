# `fusion-data-analysis` Skill

[中文说明](README.md)

`fusion-data-analysis` performs physics analysis on fusion plasma data: equilibrium reconstruction, profile fitting, transport analysis, MHD stability, and edge plasma, with an OMFIT integration layer. Terminology, parameters, constants, data formats, and machine parameters are always resolved against the shared `fusion-shared` knowledge base (loaded by relative path, never copied).

## What To Use It For

- Parse EFIT/LIUQE equilibrium output and G-EQDSK files; compute ψ_N, ρ_tor, q-profile, magnetic shear s, and flux coordinates.
- Fit Te/Ti/ne/rotation profiles (polynomial / tanh / Gaussian); compute gradients R/L_T; align and interpolate profiles.
- Perform power balance (P_loss = P_ohm + P_aux − dW/dt − P_rad) and particle balance; derive effective transport coefficients χ_eff / D_eff; compare with TGLF/NEO.
- Identify ideal/resistive MHD modes (m/n); analyze no-wall / with-wall β_N limits and RWM; classify ELMs.
- Identify H-mode/L-mode; compute ELM frequency/energy statistics; extract pedestal and SOL parameters.
- Use OMFIT workflow templates for module chaining and data hand-off.

## Typical Requests

- "Read this G-file and compute the q-profile and magnetic shear."
- "Fit the Te/ne profiles with a tanh and give the R/L_T gradient error."
- "Compute the power balance and check energy-conservation closure."
- "Identify the ELM type of this discharge and compute frequency/energy-loss statistics."

## What You Need To Provide

- An equilibrium file (G-EQDSK), profile data with uncertainties, shot/time, device, and configuration.
- The analysis target (equilibrium / profiles / transport / MHD / edge).
- Diagnostic and equilibrium versions, and the radial coordinate declaration (ρ_tor vs ρ_pol).

## Outputs

- Normalized flux coordinates, q-profile, magnetic shear, and geometry parameters.
- Fitted profiles + R/L_T gradients + error bars.
- A power-balance table, χ_eff / D_eff, and closure residual.
- m/n mode identification, β_N limits, and ELM/pedestal statistics.

## Boundaries

- Does not fabricate physical quantities, diagnostic data, or equilibrium results; units and uncertainties travel with the data.
- Analysis only — does not replace `fusion-diagnostics` (raw signal → physics) or `fusion-machine-ops` (discharge design).

## Runtime and Dependencies

- Python scripts are pure stdlib (no numpy/MDSplus/OMFIT required): `scripts/read_eqdsk.py` (G-EQDSK parser), `scripts/fit_profile.py` (fit + gradient), `scripts/power_balance.py` (power balance).

## Related Skills

- `fusion-diagnostics`: invert raw signals into physical quantities.
- `fusion-machine-ops`: machine parameters and discharge design.
- `fusion-figure`: turn analysis results into publication-grade figures.
- `fusion-writing`: turn analysis conclusions into manuscript sections.
