# Context, memory, trajectory, instruction and completion failures

## Lost-in-the-middle and long context

**Symptom:** model ignores evidence present in a long source, particularly at some positions. **Test:** move the same answer-bearing sentence among beginning/middle/end positions while holding content and unrelated context constant. **Mitigation:** selective retrieval, source IDs, focused evidence; avoid cutting context where global relations are necessary. No universal finding that RAG always beats full context. [S057](https://aclanthology.org/2024.tacl-1.9/).

## Instruction conflicts and stale context

Potential sources: system/developer/user instructions, old summaries, retrieved docs, prior agent guesses, tool outputs. Distinguish authoritative instructions from source text; maintain provenance and explicit effective task constraints. **Test** by removing suspect context portions separately. **Mitigation:** resolve according to actual instruction hierarchy, summarize decisions with references to evidence, discard stale unverified assumptions.

## Multi-stage contamination

An early error can be repeatedly recirculated until it looks established. Use explicit state:

```text
Current authorized goal:
Verified completed steps:
Raw tool observations / IDs:
Assumptions still unverified:
Decisions depending on assumptions:
Next permitted step:
```

Checkpoint critical steps; rerun external observations before consequential actions. Failure recovery should invalidate **downstream dependents**, not just edit one sentence.

## Premature success / task drift

**Symptom:** agent says "done" after producing a plan or after tool error, or starts unrelated improvements. **Test:** compare requested postcondition against actual file state, deployment/read-back, test results; review side effects. **Mitigation:** define completion predicates and scope before acting; log tool outputs and verified postconditions; stop on failure or missing authorization. **Do not** claim success after a failed tool call.

## Observation vs interpretation

When reporting progress, separate direct observation, inference, proposed next action, and actual state change. `tool call submitted` ≠ `tool succeeded` ≠ `external state verified`.
