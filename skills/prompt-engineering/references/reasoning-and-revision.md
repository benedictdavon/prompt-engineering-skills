# Reasoning, search, sampling, and revision

The following are **candidate methods**. Only add them after a baseline reveals the corresponding problem. Token and call costs vary with models, caching, and reasoning budgets.

| Method | Mechanism | Suitable signal | Avoid / limitation | Verify |
|---|---|---|---|---|
| Chain-of-thought | Elicit intermediate reasoning text | Older/non-reasoning model fails compositional tasks | Often redundant or harmful for native reasoning models; visible rationale not proof | Baseline vs scaffold on unseen tasks |
| Step-back | Identify general principle before concrete solution | Recurring wrong abstraction | Abstract principle can be wrong | Principle correctness + final task accuracy |
| Least-to-most | Solve simpler subparts sequentially | Compositional dependencies | Error in early step propagates | Component + final tests |
| Plan-and-Solve | Plan, then execute plan | Missing substeps/constraints | Premature bad plan can anchor execution | Omitted requirements and outcomes |
| Tree/Graph of Thoughts | Explore/prune candidate branches | Search-like decision with meaningful score | Expensive; judge often shares errors | Budget-controlled search ablation |
| Generated knowledge / analogy | Supply self-generated context | Relevant transferable pattern | Self-generated facts are not evidence | Compare against retrieval and baseline |
| Self-consistency | Sample multiple paths and aggregate | Comparable discrete answers, diverse mistakes | Majority can be consistently wrong | Accuracy vs N, marginal cost |
| Self-refinement | Draft→specific critique→revision | Checkable defect / failing test | Vague same-model critique may worsen correct output | wrong→right AND right→wrong |
| Chain-of-verification | Enumerate facts to check before revising | Source-checkable statements | Internal Q&A can reproduce hallucinations | Claim/source entailment |

## Modern reasoning models

For models with internal reasoning, request the goal, relevant constraints, permitted tools, and final evidence/answer. Do not demand a visible hidden reasoning trace. Test model-specific changes instead of carrying old scaffolds forward. Current OpenAI guidance is a **dated provider recommendation**, not a cross-vendor theorem.

## Self-correction example

Weak: `Review your response and improve it.`

Stronger:

```text
These tests actually failed:
- test_duplicate_ids: second duplicate must be skipped
- test_missing_score: missing score must be treated as zero
Update only the affected behavior. Do not alter unrelated behavior.
After revising, rerun tests and report which passed and failed.
```

If tests cannot be run, say so; merely emitting a revised response is not verification.

## Search and aggregation cautions

- Compare under similar total inference budgets; more tokens alone may explain some gains.
- A cloned agent is not independent source evidence.
- Do not endlessly refine to maximize a model judge's score.
- Have a measurable stopping rule before starting sampling/search.

**Primary evidence:** [S001](https://arxiv.org/abs/2201.11903), [S002](https://openreview.net/forum?id=1PL1NIMMrw), [S003](https://openreview.net/forum?id=WZH7099tgfM), [S004](https://arxiv.org/abs/2305.10601), [S008](https://arxiv.org/abs/2303.17651), [S010](https://aclanthology.org/2024.acl-long.826/), [S013](https://arxiv.org/abs/2310.01798), [S015](https://arxiv.org/abs/2310.06117). Foundational results are benchmark- and model-specific; intrinsic self-correction evidence is mixed.
