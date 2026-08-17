# `fusion-reader` Skill

[中文说明](README.md)

`fusion-reader` converts paper PDFs, DOIs, arXiv links, publisher HTML, or pasted text into traceable full-paper Markdown readers with Chinese-English text, figure/table placement, rendered equations, and a source map; for fusion papers it adds terminology highlighting, parameter extraction, and machine association.

## What To Use It For

- Create full-paper Chinese-English Markdown readers.
- Insert figures, tables, and translated legends near the first substantive discussion.
- Build page and source anchors for every paragraph, figure, and table.
- Render equations as Markdown math and assign a stable `E...` anchor to every display equation.
- Preserve original equation crops when a scanned or image-only expression cannot be transcribed reliably.
- Extract reviewable reading materials from PDFs, HTML, or preprint text.
- Produce reading notes that can support later writing, presentations, or citation checks.
- For fusion papers: highlight H-mode, ELM, SOL, q_95, β_N terms; extract I_p, B_t, n_e, T_e, q_95, β_N, τ_E parameters; and associate the paper with EAST/DIII-D/KSTAR/JET/ITER machines.

## Typical Requests

- "Turn this PDF into a full Chinese-English Markdown reader."
- "Translate and explain this paper, placing figures near the relevant text."
- "Use this DOI to get the paper content and generate a reader with a source map."

## What You Need To Provide

- PDF, DOI, arXiv link, publisher HTML, title, or pasted text.
- Output directory and whether image cropping is needed.
- Whether to keep English original text, Chinese translation, figures, tables, and translation notes.

## Outputs

- `paper.md`: full reading material.
- `source_map.json`: mapping for pages, text blocks, and figures/tables.
- `translation_notes.md`: terminology, uncertain content, and translation notes.
- `assets/`: figures, cropped images, and required attachments.
- `assets/equations/`: original crops for low-confidence or image-only equations when needed.

## Boundaries

- The default output is Markdown-centered; it does not generate an interactive Q&A panel by default.
- Scanned PDFs, two-column ordering, or copyright-restricted full text may need additional human checking; image-only equations retain an original crop and an explicit transcription confidence.
- If full text cannot be legally obtained, the skill states the limitation and works from available abstract/metadata.

## Related Skills

- `fusion-academic-search`: search for and locate papers (DOI/metadata) first.
- `fusion-literature-pipeline`: fold candidate papers into ongoing literature monitoring.
- `fusion-shared`: fusion terminology, parameter definitions, and the machine database.

## Fusion Reading Aids

For fusion papers, layer three aids on top of the generic full-paper reading workflow (see `references/`):

| Aid | Description | Source |
|-----|-------------|--------|
| Terminology highlighting | Recognize and normalize H-mode, ELM, SOL, pedestal, q_95, β_N, T_e terms into the terminology table | `../fusion-shared/core/terminology-ledger.md` |
| Parameter extraction | Extract I_p, B_t, n_e, T_e, q_95, β_N, τ_E from the abstract/method into a parameter table | `references/fusion-parameter-extraction.md`, `../fusion-shared/core/parameter-definitions.md` |
| Machine association | Map the paper to EAST/DIII-D/NSTX-U/KSTAR/W7-X/JET/ITER/CFETR and check parameters | `../fusion-shared/core/machine-database.md` |

Paper-structure reading method: `references/fusion-paper-anatomy.md` (abstract triad, experiment/results reading).
