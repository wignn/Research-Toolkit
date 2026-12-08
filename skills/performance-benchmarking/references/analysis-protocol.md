# Run-level analysis protocol and report

## Bundled summarizer
Use Python 3.9+ (standard library only). Input: CSV with header, a unique nonempty run ID within each group, grouping columns such as `scenario,mode`, and numeric run-level metric columns. Explicitly name groups and metrics. Empty metric cells are reported as missing; nonfinite or nonnumeric values and duplicate run IDs within a group are errors. Do not treat event rows as independent runs.

Example from the skill directory:

```sh
python scripts/summarize_runs.py results/run_metrics.csv --group scenario mode --metrics throughput_rps p95_ms peak_rss_mb --run-id run_id --output summaries.json
```

It returns n, missing count, min, max, mean, median, Q1, Q3, IQR using linear interpolation across sorted run values (position `(n-1)*q`, equivalent to the common inclusive/type-7 quantile). A single valid run produces identical quartiles, which does not establish low variability. All-missing fields have null summaries. The script does not calculate event-level latency, statistical significance, confidence intervals, paired effects or system capacity. It never modifies the CSV and refuses to overwrite an existing output file. Inspect JSON metadata before using results.

## Analysis choices
- Describe the distribution per independent run; graph individual run points and appropriate summaries. For valid paired design, calculate within-pair contrasts and uncertainty at pair level. For independent groups use group-level comparisons appropriate to assumptions and sample size. Report estimator, sample counts, effect size and CI/test choices; avoid significance fishing or interpreting p > 0.05 as equivalence. Correct or disclose multiple comparisons as needed.
- For long time series, plot time relative to scenario stages and note autocorrelation. Do not use millions of within-run events as independent treatment replicates. Pooled event percentiles answer a different question from typical run-level percentiles.
- Always keep failure rate with latency, throughput, achieved load and run exclusions. Record exact analysis commands and dependencies.

## Report outline
1. RQ, design, experimental unit, configuration and manifest.
2. Metric definitions, instrumentation and validity checks.
3. Run accounting: planned, attempted, valid, invalid (with reason), analysis n per metric/group.
4. Results table: scenario, n, achieved load, metric with units and estimator, variability/CI if supported, errors, contrast.
5. Figures: individual points, boxplots/time series as appropriate, honest axes and units.
6. Interpretation: effect in tested configuration, alternatives/confounders, threats to validity, limits and practical relevance.
7. Reproduction: data/config hashes, commit, scripts, command, output location, deviations.

Example wording: `Pada konfigurasi yang diuji, median p95 latensi per run pada A adalah ... dan B adalah ....` Use `p95 per run` rather than imply a pooled p95 when using this helper. Replace ellipses only with actual results.
