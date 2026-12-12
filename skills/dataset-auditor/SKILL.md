---
name: dataset-auditor
description: Use when profiling a research dataset for missingness, duplicates, schema errors, invalid values, provenance, or manuscript-data consistency.
---

# Dataset Auditor

Input: dataset, data dictionary, expected constraints, and privacy boundary. Output: non-destructive audit report with counts, examples, and unresolved checks.

1. Confirm format, encoding, row unit, identifier, and permitted handling of sensitive data. Do not upload private data to external services.
2. For CSV, run `python tools/research_toolkit.py dataset-audit data.csv --id record_id`. Review row count, missing values, and duplicate identifiers. The command does not infer validity rules or repair data.
3. Compare columns, types, ranges, units, category levels, timestamps, and inclusion rules with the supplied data dictionary. Validate without changing source data.
4. Check joins, exclusions, transformations, and manuscript tables for traceable denominators and consistent units.
5. Report file hash if provenance requires it; include tool/version, date, and checks not run. Provide a separate suggested-cleaning plan only when requested.

Never delete, impute, or recode silently. Distinguish detected anomalies from confirmed errors and protect research integrity.