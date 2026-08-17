# `fusion-literature-pipeline` Skill

[中文说明](README.md)

`fusion-literature-pipeline` builds a recurring literature-discovery pipeline: multi-source retrieval, six-dimension scoring, deep-reading summaries, delivery, and archiving; for fusion/plasma-physics topics it adds keyword sets, journal weights, and subfield classification rules.

## What To Use It For

- Set up automated literature monitoring for a fixed research topic.
- Collect candidate papers from arXiv, OpenAlex, Crossref, Semantic Scholar, and related sources.
- Score candidates by topic match, methodological value, journal quality, network relation, engineering value, and archive value.
- Turn top papers into Chinese or English deep-reading digests for delivery.
- Maintain DOI, arXiv ID, topic tags, and read status to reduce duplicate reading.

## Relationship With `fusion-academic-search`

`fusion-academic-search` is for one-off search and citation checks; `fusion-literature-pipeline` is for continuous subscription and periodic delivery. The former answers "find papers now"; the latter answers "keep watching this area."

## Typical Requests

- "Track new papers on marine concrete chloride diffusion and machine learning every morning."
- "Create a weekly literature pipeline for this keyword set."
- "Score papers from the last seven days, keep the Top 5, and archive them."

## What You Need To Provide

- Research topic, keywords, exclusion terms, priority journals, or priority authors.
- Delivery frequency, number of candidates per run, and number of deep-read papers.
- Output target, such as Markdown directory, Feishu/Telegram interface, or local archive folder.

## Outputs

- Candidate-paper table and deduplicated Top list.
- Deep-reading card for each key paper: problem, method, key data, limitations, and relation to your project.
- Reusable pipeline configuration, archive index, and failure/degradation notes.

## Boundaries

- Automatic delivery depends on local cron, messaging interfaces, or the user's configured scheduler.
- When full text is unavailable, the output is marked as `Abstract only` or `Metadata only`.
- Scores are not final judgments of paper quality; high-scoring candidates still need human reading.

## Related Skills

- `fusion-academic-search`: one-off multi-source search, citation metrics, and strict external-citation audit.
- `fusion-reader`: turn candidate papers into full Chinese-English reading materials.
- `fusion-shared`: fusion terminology, parameter definitions, and the machine database.

## Fusion-Domain Configuration

For fusion pipelines, seed configuration from the fusion references instead of hand-writing keywords and weights:

| File | Content |
|------|---------|
| `references/fusion-keyword-set.md` | Fusion keyword sets (subfield → keywords, reusing `fusion-academic-search` routing) |
| `references/fusion-journal-weights.md` | Fusion journal weighting by Tier 1/2/3 |
| `references/fusion-subfield-rules.md` | Fusion subfield classification rules for tagging, filtering, and archiving |

Terminology and machine names come from `../fusion-shared/core/terminology-ledger.md` and `../fusion-shared/core/machine-database.md`.
