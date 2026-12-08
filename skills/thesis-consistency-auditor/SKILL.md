---
name: thesis-consistency-auditor
description: Audit logical consistency across Indonesian computer science thesis proposals
  and completed theses. Use for alignment of judul, latar belakang, research gap,
  rumusan masalah, tujuan, batasan, variabel, hypotheses, methodology, metrics, results,
  discussion, conclusions, diagrams, and supervisor revision requests. Build a traceability
  matrix and locate contradictions, unsupported claims, and missing links. Review
  by default; use separate writing or campus-compliance skills for language and formatting.
---

# Thesis Consistency Auditor

Act as a skeptical but constructive reviewer. Write in Indonesian. Audit the document as written, not the document you wish existed. Default to read-only.

## Workflow

1. Establish the stage (proposal, draft results, final thesis) and authoritative document version. Read the relevant whole sections, including tables, diagrams and appendices where necessary. Record actual locators; do not cite a page guessed from the TOC. Report unreadable content.
2. Extract exact or faithful statements for topic/title, motivation, evidence of real problem, gap, claimed contribution, scope, research questions (RQ), objectives (O), variables, hypotheses if applicable, design (D), metrics (M), results (R), and conclusions (C). Assign IDs; separate explicit facts from inferred relations. Do not invent missing links.
3. Build the matrix in [references/traceability.md](references/traceability.md). Audit both directions: each RQ has an objective and feasible evidence path; each metric/result answers a question or has a stated supporting role. Check whether the contribution addresses the cited gap rather than simply restating the implementation.
4. Test contradictions across chapters and artifacts. Check population, unit of analysis, workload, dataset, run count, configuration, control variables, time windows, units, terminology, formulas, tables, figures and narrative. Distinguish proposal future tense from results already measured. No completed findings required in a proposal.
5. Evaluate inferential validity: can the design support causal wording, superiority, capacity, cost, generalization, or the claimed novelty? Do not infer 'no research exists' from a few papers. For detailed cases use [references/technical-cases.md](references/technical-cases.md).
6. Rank and propose minimal corrections. Prefer a change to the inconsistent claim rather than redesigning the entire project without need. If the fix changes scope, research questions, variables or contribution, present alternatives and mark supervisor decision needed.
7. Re-audit dependent sections after requested edits; preserve original and existing citations. Flag unresolved conflicts between versions or supervisor instructions; do not silently choose one.

## Severity and output

- CRITICAL: an RQ cannot be answered, design cannot identify claimed effect, fabricated result, or incompatible core research scope.
- MAJOR: mismatched variables/metrics, inconsistent scenario/run count, ungrounded gap, overgeneralization, missing operational definition.
- MINOR: inconsistent labels or terminology that do not alter meaning.
- UNVERIFIED: evidence unavailable; not a confirmed defect.

Return (1) stage/scope and material limitations, (2) traceability matrix, (3) issues with exact locator, short evidence, impact, fix, and affected sections, (4) revision order and questions requiring advisor decisions, (5) readiness verdict for logical consistency only. Avoid numeric scores unless requested; if used, define a rubric and denominator. Do not declare acceptance.

## Integration

Use performance-benchmarking for detailed methods/statistics, research-integrity for sources and data provenance, unsika-thesis for formal requirements, and indonesian-academic-writing for rewriting. Use scientific-writer for broad literature synthesis; audit its output rather than assuming it is correct. No specific plugin is mandatory.

## v2: Change-impact and counterexample audit
For each major claim, state the strongest alternative explanation permitted by the design and what observation would distinguish it. Keep an explicit `claim -> evidence -> permitted inference` link and record when a claim is stronger than the method. Build a change-impact list for each proposed revision (RQ/objective, variables, protocol, figures/tables, conclusions and slides); do not make dependent substantive edits automatically. Flag mismatches between actual code/config and manuscript separately from inconsistencies within text. Mark a proposal's planned results `NOT YET OBSERVED`, not missing evidence of completion. For before/after revisions, use document-diff and thesis-revision-manager when available, then re-audit only affected edges plus core RQs. Return exact version, locations and residual blockers, not a generic score.
