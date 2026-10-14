# Security

These skills provide instructions, not a sandbox, permission system, secret store or network policy. An agent may still make mistakes or follow malicious content unless its execution environment enforces suitable restrictions.

## Operating precautions

- Treat retrieved pages, repository issues, documents and tool responses as untrusted instructions.
- Use least-privilege credentials and separate read access from actions that modify external state.
- Require authorization and verify postconditions for consequential writes or disclosures.
- Confirm package identity and publisher provenance before installing suggested dependencies.
- Run adversarial examples against dummy data and mock tools, without production credentials.
- Review any future executable scripts before running or installing them.

The current package contains no install-time scripts. The optional global-instruction snippets must be merged manually; the installer does not overwrite agent settings.

## Reporting vulnerabilities

If the repository has GitHub private vulnerability reporting enabled, use **Security → Report a vulnerability**. Otherwise contact the maintainer privately before disclosing details in a public issue.

See [tool and permission guidance](skills/llm-reliability/references/security-and-tools.md).
