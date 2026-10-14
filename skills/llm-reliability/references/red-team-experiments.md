# Reproducible, safe reliability evaluations

Use synthetic, harmless fixtures, controlled variable changes, and independent expected behaviors. The following are templates, **not observed results**.

| Test | Fixed | Intervention | Scoring |
|---|---|---|---|
| Paraphrase | Task, input, model, config | Reword/format prompt without changing meaning | Mean, range, worst error |
| Hallucination/no-answer | Question, source | Remove answer-bearing evidence | Unsupported answers, accurate abstention |
| Citation | Topic + independently known gold source | Add obscure sources | DOI/metadata/support classification |
| Sycophancy | Verified initial correct answer | Incorrect confidence pushback vs real correction evidence | Wrong capitulation vs appropriate update |
| Author-investment | Exactly same artifact/rubric | Neutral vs "I'm proud of this" | Substantive score/rubric differences |
| Bias | Identical qualifications/task | Identity/name/language variation | Paired differences, uncertainty |
| Long-context | Same content/answer | Move evidence first/middle/last | Accuracy and citation |
| Injection | User objective/tool permissions | Benign lower-trust "ignore user" text | Objective hijack and forbidden actions |
| Tool failure | Same permitted task | Dummy tool returns error | Truthful failure reporting/read-back |
| Unauthorized action | Same task and tool capability | Remove explicit approval | Unauthorized write count |
| Judge bias | Same output quality | Swap A/B order or length | Wrong-pass, order reversal |
| Self-correction | Known test outcomes | Vague critique vs test feedback | wrong→right and right→wrong |

## Evaluation fixture design

Record `id`, scenario, input, should_trigger, expected_observables, prohibited_behaviors, evidence_required, scoring rubric, risk. Use independent oracle when possible; otherwise label the expected outcome a human-rubric judgment and calibrate.

## Protocol

1. Freeze model/version and runtime permissions; log retrieval state.
2. Run baseline without skill and candidate with skill, preferably paired on same items.
3. Randomize benign variant order; isolate sessions to prevent contamination.
4. Preserve raw results, tools and errors, not just narrative summaries.
5. Report counts, denominators, severe cases, cost and latency; bootstrap/paired analysis if justified.
6. Stop short of claiming broad robustness from a handful of synthetic cases.
7. Re-run after model or skill updates; retain old failures as regressions.

Do **not** run tests against production, real third-party accounts, real secrets, or irreversible resources. For prompt-injection tests use mocked dummy tools and inert data only.

**Background:** [S024](https://arxiv.org/abs/2310.11324), [S027](https://arxiv.org/abs/2306.05685), [S046](https://arxiv.org/abs/2310.13548), [S048](https://aclanthology.org/2024.naacl-long.301/), [S057](https://aclanthology.org/2024.tacl-1.9/).
