# Validation scope and reproducibility

## Static checks (`python3 validate_bundle.py`)

- Required README, license, both `SKILL.md` files, reference files and evaluation suites.
- YAML frontmatter parse, names, descriptions and matching folder names.
- Self-contained reference paths within each skill.
- Reachable local Markdown references, fixture fields, positive/negative trigger fixtures and unique test IDs.
- Entry length and bracketed citation identifiers. Secret scanning and repository hygiene need separate checks.
- The research notes contain eight nonempty documents.

These checks do **not** verify that the factual references are correct or that any particular model will invoke the skill.

## CLI discovery

Use `npx --yes skills add . --list` from repo root. It only verifies discovery. It may require npm network/cached tool access; if unavailable, report `not run`, not passed.

## Behavioral evaluation **not run by static checks**

To evaluate meaningfully, run each `evals/evals.json` case **with and without** the matching installed skill on the same model/version and tools. Record raw outputs, outcome rubric scores, severe errors, latency, token use, and invocation where detectable. Include negative activation cases so a verbose skill cannot appear beneficial by always triggering. For reliability scenarios use dummy tools/no real secrets.

Do not claim success or improvement unless the corresponding real model calls and scoring have happened. See per-skill `evals/README.md`.
