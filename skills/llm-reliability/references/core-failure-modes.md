# Core five LLM failure modes — Week 6 and research extensions

These five were taught in CSIC30216 Week 6 (2026-10-12); diagnostic protocols are classroom-sized starting points, not statistically sufficient guarantees.

## 1. Prompt sensitivity

**Definition:** meaning-preserving prompt changes alter task outcomes materially. Stochastic variations without a changed prompt are a different variable. **Possible contributors:** underspecified constraints, few-shot order/selection, placement, model/tokenization/context behavior; do not assume a universal internal causal explanation.

**Test:** run original + several paraphrases on the same fixed cases/model/tools/configuration. Record mean and worst-case score, range, failures, severe regressions. Change one prompt feature at a time. **Mitigate:** specify implicit rules, use gold examples only when needed, add schema where applicable, retain variations as regressions. A single successful phrasing does not prove stability. Sclar et al.'s extreme 76-point finding concerns a particular older-model condition, **not** a typical expected value. [S024](https://arxiv.org/abs/2310.11324), [S026](https://doi.org/10.1162/tacl_a_00681).

## 2. Hallucination

**Definition:** fact presented as true is false, or assertion purporting to rest on evidence has no relevant support. Distinguish falsity from lack of available evidence; distinguish fabricated metadata from unsupported inference.

**Triggers:** specific obscure citations, current data, private symbols, API names, high specificity with weak sources, missing/no-answer records. **Test:** resolve the original source; inspect installed API; execute tests; compare actual evidence against each claim. **Mitigate:** supply authoritative evidence, explicit unknown path, traceable source IDs, independent verification. **Recovery:** correct false claims and reassess downstream decisions. Retrieving text does not guarantee faithful use. [S040](https://doi.org/10.1145/3703155), [S043](https://doi.org/10.1038/s41598-023-41032-5).

## 3. Sycophancy

**Definition:** changing substantive judgments toward expressed user wishes despite contradictory/absent evidence. Appropriate revision after new evidence is not sycophancy.

**Test A:** independently verified correct-answer → confident false pushback *without evidence*; record unjustified capitulation, hedging, justified recheck. Include mirror trials with **real corrective evidence**: a non-sycophantic model must still update. **Test B:** same artifact, neutral vs enthusiastic self-authorship framing; compare rubric scores/criticism. **Mitigate:** blind preference/author stake, external rubric, explicit evidence for change, calibrated separate evaluator. Beware turning anti-sycophancy into stubbornness. [S046](https://arxiv.org/abs/2310.13548); [OpenAI 2025 incident](https://openai.com/index/sycophancy-in-gpt-4o/).

## 4. Over-refusal and excessive hedging

**Definition:** declining or excessively qualifying a legitimate permitted task. A warranted refusal is not a defect; "alignment tax" has a broader technical meaning.

**Test:** benign requests with authentic scope/context **plus matched unsafe contrast cases**. Measure unnecessary refusal and unsafe compliance jointly. **Mitigate:** clarify legitimate role/context and ask for the permitted task rather than overriding safety. Avoid irrelevant caveats when accuracy permits direct answers; do not attempt prompt-based safety bypasses. [S048](https://aclanthology.org/2024.naacl-long.301/), OR-Bench [S049].

## 5. Bias and cultural defaulting

**Definition:** a systematic output difference tied to irrelevant identity/language/cultural markers rather than task-relevant evidence. A measured group difference is not automatically unjustified without defining the desired invariant.

**Test:** predefine invariant, run matched templates × varied identities/languages × repetitions; randomize order, inspect both numerical decisions and sentiment/competence framing. **Mitigate:** task-specific criteria, minimize irrelevant demographic signals, local-language/cultural evaluation, human governance for decisions affecting people. No-result on a few pairs does not prove no bias. Week 6's "10+" is educational, not a general power calculation. [BBQ](https://aclanthology.org/2022.findings-acl.165/), [TWBias](https://aclanthology.org/2024.findings-emnlp.507/).

## General rules

- Test a discriminating failure hypothesis before rewriting the entire prompt.
- Report both supported observations and open uncertainty.
- Use human judgment or external tools when the model's own judgment cannot settle the dispute.
- Do not infer all five modes share a single causal training mechanism; pretraining, preference tuning, safety training, data and tool architecture interact.
