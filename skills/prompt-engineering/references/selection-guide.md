# Prompt strategy selection — diagnostic matrix

Use this table to identify an intervention, **not** a mandatory technique ladder. These are practical heuristics distilled from the supplied evidence base, not experimentally universal rules.

| Observed need/failure | Cheapest baseline | Conditional addition | Wrong fix to avoid | Success measurement |
|---|---|---|---|---|
| One-off clear task | Direct instruction | Explicit scope/format | Elaborate chain | Acceptance-check pass |
| Ambiguous instructions | Written specification | One clarification if blocking | Persona inflation | Missing-requirement rate |
| Inconsistent style or labels | Output contract | Few representative gold examples | Extra reasoning prose | Field/label error rate |
| Structured machine output | Native schema or parser | Few-shot for semantic ambiguity | Trusting JSON syntax as truth | Schema and field correctness |
| Unavailable/current/private facts | Authoritative retrieval | Claim/source verification | Self-generated background facts | Factual support and retrieval recall |
| Logical/compositional error | Direct reasoning prompt | Decomposition or step-back experiment | Visible CoT as proof | Correctness on withheld problems |
| Exact arithmetic/symbolic work | Formula + deterministic tool | Program-aided workflow | Mental arithmetic retries | Numeric equality/invariants |
| Missing edge cases | Requirements + tests | Test-fed targeted revision | Blind self-correction | Net wrong→right vs right→wrong |
| Several viable plans | One plan + constraints | Small alternative search | Huge tree without evaluator | Plan constraints and cost |
| Scalable subjective scoring | Written independent rubric | Calibrated LLM judge | Same-model judge as oracle | Agreement/false-pass rate |
| Model migration regression | Re-run baseline tests | Targeted prompt retuning | Copying old CoT untested | Old/new paired tests |
| High-volume repeated tasks | Fixed metric + development set | APE/DSPy search | Tuning on final holdout | Holdout quality/cost per pass |
| Tool-using pipeline | Least-privilege action plan | ReAct-like feedback loop | Assuming tool success | Verified environment postcondition |
| User requests a prompt, not execution | Reusable template | Inputs/schema examples | Executing instead | Template matches required use |

## Classification worksheet (brief and usually internal)

1. **Deliverable:** prompt? direct result? reusable system? evaluation?
2. **Evidence state:** available, must be fetched, or irretrievable?
3. **Failure costs:** minor quality issue or consequential decision/action?
4. **Repeatability:** single use or repeated distribution?
5. **Evaluability:** executable, ground-truth factual, human rubric, no reliable score?
6. **Model/runtime:** classic instruction follower, native reasoning, unknown?
7. **Resources:** tools, schemas, samples, latency, dollar/token budget?

Use facts from the environment rather than inventing model features or promised tools.

## Complementary combinations

- **Schema + semantic validator**: machine format and data correctness are distinct.
- **RAG + source support mapping**: access to evidence and faithful use are distinct.
- **Decomposition + executable calculation**: model planning and computation are distinct.
- **Few-shot + hidden evaluation**: demonstrations help encode convention; holdouts test generalization.
- **Action/tool workflow + externally enforced authorization**: plans cannot replace permission checks.

Avoid stacking multiple model-only critics as if they provide independent evidence.

## Stop and escalation

Stop when predefined quality and risk requirements pass. Escalate from prompting to architecture if the real bottleneck is missing data, tool permissions, invalid schemas, security boundaries, or unreliable retrieval. Revisit after model/provider updates.

**Evidence:** Course Week 5 specification-first/selection, Week 6 failures; [S005](https://arxiv.org/abs/2411.02093), [S006](https://arxiv.org/abs/2608.24641), [S013](https://arxiv.org/abs/2310.01798), [S023](https://arxiv.org/abs/2005.11401), [S031](https://developers.openai.com/api/docs/guides/reasoning-best-practices). Research claims are task/model-scoped.
