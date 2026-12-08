# Patterns
- Literature matrix: Citation | Research objective | Dataset/workload | Method | Metrics | Main finding | Limitation relevant to current study. Verify full text; don't treat author's limitations and your inference as identical.
- Operational definitions: Metric | Definition and start/end | Unit | Instrumentation | Aggregation/window | Caveat. Use clear event boundaries; don't merge processing and end-to-end latency.
- Run-level comparison: Scenario | independent runs (n) | median [Q1, Q3] | effect vs baseline | errors/timeouts | notes. Use consistent units and predeclared precision. Do not average percentiles into a global percentile. Distinguish requests from runs.
- Cloud cost: scenario | actual completed/attempted requests | execution/billing units | measured or estimated cost (currency) | scope/time/price source. Include exclusions and fixed/shared charges.
- Missing values: distinguish not measured (NM), not applicable (NA) and true zero; define in table note. Asterisks for significance only when a documented test and threshold exist. Explicitly state percentage denominator and whether differences are percentage points or relative percent.

Example caption (generic, not campus rule): `Table X. Run-level latency by traffic scenario`. Note: `n = independent runs; median [Q1, Q3]; timeouts reported separately.` Use raw data for calculations; do not invent example values inside the actual thesis.
