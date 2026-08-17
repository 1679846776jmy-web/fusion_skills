# `fusion-data` Skill

[中文说明](README.md)

`fusion-data` prepares, audits, or revises Data Availability statements, repository plans, dataset citations, and FAIR metadata checklists, and manages fusion-domain experimental data (IMAS/IDS access, MDSplus trees, eqdsk metadata, and fusion FAIR principles).

## What To Use It For

- Draft a manuscript-ready Data Availability statement.
- Check whether statements such as "data are available from the corresponding author" or "raw data are in supplementary materials" are sufficient.
- Map every dataset supporting a conclusion to a repository, accession, DOI, license, or access condition.
- Distinguish public data, controlled-access data, third-party data, supplementary-data cases, and not-applicable cases.
- Turn Chinese author notes into submission-ready English and list facts that still need confirmation.
- Check flagship `Nature Article` statement placement, mandatory repositories, reviewer access, central code, materials, and structure-data files.
- Read `core_profiles` / `equilibrium` / `summary` via pyimas, organize time slices, and validate metadata.
- Navigate MDSplus shot/tree/node signal paths and read common diagnostic signals with their units.
- Manage eqdsk metadata: shot/time/equilibrium-version and coordinate declarations, bound to profiles.
- Organize data under fusion FAIR principles: findable/accessible/interoperable/reusable, with shot+time dual keys.

## Typical Requests

- "Write this manuscript's Data Availability statement in submission style."
- "Some data cannot be public; draft a controlled-access statement."
- "Check whether my data statement is missing accessions, repositories, or licenses."
- "Read core_profiles and summary for this shot with pyimas and validate time slices and units."
- "Where is the equilibrium profile in this MDSplus tree, and how do I read its units?"
- "Add shot/time/equilibrium-version metadata to this eqdsk and bind it to the profiles."

## What You Need To Provide

- The data source supporting each figure, table, or conclusion.
- Upload status, repository link, accession, DOI, embargo, or access restriction.
- Availability boundaries for code, materials, protocols, and third-party data.
- For fusion data tasks: shot number, time slice, machine name, equilibrium version, and diagnostic/code source.

## Outputs

- Ready-to-paste English Data Availability statement.
- Dataset-to-figure/conclusion mapping table.
- Missing-information checklist and FAIR / DataCite metadata check.
- Conservative wording for restricted, third-party, or supplementary-data cases.
- Fusion data access snippets, MDSplus signal-path notes, an eqdsk metadata checklist, or a FAIR audit table.

## Boundaries

- The skill does not invent accessions, DOIs, licenses, repository records, or access restrictions.
- Missing information is handled with a usable draft plus a short confirmation checklist.
- Data restricted by ethics, privacy, commercial terms, or third-party agreements need real restriction details from the author.
- Fusion field conventions follow `../fusion-shared/core/data-formats.md`; the skill does not invent field names or units.

## Related Skills

- `fusion-experiment-log`: organize discharge logs and raw attachments into traceable data sources.
- `fusion-statistics`: check statistical reporting and source-data wording.
- `fusion-response`: respond to reviewer concerns about data availability.
- `fusion-shared`: shared source of terminology, parameter definitions, data formats, and machine parameters.
