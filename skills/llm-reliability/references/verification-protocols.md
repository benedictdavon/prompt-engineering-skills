# Proportionate, evidence-based verification protocols

## Risk scale — engineering heuristic

| Risk | Example | Appropriate independent check |
|---|---|---|
| Low | Rewrite/format | Requirements and consistency |
| Moderate | Technical explanation/code | Source lookup, syntax/tests, edge case |
| High | Security code/deployment config | Independent tests + review + restricted tools |
| Critical | Irreversible production action/secrets | **External** authorization, dry-run/read-back, human approval, audit trail |

Assess actual consequence, reversibility, uncertainty, data sensitivity, agent autonomy and detectability. Labels do not replace domain policy.

## Factual claim protocol

For every **material** factual assertion:

```text
claim → original source ID → original passage → supported / partial /
contradicted / unknown → freshness + scope → report or abstain
```

For paper citations check existence, exact authors/title, venue/year, DOI and support of claimed result. Sources and citations are different objects. For current sources re-check dates and variants.

## Executable/code protocol

Confirm repository and environment identity; compile/type-check/lint/test as appropriate; inspect exceptions; verify actual changed files. Do not overstate test coverage. If test execution unavailable, report `not run` and reason. For package additions inspect registry/publisher/lockfile.

## Tool/action protocol

Check preconditions and authorization → validate arguments → execute permitted tool → inspect raw success/error → read back postcondition. A completed call does not guarantee effect. If irreversible or not idempotent, do not blindly retry.

## Evaluation protocol

Separate development, holdout and regression cases. Use objective metrics where available. For subjective quality calibrate any LLM judge on blinded real labels, include wrong-answer controls and order swaps. Report measured n and uncertainty, not manufactured scores.

## Verification claims in final answer

**Checked:** list actual sources/tests and their outcomes.

**Not checked:** name material limitations and why.

**Actions:** attempted, succeeded, and externally confirmed are different statuses.

**Residual:** state consequences, remaining uncertainty, next needed evidence or permission.

No skill instruction can enforce permissions or make a factual claim true. Good prompting is not a substitute for execution controls.
