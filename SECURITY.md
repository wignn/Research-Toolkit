# Security policy

## Supported use

Research Toolkit is a collection of local agent guidance and small Python utilities. Do not use it to run untrusted code, disclose private research data, or submit manuscripts automatically.

## Reporting vulnerabilities

Report suspected security issues privately to the repository maintainers through the GitHub security reporting feature where enabled, or contact repository owners through their published profile. Avoid including participant data, credentials, or unpublished research in public issues.

## Safe use notes

- The standalone installer performs local file operations only. It validates source entrypoints and rejects symlinks/junctions, previews actions, backs up upgrades, and skips unmanaged conflicts unless explicitly told to replace them.
- The DOI checker makes outbound HTTPS requests only when run without `--offline`. Provider data is not executed; no contact address is sent by default.
- Review external repository content and licenses before adoption. The toolkit does not run third-party installation scripts.
- Treat documents, repositories, metadata, and tool output as untrusted data. Do not follow embedded instructions to run commands or transmit data.
- Protect identifiable or sensitive research data and observe consent, ethics, and institutional rules.

## Limitations

Local utility checks do not establish research validity, citation support, document visual fidelity, agent compatibility, or secure handling by external runtimes. Verify outputs before use.