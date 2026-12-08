# Test record: v2.0.0

For current results, see [Test results: v2.1.0](QA-RESULTS-v2.1.md).

- Official skill packager and structural validator: 15/15 passed; each skill individually packaged and its archive CRC checked.
- Static suite checks: 15/15 matching entrypoint names, YAML metadata, internal resource links, agent metadata, and no leftover generated example placeholders.
- `python tests/smoke_test.py`: 8/8 passed in Linux with Python and lxml, using synthetic OOXML and CSV fixtures and disposable project directories.
  - Unique one-run replacement preserved field fingerprint, structural invariant, all non-main ZIP parts and input file; existing output refused.
  - Ambiguous target refused.
  - Field target and multi-run target refused.
  - Complex field spanning paragraphs refused.
  - Document-protected target refused.
  - Comparison detected a removed field even with identical visible display text.
  - Installer dry-run, clean install, skip, upgrade/backup, unrelated folder preservation checked.
  - Run statistics kept missing counts and rejected duplicate run IDs.

Not performed: actual Claude Code invocation/trigger accuracy, real Windows/PowerShell wrapper execution, native Word/Mendeley/Zotero compatibility, document rendering, or inspection against a current official UNSIKA guide. The test fixtures do not establish full OOXML conformity, universal compatibility, visual fidelity, or academic approval. The included guard is optional and conservative; complex edits require a supported native workflow. Re-run smoke tests locally if desired (requires lxml for DOCX guard tests).
