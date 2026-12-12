---
name: reproducibility-auditor
description: Use when auditing whether a manuscript's data, code, environment, methods, and reported results can be independently rerun or reproduced.
---

# Reproducibility Auditor

Input: manuscript, available data/code, environment details, and any repository links. Output: reproducibility checklist with verified evidence, blockers, and scoped rerun status.

1. Inventory supplied artifacts and access permissions. Do not download, execute, or expose private data without authorization.
2. Check provenance, data dictionary, exclusions, preprocessing, analysis scripts, dependencies/versions, seeds, hardware/environment, and execution instructions.
3. Trace every reported result to an artifact or documented calculation. Recompute only when inputs and procedure are available; report exact command and environment.
4. Classify each item as present and inspected, present but not validated, absent, inaccessible, or not applicable.
5. Report what was actually rerun and what could not be assessed. Reproducibility is not a guarantee of truth or correctness.

Never claim a rerun without execution evidence. Do not modify source artifacts during an audit.