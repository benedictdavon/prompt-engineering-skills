# prompt-engineering — evaluation fixtures

These JSON files define **test cases, not executed evaluations**.

- `trigger-queries.json` contains positive, negative and overlapping activation cases.
- `evals.json` contains observable expected behavior and prohibited behavior, including no-activation cases.

To evaluate: run matched tasks on the same target agent **without** this skill and **with** the skill installed, hold tools/model/version fixed, collect raw outputs and invocation traces where observable, score results against an independent rubric, inspect severe failures, and report latency, token costs, and changes in pass rate.

If the runtime does not expose activation, mark activation status **unknown** instead of assuming invocation. No performance figures are claimed by this repository.
