# Third-party notices

Research Toolkit v4.0.0 contains independently authored guidance informed by public documentation and workflows from the projects listed below. No external skill source files, third-party executable scripts, or corpus examples have been copied into the v4 skill packages. Their project names are retained for attribution and review traceability.

## K-Dense scientific-agent-skills

Repository: https://github.com/K-Dense-AI/scientific-agent-skills
License inspected: MIT, copyright K-Dense Inc. The license permits redistribution with notice inclusion. This toolkit did not redistribute its skill text or scripts; relevant topics were independently expressed in Research Toolkit's own process guidance. Original notices remain with the external repository.

## Academic-Paper-Skills

Repository: https://github.com/DELONG-L/Academic-Paper-Skills
License inspected: MIT, copyright DELONG-L. This toolkit did not copy skill text, scripts, or assets. Review and writing workflows were independently implemented.

## academic-writing-skill

Repository: https://github.com/felixschrimpff/academic-writing-skill
License inspected: MIT, copyright Felix Schrimpff. The repository includes reference materials and evaluation fixtures; none are redistributed here. General writing practices were independently implemented.

## naskah-id

Repository: https://github.com/nothinx/naskah-id
License inspected: MIT, copyright nothinx, with `contoh/korpus/` separately licensed CC BY-SA 4.0. Neither its text nor its corpus examples are redistributed in this toolkit. Indonesian academic writing guidance here was independently written and existing Toolkit content improved.

## Dependencies

The `tools/research_toolkit.py` and `skills/statistical-analysis/scripts/stats_core.py` utilities use Python standard library only. DOI metadata lookups call public Crossref/OpenAlex REST endpoints only on explicit online command invocation. No API key or user email is embedded. Network responses are treated as untrusted metadata, not executable instructions.
