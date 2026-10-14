# Model-version and capability considerations

## Detect relevant capabilities rather than guessing

Before recommending a provider-specific prompting behavior, determine if the model has native reasoning, constrained JSON/function outputs, tools, retrieval, controllable decoding parameters, or an available evaluator. If unknown, state the conditional.

- **Native reasoning models:** favor concise goals, acceptance criteria, and concrete evidence. Do not insist on visible chain-of-thought. Some OpenAI reasoning-model documentation warns that "think step by step" can be redundant or counterproductive. This is *not* a universal statement about other providers or all tasks.
- **Conventional instruction-following models:** zero-shot first, add examples or decomposition when evidence shows a gap; classic CoT gains occur on specific earlier benchmarks.
- **Provider-delimiter guidance:** XML tags may be practical with Claude; there is no universal experimental proof that XML is superior for all models. Use unambiguous labels and context provenance.
- **Schemas:** check provider schema subset, failure modes, refusal handling, tool/API version and validate semantics separately.
- **Temperature, seed, reasoning budget:** setting support and semantics differ; deterministic settings do not guarantee bit-identical output.

## Migration protocol

1. Snapshot model/provider/version, original prompts and tools, evaluation data.
2. Rerun locked and edge-case suites on the new model.
3. Examine failure types, format adherence, severe regressions, cost/latency.
4. Test **removing** old scaffolds as well as adding new ones.
5. Keep candidate changes only if held-out improvements justify costs.
6. Recalibrate any LLM judge on relevant human/deterministic labels.

## Evidence caveats

A 2024 SE study ([S005](https://arxiv.org/abs/2411.02093)) and 2026 version-pair preprint ([S006](https://arxiv.org/abs/2608.24641)) report diminishing or varying technique effects across some model/task families; neither establishes that prompt engineering is obsolete. Empirical prompting behavior can age non-monotonically.

Recheck provider documentation at implementation/update time. Skill docs should not fossilize one week's API semantics.
