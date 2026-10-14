# LLM-evaluator, metric and experiment failures

## LLM-as-judge pitfalls

Potential biases include position/order, verbosity/length, anchoring, author preference contamination, self-enhancement in certain contexts, and correlated knowledge errors. Their magnitude varies with judge, criterion, and data; not universal constants.

**Test:** predefined rubric; blind origin/author; swap candidate order; include deliberately defective and clean examples; compare criterion decisions to human gold or deterministic checks. Report false-pass rate, agreement, order-swap discrepancies, and length sensitivity. **Mitigate:** stronger grounded evidence, calibrated separate judge, structured criteria, human escalation for high-stakes outcomes. A separate model call is not independent proof of factual truth. [S027](https://arxiv.org/abs/2306.05685).

## Evaluation data contamination / overfitting

Repeatedly inspecting test examples during prompt tuning makes the set part of development data. Public benchmark performance can be inflated by training contamination, often impossible to rule out for proprietary systems.

**Mitigate:** predefine outcome metric; development dataset; **locked final holdout**; regression/adversarial suite; fresh rotation. Report number of tried prompts and model versions. Hold input distribution and tool access constant across comparisons. [S058](https://aclanthology.org/2024.findings-emnlp.30/).

## Reward / specification gaming

A model or optimizer may maximize a proxy and miss the user's objective: verbosity boosts judge score, tests get weakened to make code pass, agent reports artifact existence instead of functional behavior. **Mitigate:** protect validators; use external outcome measures, tests not editable by implementer where possible, multiple independent checks and severe-failure tracking. Do not only optimize the prettiest demo.

## Self-correction failures

Same-model critique can rubber-stamp incorrect output or turn correct into incorrect. Measure the 2×2 transitions between baseline and revised correctness, not merely final judge score. Supply actual failing tests, source contradictions, and objective feedback rather than "improve". [S008](https://arxiv.org/abs/2303.17651), [S013](https://arxiv.org/abs/2310.01798).

## Valid output can still be wrong

JSON/schema-valid extraction can invent values. A passing unit test can miss security cases. A real citation can fail to support a claim. Validate at the layer where the user cares about correctness.
