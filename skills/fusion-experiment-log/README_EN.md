# `fusion-experiment-log` Skill

[中文说明](README.md)

`fusion-experiment-log` turns discharge images, voice notes, text, and scattered observations into traceable structured discharge logs for Obsidian or plain Markdown workflows. It keys records by the shot number system, stores machine parameters in YAML frontmatter, and tracks diagnostics configuration separately.

## Ways To Use It

- Upload images, audio, voice transcripts, or text directly in the current session (waveform screenshots, console screenshots, shift notes).
- Provide a local file or folder path for the agent to read and organize.
- Optionally use `feishu-cli-integration` to retrieve messages and attachments from a Feishu group.
- Save the output to a normal local folder or an Obsidian vault; when no target directory is provided, return save-ready Markdown first.

## What To Use It For

- Turn a discharge into a standard log with YAML frontmatter.
- Record the shot number system (shot, date, machine, purpose).
- Store machine parameters in frontmatter: I_p, B_t, shaping (κ, δ), heating power, density target, edge configuration (LSN/USN/DN).
- Record enabled diagnostics with their calibration status and sampling rate.
- Maintain a shot index and a disruption/anomaly log (VDE / runaway / MGI / impurity events).

## Typical Requests

- "Record a discharge: EAST 60001, Ip 0.8 MA, Bt 2.5 T, LSN, NBI 2 MW, density 4×10^19."
- "Turn these waveform screenshots into today's discharge log."
- "Use this voice transcript to create a standard discharge record and list missing information."
- "Build a shot index for this experiment day's shot list."

## What You Need To Provide

- Shot number, discharge date, machine, purpose, machine parameters, diagnostics status, observations, or raw attachments.
- Target vault / output directory; if not specified, the skill generates Markdown that can be saved.
- Required naming rules, machine, or purpose identifiers.

## Outputs

- A discharge log with YAML frontmatter.
- An attachment index for source images, audio, tables, or chat records.
- A missing-field checklist and suggested next-discharge actions.
- Templates for discharge logs, shot index, anomaly records, and diagnostics configuration tracking.

## Boundaries

- The skill does not invent shot numbers, Ip, Bt, density, heating power, configuration, or results.
- Unconfirmed information is preserved as `AUTHOR_INPUT_NEEDED` or Chinese confirmation items.
- Machine parameters and symbols follow `../fusion-shared/core/parameter-definitions.md` and `../fusion-shared/core/terminology-ledger.md`; the skill does not invent physical quantities.
- The core workflow does not require Feishu or Obsidian. Their CLI, bot permissions, or vault access are needed only when those optional integrations are used.

## Related Skills

- `fusion-data`: turn discharge data into Data Availability / FAIR checklists and IMAS/MDSplus/eqdsk access.
- `fusion-data-analysis`: run equilibrium/profile/transport/MHD analysis on logged shots.
- `fusion-machine-ops`: discharge scenario design and disruption analysis.
