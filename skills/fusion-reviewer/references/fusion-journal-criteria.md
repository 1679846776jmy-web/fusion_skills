# 聚变期刊审稿标准与偏好差异 (Fusion Journal Criteria & Preference Differences)

Use this file when the target journal is one of the fusion journals below, or when the user asks
for journal-specific review emphasis. It supplements the generic flagship-journal review criteria in
`editorial criteria and processes.md`; for fusion manuscripts this file takes precedence for
journal-specific weighting. The five source-grounded axes (originality, scientific importance,
interdisciplinary readership, technical soundness, readability) remain the shared skeleton; the
table below states how each journal weights them and what its reviewers typically probe.

Authoritative formatting facts (word limits, figure specs, reference style, mandatory statements)
live in `../../fusion-shared/journal-formats/<journal>.md`. This file is about review criteria and
preference differences, not formatting.

## Tier overview

| Tier | Journals | Character |
|---|---|---|
| Tier 1 (flagship physics) | Nuclear Fusion (NF), PPCF, PoP | Rigorous plasma-physics review; technical soundness is the gate |
| Tier 2 (applied / engineering / materials) | FED, PST, NME, FST | Domain-specific review; scope and engineering/materials rigor dominate |

## Nuclear Fusion (NF)

- Publisher: IAEA. Scope: integrated magnetic-confinement fusion physics and technology, with an
  emphasis on results of broad interest to the fusion community.
- Review emphasis: technical soundness and significance are weighted heavily. Reviewers probe
  energy/power-balance closure, equilibrium self-consistency, confinement scaling, and whether the
  result generalizes beyond one discharge or one machine.
- What reviewers typically probe: discharge selection logic, shot-to-shot reproducibility,
  diagnostic calibration and uncertainty, and whether a claim of "improved confinement" is backed
  by τ_E and H98(y,2) with a defined reference.
- Preference differences: NF favors integrated results with clear physics insight over narrow
  technique-only advances; a single-shot demonstration is usually asked to be placed in a broader
  parameter scan.
- Formatting: see `../../fusion-shared/journal-formats/nuclear-fusion.md`.

## Plasma Physics and Controlled Fusion (PPCF)

- Publisher: IOP Publishing. Scope: plasma physics oriented toward controlled fusion, spanning
  experiment, theory, and modelling.
- Review emphasis: strong on methodology and reproducibility. Reviewers expect the method section
  to be self-contained and the model assumptions to be explicit.
- What reviewers typically probe: model applicability, grid/convergence for simulations, benchmark
  validation, and experimental uncertainty propagation.
- Preference differences: PPCF is receptive to detailed single-topic studies that NF might find too
  narrow, provided the physics is rigorous and the method is fully documented.
- Formatting: see `../../fusion-shared/journal-formats/ppcf.md`.

## Physics of Plasmas (PoP)

- Publisher: AIP Publishing. Scope: plasma physics broadly, including but not limited to fusion;
  includes fundamental, basic, and applied plasma science.
- Review emphasis: fundamental physics rigor. Reviewers probe whether the physical mechanism is
  demonstrated rather than only observed, and whether the analysis closes a self-consistent picture.
- What reviewers typically probe: equilibrium/stability consistency, energy and particle balance,
  and the discriminating power of the evidence for the claimed mechanism.
- Preference differences: PoP accepts non-fusion plasma work, so a fusion paper submitted here
  should state why the physics is of broad plasma interest rather than only machine-specific.
- Formatting: see `../../fusion-shared/journal-formats/pop.md`.

## Fusion Engineering and Design (FED)

- Publisher: Elsevier. Scope: fusion engineering, technology, and design, including magnets,
  blanket, divertor, PFC, vacuum vessel, heating systems, and system integration.
- Review emphasis: engineering soundness. Reviewers apply the engineering gate family: design
  margin, safety margin, manufacturability, and material irradiation conditions.
- What reviewers typically probe: whether requirements are defined before performance is claimed,
  whether loads and allowable limits are quantified, and whether manufacturability is demonstrated
  at the claimed scale.
- Preference differences: FED favors system-level and design-integration papers with explicit
  margins over pure plasma-physics results.
- Formatting: see `../../fusion-shared/journal-formats/fed.md`.

## Plasma Science and Technology (PST)

- Publisher: IOP Publishing (co-published with the Chinese Academy of Sciences / Institute of
  Plasma Physics). Scope: plasma science and technology with strong applied orientation.
- Review emphasis: applied plasma physics and technology; technical soundness plus practical
  relevance.
- What reviewers typically probe: experimental repeatability, diagnostic calibration, and whether
  applied claims are supported at the relevant scale.
- Preference differences: PST is receptive to machine-specific and applied work, including Chinese
  tokamak (EAST) results, provided the reporting is rigorous.
- Formatting: see `../../fusion-shared/journal-formats/pst.md`.

## Nuclear Materials and Energy (NME)

- Publisher: Elsevier. Scope: materials and PFC science for fusion, including irradiation effects,
  tritium, and plasma-material interaction.
- Review emphasis: materials rigor. Reviewers apply the materials-irradiation gate: neutron fluence,
  dpa, temperature, He/dpa ratio, and post-irradiation characterization.
- What reviewers typically probe: whether irradiation conditions match the service environment,
  whether characterization is convergent, and whether durability claims are supported at the
  reported dose.
- Preference differences: NME favors materials characterization and PFC studies over
  pure-plasma-physics results.
- Formatting: see `../../fusion-shared/journal-formats/nme.md`.

## Fusion Science and Technology (FST)

- Publisher: American Nuclear Society (ANS). Scope: fusion technology and science, including
  blanket/tritium systems, safety, and experimental methods.
- Review emphasis: engineering and experimental detail; reviewers probe design basis, safety
  analysis, and whether experimental methods are reproducible.
- What reviewers typically probe: safety margin, design margin, tritium accounting, and whether
  reported results are tied to documented experimental conditions.
- Preference differences: FST favors technology and experimental-methods papers, often with a
  nuclear-engineering orientation.
- Formatting: see `../../fusion-shared/journal-formats/fst.md`.

## 综合建议 (How to use this in a review)

- State the target journal at the start of `Review setup` so each reviewer applies the correct
  weighting.
- Keep the same 3-reviewer mutually-blind structure; the journal weighting changes the emphasis
  briefs, not the isolation or freezing rules.
- When a manuscript is aimed at NF, foreground power-balance closure, equilibrium self-consistency,
  shot-to-shot reproducibility, and broad-community significance.
- When a manuscript is aimed at FED/NME/FST, foreground the engineering or materials gate family
  (design/safety margin, manufacturability, irradiation conditions).
- Do not state a final editorial decision; express journal fit cautiously as a reviewer would.
