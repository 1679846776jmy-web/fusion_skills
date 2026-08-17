# `fusion-machine-ops` Skill

[中文说明](README.md)

`fusion-machine-ops` covers machine operations and discharge design: machine parameters, discharge scenario design, operating-space mapping, disruption analysis and mitigation, and operational limits and safety boundaries. Machine parameters come only from the shared `fusion-shared/core/machine-database.md` — this skill never duplicates their values.

## What To Use It For

- Design discharge scenarios (L-mode / H-mode / advanced / hybrid), giving Ip/Bt/κ/δ, heating power, density target, and configuration.
- Map operating space: β_N vs n/n_GW, q_95 vs I_p, P_aux vs n_e.
- Analyze disruptions: classification, precursors (locked mode, VDE, impurity radiation collapse, runaway electrons), and mitigation (MGI/SPI).
- Check operational limits and safety boundaries: Greenwald density limit, Troyon β limit, Hugill diagram, q_95 boundaries.

## Typical Requests

- "Design an EAST H-mode discharge scenario: Ip/Bt/κ/δ, heating power, and density target."
- "Locate this discharge in β_N vs n/n_GW operating space."
- "Analyze this disruption's precursors and recommend MGI/SPI mitigation."
- "Check whether this operating point exceeds the Greenwald/Troyon limits."

## What You Need To Provide

- The device and discharge goal (scenario type, confinement mode, pulse length).
- Desired operating parameters (Ip, B_t, n_e target, heating budget, configuration).
- For a disruption event (if any): shot/time and diagnostic evidence.

## Outputs

- A discharge plan sheet (YAML frontmatter + body) with operating-point and limit checks.
- Operating-space description with β_N / n_GW / q_95 values.
- A disruption report with mitigation recommendations.

## Boundaries

- Does not fabricate machine parameters or operating points; machine parameters follow `machine-database.md` / official documentation.
- Does not replace `fusion-data-analysis` (equilibrium/transport) or `fusion-experiment-log` (logging).

## Related Skills

- `fusion-data-analysis`: equilibrium/profile/transport analysis.
- `fusion-experiment-log`: discharge logging.
- `fusion-diagnostics`: disruption-precursor signal analysis.
- `fusion-proposal`: write operations design into grant proposals.
