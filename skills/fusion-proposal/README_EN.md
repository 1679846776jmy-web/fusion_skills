# `fusion-proposal` Skill

[中文说明](README.md)

`fusion-proposal` is a proposal-first research-writing workflow for turning topics, ideas, drafts, or sections into academic text with argument structure, evidence boundaries, and quality gates, with built-in fusion funding-structure guidance (DOE OFES / EUROfusion / Chinese MOST fusion program).

## What To Use It For

- Build a research canon, problem chain, and section contracts from a rough research direction.
- Revise existing paragraphs so argument order, contribution boundaries, and evidence support are clearer.
- Expand existing drafts into proposals, manuscript sections, review frameworks, or project narratives.
- Run content, language, citation, and formatting QA after drafting.
- Organize content around the proposal structure and review criteria of DOE OFES, EUROfusion, or the Chinese MOST fusion program.

## Three Modes

| Mode | Input | Best For |
|------|-------|----------|
| `compose` | Topic, direction, rough idea | Build argument and sections from scratch |
| `revise` | Existing paragraph or section | Gap analysis, reordering, and polishing |
| `hybrid` | Draft plus expansion target | Preserve existing text while filling structure |

## Typical Requests

- "I have a grant title; first break down the scientific questions and research content, do not write prose yet."
- "This introduction is scattered; rebuild it with the proposal-first workflow."
- "Expand this draft into a proposal framework and mark evidence gaps."
- "Check the scientific merit and approach of this fusion proposal against DOE OFES review criteria."
- "The innovation points in this 重点研发计划 proposal are vague; rewrite them aligned with the call."

## What You Need To Provide

- Research topic, target reader, application type (DOE OFES / EUROfusion / MOST fusion program / other), and available materials.
- Confirmed facts, data, figures, references, or wording that must not change.
- Desired length, language, and file format.

## Outputs

- Argument architecture, section contracts, and writing order.
- Ready-to-paste draft text or revised text.
- QA results: content gaps, language risks, citation/numbering issues, and facts that need author confirmation.
- A structure-and-review-criteria check for the target funder (scientific merit/team/approach/budget/milestones; WPs/roadmap alignment; or guide alignment/innovation points).

## Boundaries

- The skill does not invent experimental results, references, collaboration basis, or feasibility evidence.
- Missing facts are marked as `AUTHOR_INPUT_NEEDED` rather than hidden under fluent prose.
- For sentence-level English polishing only, use `fusion-polishing`.
- Funding-structure knowledge is a skeleton and review-criteria reference; evidence and argument remain governed by the foundation files and the QA pipeline.

## Complete Reference Set

The skill includes on-demand references covering:

- the complete `compose`, `revise`, and `hybrid` workflows;
- foundation files, project state, scope control, and writing within an approved proposal;
- dynamic expert dispatch, scoring, stopping rules, and automated validation;
- Chinese research-writing cleanup, review architecture, and critical synthesis;
- citation renumbering, revision handoffs, export and archival workflows, and a completed example;
- fusion proposal structures: `doe-ofes-proposal.md`, `eurofusion-proposal.md`, `most-fusion-proposal.md`.

See the [reference index and loading conditions](SKILL.md#reference-文件索引) in `SKILL.md`. Load only the references required by the current task rather than injecting the entire set into context.

## Related Skills

- `fusion-writing`: manuscript-section drafting.
- `fusion-polishing`: English manuscript polishing, restructuring, and translation.
- `fusion-data`: data availability and FAIR checklists for the data referenced in a proposal.
