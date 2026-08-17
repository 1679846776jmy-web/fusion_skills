# `fusion-statistics` Skill

[中文说明](README.md)

`fusion-statistics` audits, rewrites, or drafts statistical reporting for fusion / high-impact journal submissions, focusing on transparency, reproducibility, and alignment with study design rather than only whether p values are significant.

## What To Use It For

- Check whether the Statistical analysis / Methods section is complete.
- Rewrite statistical statements in Results, figure legends, and source-data notes.
- Distinguish biological replicates, technical replicates, repeated measures, fields/cells/subsamples, and independent experimental units.
- Identify pseudoreplication, nested data, multiple comparisons, interaction interpretation, overinterpreted correlations, and significance abuse.
- Cross-check numeric precision, units, and statistical terminology for the same statistic across the abstract, text, tables, and conclusion.
- Draft conservative responses or revision suggestions for reviewer statistics comments.
- Check the flagship `Nuclear Fusion Article` requirements for test tails, exact n, repeat counts, significant and non-significant P values, ANOVA F/df, and t-test t/df.
- Analyze shot-to-shot variability, outlier-shot rejection, and ensemble averaging (time alignment and error bars).
- Propagate diagnostic measurement uncertainty (calibration, Abel inversion, and fit error).
- Estimate profile-fit errors (polynomial/tanh/Gaussian, residuals, confidence intervals, and R/L_T gradient errors).

## Typical Requests

- "Check whether this Statistical analysis paragraph is fusion-journal-style."
- "How should I write the error bars, n, and p values in this figure legend?"
- "The reviewer says the statistics are insufficient; list revision options and draft a response."

## What You Need To Provide

- Sample size, replicate level, experimental unit, groups, statistical tests, and multiple-comparison method.
- Figures, legends, Results text, statistical output, or reviewer comments.
- Which facts are confirmed and which need conservative marking.

## Outputs

- Statistical reporting review with major issues, risk level, and facts needing author confirmation.
- Ready-to-paste Statistical analysis, Results, or figure-legend rewrite.
- A cross-section statistical consistency risk list.
- Point-by-point response draft for statistical reviewer comments.
- `AUTHOR_INPUT_NEEDED` checklist for missing sample size, test, or design facts.

## Boundaries

- The skill does not invent sample sizes, replicate counts, p values, effect sizes, model assumptions, or test names.
- It does not replace a statistician or a full reanalysis; raw-data modeling requires the original data and analysis code.
- Experimental units and independent replicates cannot be inferred from figures alone and need author confirmation.

## Related Skills

- `fusion-figure`: put statistical information into figures and source data.
- `fusion-response`: respond to statistical reviewer comments.
- `fusion-polishing`: polish the English wording of statistical descriptions.
