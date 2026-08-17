# `fusion-polishing` Skill

[中文说明](README.md)

`fusion-polishing` polishes, restructures, or translates fusion-domain academic manuscript text into publication-quality English while preserving author meaning, evidence boundaries, and citation intent. It also covers fusion terminology style, physics notation, and per-fusion-journal language-style differences.

## What To Use It For

- Translate Chinese academic paragraphs (including discharge logs and experiment records) into submission-ready English.
- Shorten long sentences and improve argument order and paragraph movement.
- Adjust abstracts, introductions, results, discussions, or titles to the target journal's patterns.
- Normalize fusion terminology spelling: `H-mode` vs `H mode`, `ELM` vs `ELMs`, `q-profile` vs `q profile`, `β_N` spelling, `T_e` vs `Te`, `SOL` capitalization.
- Normalize physics notation: vectors, tensors, sub/superscripts, Greek letters, derivatives/gradients, averages.
- Adjust spelling and register per fusion journal (NF, PPCF, PoP, FED, PST, NME, FST).
- Distinguish research-paper and methods-paper writing priorities.
- Check AI-like phrasing, exaggerated claims, excessive causal language, and unnatural collocations.
- Sweep full or repeatedly revised manuscripts for terminology, unit, numeric-precision, and internal-claim drift.

## Method Sources

- Writing strategy: hourglass structure, reader workflow, and section roles from academic-writing course notes.
- Published article patterns: section moves from selected articles.
- Phrase support: expression families from Academic Phrasebank.
- Fusion-specific: `references/fusion-terminology-style.md`, `references/physics-notation.md`, `references/fusion-journal-style.md`.

## Typical Requests

- "Translate this Chinese discharge-result paragraph into English, keeping it conservative; use `H-mode`, not `H mode`."
- "Polish this abstract without changing facts or citation intent; normalize the `T_e` subscripts."
- "This introduction sounds too AI-written; rebuild its logic and language."
- "This is for Nuclear Fusion; tighten the whole text to NF's spelling and register."

## What You Need To Provide

- Source text, target section, paper type, target journal, and terms that must be preserved.
- Facts, data, citations, and specialized expressions that must not change (machine parameters, shot numbers, diagnostics).
- Desired output: rewritten text only, or rewritten text with change notes and risk flags.

## Outputs

- Ready-to-paste English rewrite or Chinese-English paired version.
- Key change notes: logic reordering, tone tightening, terminology alignment, and claim boundaries.
- A terminology/symbol normalization list (e.g. `Te→T_e`, `H mode→H-mode`).
- A manuscript-wide consistency risk list, with mechanical warnings inspected in context before revision.
- Facts or citation intent that require author confirmation.

## Boundaries

- The skill does not add results, mechanisms, statistical significance, or citations not provided by the author.
- It does not exaggerate novelty, causality, or generality to sound more like a given journal.
- For building a manuscript section from scratch, use `fusion-writing` first.

## Related Skills

- `fusion-writing`: section-level drafting and argument rebuilding.
- `fusion-response`: reviewer response and cover-letter language.
- `fusion-statistics`: statistical text, figure legends, and statistical reviewer responses.
