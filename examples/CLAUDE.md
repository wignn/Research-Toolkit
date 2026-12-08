# Thesis project instructions

Copy the sections that fit your project into its `CLAUDE.md`. Keep any existing project instructions that still apply.

## Source material

- Confirm which manuscript version to use before reviewing or editing. Leave the source manuscript and raw research data unchanged.
- Use the current official guidelines and template in `pedoman/`, feedback in `revisi/`, and sources in `referensi/`. Report missing or conflicting evidence. Do not infer campus rules, research results, citations, or approvals.
- Write in Indonesian unless asked otherwise. Keep technical definitions, numbers, and the scope of claims intact when editing prose.

## Choose the relevant skill

Use the namespaced commands below with the plugin. For a standalone installation, omit `skripsi:`.

- Campus rules: `/skripsi:unsika-thesis`. Detailed document formatting: `/skripsi:document-format-auditor`.
- Research logic: `/skripsi:thesis-consistency-auditor`. Experiment design and results: `/skripsi:performance-benchmarking`. Evidence audit: `/skripsi:research-integrity`.
- Language: `/skripsi:indonesian-academic-writing`. Word edits: `/skripsi:docx-precision-editor`. Live fields: `/skripsi:citation-field-preservation`.
- Revision tracking: `/skripsi:thesis-revision-manager`. Version comparison: `/skripsi:document-diff`. Rendered layout: `/skripsi:document-visual-qa`.
- Templates, tables, and slides: `/skripsi:document-template-engine`, `/skripsi:academic-table-designer`, and `/skripsi:academic-slide-designer`. Defense practice: `/skripsi:thesis-defense`.

Load only the skills and references needed for the request.

## Editing and handoff

- Keep audits read-only. Before an authorized edit, identify the source version, the sections to change, what to preserve, the output path, and how to check the result. Save the revision separately.
- Ask before accepting tracked changes, flattening or refreshing fields, resolving external links, installing packages, sending private files externally, deploying resources, or running billed workloads.
- Compare the intended edits with the result. Check protected Word objects and inspect rendered pages when a renderer is available. For a full release review, inspect all pages. Report structure, layout, and native add-in checks separately.
- For a major revision, record affected sections and evidence of completion in the revision log. Keep approval separate. Hand over the revised file, a summary of changes, and any open issues or checks that could not be run.
