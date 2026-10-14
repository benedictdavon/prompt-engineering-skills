# Factual, citation, API, reasoning and confidence failures

## Diagnostic taxonomy

| Symptom | Failure class | Cheapest evidence | Do not do |
|---|---|---|---|
| Paper/DOI/author mismatch | Citation hallucination | Original publisher/DOI/source text | Assume "real DOI" means claim supported |
| Code imports unfamiliar package | Package hallucination / supply chain | Registry existence, publisher provenance, dependency manifest | Auto-install plausible names |
| Unknown function/parameter | API hallucination | Installed version, type signatures, official docs | Invent version-independent signature |
| Temporal answer presented as current | Outdated claim | Dated authoritative source | Treat undated memory as current |
| Fluent wrong derivation | Reasoning/faithfulness error | Deterministic recomputation, invariants, tests | Treat visible steps as proof |
| Confident unsupported answer | Miscalibration / missing abstention | Evidence sufficiency, empirical calibration | Equate language confidence to probability |

## Factual verification ladder

1. Identify important falsifiable claims and their consequences.
2. Resolve **original** source and scope (date, versions, population).
3. Verify existence and metadata of papers before claim entailment.
4. Read specific supporting passage; distinguish `supports`, `partially`, `contradicts`, and `not found`.
5. Check source independence and conflicts. Mark hypotheses as such.
6. Correct/remove unsupported claims, then check dependent outputs.

For code: inspect the actual symbol/library version, registry and lockfile; execute or type-check where feasible. An unfamiliar generated dependency is a potential **security** issue (slopsquatting), not just a spelling mistake. [S041](https://arxiv.org/abs/2406.10279).

## Abstention vs unjustified confidence

Have a legitimate no-answer path, such as `Unknown from supplied evidence`. If probabilistic confidence is needed, collect outcomes and evaluate calibration, not just verbal confidence. A system can become too cautious: measure both error among answered examples and useful answer coverage. Use empirically selected thresholds appropriate to actual error costs. [Calibration](https://aclanthology.org/2024.trustnlp-1.13/).

## Reasoning and correction

When a reasoning claim fails, restart from verified data or independently executable computation. Do not produce a cosmetically smoother rationale for the same unsupported answer. Track right→wrong regressions when self-correction is used. [S013](https://arxiv.org/abs/2310.01798).

## Residual risk

Sources can be stale, retrieval can miss key evidence, and tests can under-cover behavior. A correct citation may still fail to entail the cited claim; a model's self-assessed certainty is not calibrated probability.
