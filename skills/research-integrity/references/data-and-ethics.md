# Data provenance, reporting and ethics

## Evidence chain
Raw input → preprocessing/audit → versioned derived dataset → experimental configuration → logs → analysis script → table/figure → manuscript claim. Record identifiers, paths, SHA-256 where practical, schema, timestamps/timezone, tool versions, transformations and exclusions. A checksum establishes file identity, not authenticity or correctness.

- Preserve raw data read-only where feasible; log changes in derived files. Reconcile row/run counts, duplicates, missing and failed observations. Do not silently repair corrupted data or backfill from different accounts/sources. Report reasons for invalid runs and keep exclusion records.
- Compare actual scripts/configs against stated design. Record deviations after the fact and distinguish confirmatory from exploratory analysis. Do not remove outliers solely because they weaken an expected effect. Do not report pilot results as main data without a documented design rationale.
- Verify computations, units, rounding, denominators, error rates, and consistency of figures/table values. Reproduce from available data when possible; state if not executed. Keep synthetic examples separately labelled and never mix with observed data in reported findings.
- Record author contribution and use of AI/tools according to applicable institutional requirements; verify the current policy rather than inventing disclosure text or author identities. Protect credentials, participant data and proprietary files. Minimize external sharing; obtain required permission/consent/ethics review where applicable. Do not claim approval without evidence.

## Finding levels
BLOCKER: fabricated/untraceable central evidence or verified essential compliance concern prevents relying on a conclusion. MAJOR: significant unsupported claim or reproducibility gap. MINOR: localized metadata/formatting mismatch. UNVERIFIED: insufficient access, not established misconduct. Describe concrete evidence and remedies; avoid imputing intent.

## Remediation
Preserve an audit trail, locate actual evidence, narrow or remove unsupported claims, correct references transparently, rerun analysis under documented rules if possible, and identify which questions require supervisor or ethics authority decisions. Do not guarantee a similarity score or fabricate a scan report.
