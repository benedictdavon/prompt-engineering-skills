# Repository instructions

These instructions apply when editing this repository; they are not user-level agent settings.

- Keep `SKILL.md` limited to activation conditions, the working procedure, and links to relevant references.
- Preserve the distinction between published research findings, provider documentation, hypotheses, and design decisions.
- Do not treat `docs/research/` as runtime instructions. Installed skills must work without repository-level files.
- Specify both activation and non-activation cases when changing a skill's scope.
- When adding evaluation fixtures, define observable behavior and failure conditions. Fixture presence is not evidence of effectiveness.
- Do not add dependency installation, credential access, global configuration changes, or remote execution without explicit approval and documentation.
- Run `python3 validate_bundle.py` and update `VALIDATION_REPORT.md` when preparing a release.
