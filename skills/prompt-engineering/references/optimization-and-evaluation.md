# Prompt optimization and credible evaluation

## Establish task performance, not superficial elegance

At minimum record task population, goal, model/provider/version, prompt version, tools/retrieval state, sampling configuration, evaluation set identity, **baseline**, principal score, severe failures, costs, latency, and human work.

Use development examples for iteration, an **untouched holdout** for final comparison, and regression fixtures for known failure cases. Reusing the final holdout to choose prompts makes it development data.

## Methods

- **Automatic Prompt Engineering (APE):** propose prompts, select on development examples, evaluate once on held-out cases. Avoid multiple-comparison optimism.
- **DSPy:** use signatures/modules plus an optimizer and metric to compile a repeated LLM program; suitable for workflows with enough examples and costly enough repetition to justify optimization.
- **LLM-as-judge:** score subjective qualities with a predefined criterion rubric, calibrated against human decisions. Blind author identity, swap A/B order, include deliberately weak and clean controls. Same-model judgment is a proxy, not independent factual proof.
- **Ablation:** baseline vs baseline+examples; baseline+retrieval; baseline+verification, holding model/task variables constant. Remove one stage of a compound system to identify incremental value.

## Evaluation measures

| Workflow | Primary measurements |
|---|---|
| Extract/classify | field precision/recall/F1, label confusion, schema validity |
| Code | compilation, tests, type checking, behavioral invariants |
| Retrieval QA | answer correctness, retrieval recall, claim/source support |
| Research citations | source existence, metadata match, claim entailment |
| Agent | valid tool/arguments, authorized action, observed postcondition |
| Writing | preregistered rubric + meaningful human assessment |
| Judge | agreement vs known labels, wrong-pass rate, order-swap stability |

Track `cost per accepted task = total inference + tools + human review + recovery cost divided by accepted tasks`, not just prompt tokens. Measure tail latency for multiple-call pipelines.

## Robustness

Sample meaning-preserving paraphrases, input lengths, distractors, example order/subset, no-answer cases, model upgrades, and stochastic replicates when feasible. No fixed count establishes general robustness. For paired changes, report paired deltas and appropriate uncertainty.

## Experiment result template

```text
Question / metric / acceptance threshold:
Baseline prompt+model:
Candidate prompt+model:
Development vs locked evaluation set:
Cases and exclusions:
Primary result and severe errors:
Known regressions:
Cost/task and latency:
External checks run:
Statistical uncertainty (if meaningful):
Decision and limitations:
```

Do not describe stored JSON evaluation fixtures as measured improvements until actual agent runs are scored.

**Evidence:** [S019](https://openreview.net/forum?id=92gvk82DE-), [S020](https://arxiv.org/abs/2310.03714), [S027](https://arxiv.org/abs/2306.05685), [S026](https://doi.org/10.1162/tacl_a_00681). Effects are model/metric/dataset dependent.
