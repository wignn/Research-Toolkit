---
name: claim-evidence-auditor
description: Use when tracing manuscript claims to citations, datasets, tables, figures, or analysis outputs and flagging unsupported or numerically inconsistent statements.
---

# Claim-Evidence Auditor

Input: manuscript and available sources/data/output artifacts. Output: claim-evidence register with status, exact location, and verification boundary.

1. Break prose into checkable factual, numerical, causal, comparative, and novelty claims.
2. For each, identify cited primary source or data artifact and inspect the relevant passage/value when accessible. Citation presence alone is not support.
3. Mark status: supported, partly supported, contradicted, unsupported, or not verifiable. Explain whether the check used full text, abstract, metadata, or supplied data.
4. For numeric manuscript claims, compare to source CSV with `python tools/research_toolkit.py verify-number results.csv --column score --expected 0.91`. This checks whether that number occurs in the column, not whether its interpretation is valid.
5. Return exact source/claim locations, mismatch, and safe next step. Keep citations and source content intact.

Never fabricate references, DOIs, authors, results, or evidence. Do not claim a database or source was checked when it was inaccessible.