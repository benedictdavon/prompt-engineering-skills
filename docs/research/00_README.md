# Research notes

These notes preserve the literature review used to develop the [`prompt-engineering`](../../skills/prompt-engineering/SKILL.md) and [`llm-reliability`](../../skills/llm-reliability/SKILL.md) skills. The source document was a consolidated research report provided on 14 October 2026. Its factual and bibliographic claims have not all been independently rechecked; see [research provenance](../../RESEARCH_FOUNDATIONS.md).

These are supporting references, not agent instructions. Installed skills do not depend on this directory.

## Index

| File | Subject |
|---|---|
| [01_prompting_techniques.md](01_prompting_techniques.md) | Prompt construction, reasoning and decomposition, retrieval, tools, and optimization methods |
| [02_technique_selection.md](02_technique_selection.md) | Task classification, method selection, cost, and stopping conditions |
| [03_prompt_evaluation.md](03_prompt_evaluation.md) | Controlled comparisons, holdouts, robustness, judges, and reporting |
| [04_llm_failure_modes.md](04_llm_failure_modes.md) | Model, context, evaluation, agent and security failures |
| [05_failure_mitigation.md](05_failure_mitigation.md) | Diagnostics, preventive controls, verification and recovery |
| [06_reliability_evaluation.md](06_reliability_evaluation.md) | Risk classification, adversarial testing, agent trajectories and release criteria |
| [07_research_foundations.md](07_research_foundations.md) | Source index, claim map, conflicting results and research limitations |

## Evidence categories

- **Empirical finding:** Reported result under the conditions evaluated in a cited study; not necessarily generalizable.
- **Preliminary finding:** Preprint, narrow evaluation, small sample, older model generation, or unresolved publication status.
- **Hypothesis:** Proposed explanation without decisive causal evidence.
- **Engineering recommendation:** Practical policy based on evidence, cost, and consequences; requires validation for the intended workflow.
- **Open question:** Insufficient, conflicting, or context-dependent evidence.

## Course material

The originating literature review also used the NYCU course *AI-in-the-Loop in Software Project Cycle*, Week 5 (prompt engineering) and Week 6 (failure modes), October 2026. Lecture-derived statements are identified as `[C5]` or `[C6]` with page references. The slides are not included, and they are not substitutes for primary research when assessing empirical effectiveness.

Week 5 covered zero-shot, few-shot, chain-of-thought, step-back and self-correction techniques, prompt components, specification-first drafting, and LLM-based evaluation. Week 6 covered prompt sensitivity, hallucination, sycophancy, over-refusal and bias, together with diagnostic experiments and downstream agent risks.

## Reading the notes

Source IDs such as `[S013]` refer to entries in the [source index](07_research_foundations.md). Pay attention to each finding's model version, benchmark and publication status. In particular, older chain-of-thought improvements, self-refinement results, and prompt-injection defenses do not establish universal behavior on newer models.
