# Contributing

Contributions should preserve research integrity, cross-agent discoverability, and backward compatibility.

## Skills

- Put each skill in `skills/<lowercase-name>/SKILL.md` with valid YAML frontmatter (`name`, `description`). The description starts with `Use when...` and names observable triggers.
- Keep the main skill concise. Move substantial procedures to linked `references/` files. Add only scripts with deterministic, testable value.
- State input/output contracts, fallback behavior, and limitations. Never imply that a search, check, render, or statistical procedure ran when it did not.
- Preserve the academic integrity rules: no fabricated references or results, keep values and limitations, flag unsupported claims, distinguish facts from interpretation and assumptions.

## Code and tests

- Use Python standard library unless a new dependency is necessary and documented.
- Add a test before behavior changes and demonstrate the failing test before implementation.
- Test offline paths by default. Network tests must be opt-in and must not contain user contact details.
- Run `python -m unittest discover -s tests -v` and `python install.py --scope project --project-path <temporary-dir> --dry-run` before submitting.

## Documentation and licensing

- Update README capability limits and `SKILLS.md` when adding/removing a skill.
- Keep current canonical repo references as `wignn/Research-Toolkit`; preserve legacy names only in migration history.
- Inspect license and dependencies before integrating external material. Record notices in `THIRD_PARTY_NOTICES.md`.
- Do not add corpus data, private user content, generated credentials, or unreviewed downloaded code.
