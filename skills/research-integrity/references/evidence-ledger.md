# Claim and reference verification ledger

## Claim status
SUPPORTED: inspected evidence directly supports the scoped claim. PARTIALLY SUPPORTED: only a subset/scope is supported or evidence is weaker than wording. CONTRADICTED: inspected evidence conflicts with claim. UNVERIFIED: source not accessible, not inspected or insufficient to decide. NOT APPLICABLE: claim needs no external verification in context (e.g. clearly marked own plan).

## Bibliographic status (independent)
MATCHED, MISMATCH, NOT FOUND IN SEARCHED SOURCES, UNVERIFIED. Lack of a DOI is not proof of fabrication; books, standards and some articles have other identifiers. Lack of search results is not proof of nonexistence. Record sources and searches actually used.

| Claim ID | Manuscript location | Exact claim | Citation / identity status | Evidence locator and access level | Claim status | Repair |
|---|---|---|---|---|---|---|

Access level: FULL TEXT, ABSTRACT ONLY, METADATA ONLY, UNAVAILABLE. Abstract-only evidence cannot normally verify a fine-grained methodological or numeric claim without explicit support.

| Ref ID | Bibliography entry | Verified metadata | Registry/publisher URL | Corrections/retraction checked? | Status / discrepancy |
|---|---|---|---|---|---|

## Verification workflow
1. Normalize identifiers for matching. Check publisher and DOI registry where relevant; record date checked. Distinguish preprint and published versions, online-first vs issue year, same-title papers and corrected versions.
2. Inspect source for scope and limitations; link actual page, section, figure or table. If using a secondary source, label it as such; do not imply the primary was read.
3. Check whether cited text supports the magnitude, direction, causality, population/configuration and generality in manuscript.
4. Fix overclaim by narrowing wording, finding better evidence, or marking gap; never invent a reference or silently substitute.

Possible starting points: https://www.crossref.org/ , https://doi.org/ , https://www.datacite.org/ , https://openalex.org/ , publisher sites and official repositories. Search results and metadata are discovery aids, not full-text proof.

## Example (fictional)
Claim: `Library X is faster on all workloads.` Source: experiment with one workload and one version, result lower median latency. Status PARTIALLY SUPPORTED if source is inspected. Repair: `Pada beban dan konfigurasi yang diuji, studi tersebut melaporkan median latensi yang lebih rendah.` Do not use this example as real evidence.
