# Contributing

This repository is primarily a personal toolkit. Bug reports, corrections, suggestions, and pull requests are welcome. I review contributions as time permits, but opening an issue or pull request does not guarantee a response, adoption, or merge.

## Open an issue

Use GitHub Issues to report a problem or propose an improvement. Useful topics include incorrect instructions, broken installation steps, unclear documentation, missing evaluation cases, and errors in research references.

Please include enough context to assess the issue:

- **Problem or proposal:** What should change, and why?
- **Location:** Which skill, file, or workflow is affected?
- **Evidence:** For a bug, give a reproducible example and the observed versus expected behavior. For a research correction, link to the relevant source.
- **Environment, if relevant:** Agent, model version, operating system, and tools involved.

For substantial changes to skill behavior or scope, consider opening an issue before working on a pull request. This helps avoid spending time on a change I may not plan to maintain.

## Submit a pull request

Pull requests are welcome, but proposing an idea through an issue is equally useful. When submitting a change:

1. Keep it focused and explain what problem it solves. Link an issue if there is one.
2. Distinguish research findings, provider guidance, and engineering judgment. Include sources for technical claims that need them.
3. Update the relevant skill instructions or references without duplicating rules across files.
4. Add or adjust activation and behavioral evaluation cases when changing skill behavior, including cases where the skill should **not** activate.
5. Run `python3 validate_bundle.py` and describe the checks performed. Report model comparisons only if they were actually run, with the model version, test inputs, scoring criteria, and relevant costs.

## Review and maintenance

I make final decisions about what to include, based on how well a change fits the repository's scope, my workflows, evidence quality, clarity, compatibility, and ongoing maintenance cost. I may request revisions, defer a proposal, or close an issue or pull request without merging it, even if the suggestion is reasonable. There is no guaranteed review or release schedule.

Do not include credentials, private records, unpublished course materials, generated caches, or third-party text without permission. For security-sensitive reports, follow [SECURITY.md](SECURITY.md) rather than posting sensitive details publicly.