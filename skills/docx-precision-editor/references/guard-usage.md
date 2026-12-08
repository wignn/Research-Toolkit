# Optional local DOCX guard
Requires Python 3.9+ and lxml for this helper (install in a project environment only with permission). It never accesses the network. All input is treated as untrusted and the archive is inspected without extracting files.

```powershell
python path/to/scripts/docx_guard.py snapshot original.docx
python path/to/scripts/docx_guard.py compare original.docx revised.docx
python path/to/scripts/docx_guard.py replace original.docx revised.docx --old 'old exact words' --new 'new exact words'
```

`replace` requires a unique literal match in a direct body paragraph and a single ordinary text run, refuses protected or signed/macro packages, ambiguous matches, fields, tracked changes, bookmarks, comments, content controls, hyperlinks and other nontrivial target paragraphs. It writes only a new file, copies all other ZIP parts unchanged, and verifies the text-only structural invariant. It is deliberately narrow; use native Word for cross-run or complex changes. Do not pass secrets via CLI arguments. Empty replacement is not supported; no newlines/tabs.

`snapshot` inventories part hashes and XML markers for fields, structural properties, and tracked objects. `compare` reports added/removed/changed parts and structural/protected fingerprints; exit code 0 means report generated, not approval, except that `replace` enforces its own limited invariant. Fingerprints may change after Word normalization or authorized field updates. Counts and hashes cannot establish all semantic equivalence or render fidelity. Cached field results are not necessarily current. Inspect actual fields and native behavior where needed. For very large packages the helper may refuse its resource limits. Never interpret an inventory as a plagiarism, security or malware scan.
