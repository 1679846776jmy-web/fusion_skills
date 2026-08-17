# `fusion-writing` Skill

[中文说明](README.md)

`fusion-writing` drafts or rebuilds fusion-domain manuscript sections (magnetic/inertial confinement, tokamak/stellarator/spherical-tokamak physics, diagnostics, simulation, materials, and engineering) and prepares initial-submission packages from author-provided claims, figures, results, notes, or Chinese drafts.

## What To Use It For

- Build titles, abstracts, introductions, result narratives, discussions, conclusions, or significance paragraphs.
- Organize claim-evidence narrative from figures and data.
- Turn Chinese research notes (discharge logs, experiment records) into English manuscript paragraphs.
- Build the background, gap, question, and contribution chain for an Introduction.
- Reorder Results or Discussion at the section level rather than only polishing sentences.
- Inject fusion-specific paper-type rules: experimental (machine description, shot selection, reproducibility), simulation (model equations, grid convergence, benchmark/validation), diagnostic (system design, calibration, resolution), material (irradiation/dpa, tritium retention, characterization).
- Prepare an initial cover letter, title page, highlights, author contributions, availability statements, and other declarations.
- Organize reviewer suggestions, a deliverable matrix, and a pre-submission completeness audit.
- Align structure and length to fusion journals (Nuclear Fusion, PPCF, PoP, FED, PST, NME, FST).
- Run the stage-aware official checklist for a flagship `Nature Article`: initial files, title/text/display limits, Extended Data, SI, Reporting Summary, ethics, and specialist materials.

## Typical Requests

- "Write a fusion-paper-style abstract from these figures and results."
- "Rebuild the experimental method section as machine → diagnostics → shot selection → analysis."
- "Turn these Chinese discharge results into an English Results narrative."
- "Prepare an initial cover letter and complete submission package from this manuscript."

## What You Need To Provide

- Core claim, figures, key results, experimental facts, and target reader/journal.
- Target section, length, language, and terminology that must be preserved (machine parameters, shot numbers, diagnostics).
- Confirmed references, limitations, and conclusions that must not be added.

## Outputs

- Section outline, claim-evidence map, or ready-to-paste prose.
- Revision suggestions for novelty, significance, evidence chain, and reader path.
- Facts, references, or figure notes requiring author confirmation (machine parameters, discharge windows, diagnostic uncertainties).
- Initial-submission materials, editable LaTeX templates, a missing-input checklist, and a `ready / ready_with_author_checks / blocked` status.

## Boundaries

- The skill does not invent experimental results, discharge parameters, statistical significance, mechanism explanations, or references.
- If an English draft only needs sentence-level polishing, use `fusion-polishing`.
- If claim support requires literature search first, use `fusion-academic-search`.
- This skill handles first submission; use `fusion-response` for revision cover letters, rebuttals, and point-by-point responses.

## Related Skills

- `fusion-polishing`: English polishing, translation, and style tightening.
- `fusion-academic-search`: match and verify supporting references for claims.
- `fusion-figure`: align figure conclusions and panel design with manuscript narrative.
- `fusion-response`: revision cover letters, responses to reviewers, and revision correspondence.
- `fusion-reviewer`: simulated review before submission.
