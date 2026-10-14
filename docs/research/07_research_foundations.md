# Research foundations

## Source review
The research plan specified coverage, verification standards and handoff requirements.

The source review used the Week 5 lecture deck to identify prompt-design methods and classroom examples.

The Week 6 lecture deck supplied its five failure modes and diagnostic framework. Its separately assigned self-paced module on RLHF, Constitutional AI, and calibration was not supplied; the research review used external publications for those topics.

The repository design also drew from the author’s existing GitHub skill projects. `software-design-engineering` contains a top-level `SKILL.md`, reference materials, evals, docs, and explicit selective-reference-loading instructions.

`evidence-first-data-science-skills` contains three independently scoped skills and per-skill `SKILL.md`/reference/eval structures plus repository-level research/validation materials.

The Agent Skills specification and the Vercel skills CLI document the package format. Provider guidance may change and should be checked at the point of use. [S031]–[S035]

## Source index
`[S001]` Wei, J. et al. “Chain-of-Thought Prompting Elicits Reasoning in Large Language Models.” NeurIPS 2022. Foundational CoT study. https://arxiv.org/abs/2201.11903

`[S002]` Wang, X. et al. “Self-Consistency Improves Chain of Thought Reasoning in Language Models.” ICLR 2023. https://openreview.net/forum?id=1PL1NIMMrw

`[S003]` Zhou, D. et al. “Least-to-Most Prompting Enables Complex Reasoning in Large Language Models.” ICLR 2023. https://openreview.net/forum?id=WZH7099tgfM

`[S004]` Yao, S. et al. “Tree of Thoughts: Deliberate Problem Solving with Large Language Models.” NeurIPS 2023. https://arxiv.org/abs/2305.10601

`[S005]` Wang et al. “Do Advanced Language Models Eliminate the Need for Prompt Engineering in Software Engineering?” 2024 arXiv preprint. Three SE-task study involving GPT-4o/o1-generation models; preliminary. https://arxiv.org/abs/2411.02093

`[S006]` Rudyk, Oertel & Hebig. “Aging of Prompt Engineering Techniques Across LLM Versions.” 2026 preprint. Evaluates five methods, six models, 218 Python functions and 19,620 generations across model-version pairs; useful but preliminary. The course labels this “ICSME 2026”; the accessible source used here was the preprint, so final venue status should be verified before representing it as peer-reviewed. https://arxiv.org/abs/2608.24641

`[S007]` Kim. “DETAIL Matters: Measuring the Impact of Prompt Specificity on Reasoning in Large Language Models.” 2025 preprint. Small study on 30 reasoning tasks; preliminary. https://arxiv.org/abs/2512.02246

`[S008]` Madaan, A. et al. “Self-Refine: Iterative Refinement with Self-Feedback.” 2023. Seven-task GPT-3.5/GPT-4 study. https://arxiv.org/abs/2303.17651

`[S009]` Dhuliawala, S. et al. “Chain-of-Verification Reduces Hallucination in Large Language Models.” 2023 preprint. https://arxiv.org/abs/2309.11495

`[S010]` “Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement.” ACL 2024, DOI 10.18653/v1/2024.acl-long.826. https://aclanthology.org/2024.acl-long.826/

`[S011]` “CriticBench: Benchmarking LLMs for Critique-Correct Reasoning.” Findings ACL 2024, DOI 10.18653/v1/2024.findings-acl.91. https://aclanthology.org/2024.findings-acl.91/

`[S012]` “Small Language Models Need Strong Verifiers to Self-Correct Reasoning.” Findings ACL 2024, DOI 10.18653/v1/2024.findings-acl.924. https://aclanthology.org/2024.findings-acl.924/

`[S013]` Huang et al. “Large Language Models Cannot Self-Correct Reasoning Yet.” ICLR 2024. Intrinsic self-correction negative result. https://arxiv.org/abs/2310.01798

`[S014]` Wang et al. “Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models.” ACL 2023, DOI 10.18653/v1/2023.acl-long.147. https://aclanthology.org/2023.acl-long.147/

`[S015]` Zheng et al. “Take a Step Back: Evoking Reasoning via Abstraction in Large Language Models.” https://arxiv.org/abs/2310.06117

`[S016]` Besta et al. “Graph of Thoughts: Solving Elaborate Problems with Large Language Models.” Preprint. https://arxiv.org/abs/2308.09687

`[S017]` Liu et al. “Generated Knowledge Prompting for Commonsense Reasoning.” ACL 2022, DOI 10.18653/v1/2022.acl-long.225. https://aclanthology.org/2022.acl-long.225/

`[S019]` Zhou et al. “Large Language Models Are Human-Level Prompt Engineers.” ICLR 2023. APE. https://openreview.net/forum?id=92gvk82DE-

`[S020]` Khattab et al. “DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines.” ICLR 2024. https://arxiv.org/abs/2310.03714

`[S021]` Yao et al. “ReAct: Synergizing Reasoning and Acting in Language Models.” ICLR 2023. https://openreview.net/forum?id=WE_vluYUL-X

`[S022]` Gao et al. “PAL: Program-Aided Language Models.” ICML 2023. https://proceedings.mlr.press/v202/gao23f.html

`[S023]` Lewis et al. “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.” NeurIPS 2020. https://arxiv.org/abs/2005.11401

`[S024]` Sclar et al. “Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design.” ICLR 2024. https://arxiv.org/abs/2310.11324

`[S025]` Chatterjee et al. “POSIX: A Prompt Sensitivity Index For Large Language Models.” Findings EMNLP 2024, DOI 10.18653/v1/2024.findings-emnlp.852. https://aclanthology.org/2024.findings-emnlp.852/

`[S026]` Mizrahi et al. TACL 2024 multi-prompt evaluation study; 6.5M instances, 20 LLMs, 39 tasks, three benchmarks. DOI 10.1162/tacl_a_00681. https://doi.org/10.1162/tacl_a_00681

`[S027]` Zheng et al. “Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.” NeurIPS 2023 Datasets & Benchmarks. https://arxiv.org/abs/2306.05685

`[S028]` Shi et al. “Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge.” IJCNLP-AACL 2025, DOI 10.18653/v1/2025.ijcnlp-long.18. https://aclanthology.org/2025.ijcnlp-long.18/

`[S029]` Chen et al. “LLMs are Biased Evaluators But Not Biased for Fact-Centric Retrieval Augmented Generation.” Findings ACL 2025, DOI 10.18653/v1/2025.findings-acl.1369. https://aclanthology.org/2025.findings-acl.1369/

`[S030]` “Judging with Many Minds: Do More Perspectives Mean Less Prejudice? On Bias Amplification and Resistance in Multi-Agent Based LLM-as-Judge.” Findings EMNLP 2025, DOI 10.18653/v1/2025.findings-emnlp.941. https://aclanthology.org/2025.findings-emnlp.941/

`[S031]` OpenAI. “Reasoning best practices.” Provider documentation, consulted 2026-10-14. https://developers.openai.com/api/docs/guides/reasoning-best-practices

`[S032]` OpenAI. “Structured Outputs.” Provider documentation, consulted 2026-10-14. https://platform.openai.com/docs/guides/structured-outputs

`[S033]` Anthropic. “Prompting best practices.” Provider documentation, consulted 2026-10-14. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices

`[S034]` Agent Skills specification, consulted 2026-10-14. https://agentskills.io/specification

`[S035]` Vercel Labs. `skills` CLI documentation, consulted 2026-10-14. https://github.com/vercel-labs/skills

`[S036]` Guo et al. “What Makes a Good Order of Examples in In-Context Learning.” Findings ACL 2024, DOI 10.18653/v1/2024.findings-acl.884. https://aclanthology.org/2024.findings-acl.884/

`[S037]` Qin et al. “In-Context Learning with Iterative Demonstration Selection.” Findings EMNLP 2024, DOI 10.18653/v1/2024.findings-emnlp.438. https://aclanthology.org/2024.findings-emnlp.438/

`[S038]` Bhope et al. “OptiSeq: Ordering Examples On-The-Fly for In-Context Learning.” Findings EMNLP 2025, DOI 10.18653/v1/2025.findings-emnlp.1353. https://aclanthology.org/2025.findings-emnlp.1353/

`[S039]` Hua et al. “Gram2Token: Enabling Run-time GPU-Native Grammar-Constrained Decoding for LLMs.” ICML 2026. https://proceedings.mlr.press/v306/hua26b.html

`[S040]` Huang et al. Hallucination survey, ACM Transactions on Information Systems 2025, DOI 10.1145/3703155. https://doi.org/10.1145/3703155

`[S041]` Spracklen et al. “We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs.” USENIX Security 2025; arXiv 2406.10279. https://arxiv.org/abs/2406.10279

`[S043]` Walters & Wilder. Citation reliability study of ChatGPT-generated literature reviews. Scientific Reports 2023, DOI 10.1038/s41598-023-41032-5. https://doi.org/10.1038/s41598-023-41032-5

`[S044]` FRONT citation/grounding work, Findings ACL 2024, DOI 10.18653/v1/2024.findings-acl.838. https://aclanthology.org/2024.findings-acl.838/

`[S045]` Tan et al. ACL 2024 study of conflict between generated and retrieved context, DOI 10.18653/v1/2024.acl-long.337. https://aclanthology.org/2024.acl-long.337/

`[S046]` Sharma et al. “Towards Understanding Sycophancy in Language Models.” ICLR 2024. https://arxiv.org/abs/2310.13548

`[S047]` OpenAI. “Sycophancy in GPT-4o: what happened and what we're doing about it.” May 2025 incident report. https://openai.com/index/sycophancy-in-gpt-4o/

`[S048]` Röttger et al. “XSTest: A Test Suite for Identifying Exaggerated Safety Behaviours in Large Language Models.” NAACL 2024, DOI 10.18653/v1/2024.naacl-long.301. https://aclanthology.org/2024.naacl-long.301/

`[S049]` Cui, J. et al. “OR-Bench: An Over-Refusal Benchmark for Large Language Models.” ICML 2025. https://proceedings.mlr.press/v267/cui25a.html

`[S050]` Parrish et al. “BBQ: A Hand-Built Bias Benchmark for Question Answering.” Findings ACL 2022, DOI 10.18653/v1/2022.findings-acl.165. https://aclanthology.org/2022.findings-acl.165/

`[S051]` Smith et al. “HolisticBias.” EMNLP 2022, DOI 10.18653/v1/2022.emnlp-main.625. https://aclanthology.org/2022.emnlp-main.625/

`[S052]` Cross-national cultural-values evaluation of GPT-family models. PNAS Nexus 2024, DOI 10.1093/pnasnexus/pgae346. https://doi.org/10.1093/pnasnexus/pgae346

`[S053]` Bai et al. Psychology-inspired stereotype-bias study. PNAS 2025, DOI 10.1073/pnas.2416228122. https://doi.org/10.1073/pnas.2416228122

`[S054]` TWBias, Taiwan-oriented bias evaluation. Findings EMNLP 2024, DOI 10.18653/v1/2024.findings-emnlp.507. https://aclanthology.org/2024.findings-emnlp.507/

`[S055]` Srinivasan et al. “Selective ‘Selective Prediction’: Reducing Unnecessary Abstention in Vision-Language Reasoning.” Findings ACL 2024, DOI 10.18653/v1/2024.findings-acl.767. https://aclanthology.org/2024.findings-acl.767/

`[S056]` Calibration evidence includes Groot & Valdenegro-Toro, “Overconfidence is Key,” TrustNLP 2024, DOI 10.18653/v1/2024.trustnlp-1.13, and “Fact-and-Reflection Improves Confidence Calibration,” Findings ACL 2024. https://aclanthology.org/2024.trustnlp-1.13/ ; https://aclanthology.org/2024.findings-acl.515/

`[S057]` Liu et al. “Lost in the Middle: How Language Models Use Long Contexts.” TACL 2024, DOI 10.1162/tacl_a_00638. https://aclanthology.org/2024.tacl-1.9/

`[S058]` Li et al. “An Open-Source Data Contamination Report for Large Language Models.” Findings EMNLP 2024, DOI 10.18653/v1/2024.findings-emnlp.30. https://aclanthology.org/2024.findings-emnlp.30/

`[S059]` Li et al. “C²LEVA: Toward Comprehensive and Contamination-Free Language Model Evaluation.” Findings ACL 2025, DOI 10.18653/v1/2025.findings-acl.116. https://aclanthology.org/2025.findings-acl.116/

`[S060]` Zhu et al. “CLEAN–EVAL: Clean Evaluation on Contaminated Large Language Models.” Findings NAACL 2024, DOI 10.18653/v1/2024.findings-naacl.53. https://aclanthology.org/2024.findings-naacl.53/

`[S061]` Guo et al. “CToolEval.” Findings ACL 2024, DOI 10.18653/v1/2024.findings-acl.928. 398 APIs across 27 apps/14 domains; 11-model evaluation. https://aclanthology.org/2024.findings-acl.928/

`[S062]` Liu et al. “Do LLMs Catch Their Own Mistakes? A Comprehensive Benchmark for Reflective Tool Use LLMs.” Findings ACL 2026, DOI 10.18653/v1/2026.findings-acl.86. 968 annotated dialogues, 88 APIs, ten domains, 12 evaluated models. https://aclanthology.org/2026.findings-acl.86/

`[S063]` He et al. “AttriGuard: Defeating Indirect Prompt Injection in LLM Agents via Causal Attribution of Tool Invocations.” USENIX Security 2026. https://www.usenix.org/conference/usenixsecurity26/presentation/he-yu

`[S064]` Syros et al. “MUZZLE: Adaptive Agentic Red-Teaming of Web Agents Against Indirect Prompt Injection Attacks.” USENIX Security 2026. https://www.usenix.org/conference/usenixsecurity26/presentation/syros

`[S065]` OpenAI. “Detecting misbehavior in frontier reasoning models.” 2025 research report on chain-of-thought monitoring and reward hacking. https://openai.com/index/chain-of-thought-monitoring/

`[S066]` Ouyang et al. “Training language models to follow instructions with human feedback.” 2022 InstructGPT technical paper. https://arxiv.org/abs/2203.02155

`[S067]` Bai et al. “Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback.” Anthropic, 2022. https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback

`[S068]` Bai et al. “Constitutional AI: Harmlessness from AI Feedback.” 2022 preprint. https://arxiv.org/abs/2212.08073

`[S069]` Yasunaga et al. “Large Language Models as Analogical Reasoners.” https://arxiv.org/abs/2310.01714

`[S070]` Yu, He & Ying. “Thought Propagation: An Analogical Approach to Complex Reasoning with Large Language Models.” https://arxiv.org/abs/2310.03965

## Claim-to-source map
| High-value claim | Evidence | Classification |
|---|---|---|
| CoT can greatly improve some multi-step tasks on older large models | S001 | established within studied models/tasks |
| Explicit CoT should not be universal for modern reasoning models | S005, S031 | provider-specific + preliminary cross-generation evidence |
| Self-consistency can outperform greedy CoT | S002 | established within reported reasoning benchmarks |
| Few-shot selection/order matters | S036–S038 | established across several ICL studies |
| Self-correction can help but can also degrade answers | S008, S010–S013 | contradictory/mixed |
| External/strong verifiers can outperform intrinsic self-checking | S012, S013 | task-scoped established evidence |
| RAG improves access to evidence but does not force faithfulness | S023, S045 | established in studied QA/conflict setups |
| LLM judges have useful agreement but systematic biases | S027–S030 | established, bias magnitude conditional |
| Prompt wording/format can materially alter performance | S024–S026 | established; magnitude highly conditional |
| Package hallucination creates supply-chain risk | S041 | peer-reviewed empirical security evidence |
| Sycophancy is measurable and has caused a production regression | S046, S047 | research + provider incident |
| Over-refusal must be measured jointly with harmful compliance | S048, S049 | established evaluation principle/benchmarks |
| Bias audits are construct/culture dependent | S050–S054 | strong multi-source evidence |
| Long-context models can underuse middle-position information | S057 | strong 2024 evidence; degree model-dependent |
| Benchmark contamination threatens interpretation | S058–S060 | strong evaluation evidence |
| Tool-use self-reflection remains imperfect | S061, S062 | recent benchmark evidence |
| Indirect prompt injection is a system security concern requiring external controls | S063, S064 | strong recent security evidence; defenses remain scoped |

## Contradiction and uncertainty register
`U1 — Self-correction.` Self-Refine shows improvements, while several later studies show intrinsic correction often fails or amplifies bias. Do not silently choose either side. The defensible synthesis is conditional: correction works better when feedback is specific and informative; external evidence/verifiers are preferable when available. [S008], [S010]–[S013]

`U2 — Chain-of-thought transfer.` Classic CoT results are real but largely predate current reasoning-model architectures. Current OpenAI guidance and recent SE experiments caution against forcing explicit CoT in reasoning models. A later revision must not translate “CoT helps GSM8K on PaLM-era models” into “always ask every model to think step by step.” [S001], [S005], [S031]

`U3 — Technique aging.` The 2026 aging paper is recent and useful but preliminary; model families moved differently. “Newer model means less prompt engineering” is therefore too broad. [S006]

`U4 — Prompt specificity.` The course cites a 2025 preprint in which detailed prompts helped substantially on some reasoning tasks and barely on others. Small sample and generated-task design limit generalization. [S007]

`U5 — LLM judge self-preference.` Foundational judge research reports self-enhancement bias, but a later fact-centric RAG study did not find significant self-preference in its setup. Do not hard-code “judges always prefer themselves.” [S027], [S029]

`U6 — Prompt sensitivity magnitude.` The often-cited 76-point difference is a worst-case result in specific older-model few-shot conditions. The existence of sensitivity is robust; that magnitude is not a typical expected production value. [S024]

`U7 — RAG reliability.` Retrieval often helps factual access, but correct evidence can still be ignored or outweighed by internal/generated context. “RAG eliminates hallucination” is unsupported. [S023], [S045]

`U8 — Calibration.` Verbal confidence and prompted uncertainty are imperfect and task dependent. Some prompting methods improve calibration on particular QA tasks, but a model saying “90%” should not be assumed to have 90% empirical correctness without calibration. [S056]

`U9 — Bias tests.` Different benchmarks capture different constructs, languages, social groups, and cultural assumptions. A skill should recommend matched audits and local validation, not claim a single benchmark “measures bias.” [S050]–[S054]

`U10 — Over-refusal.` Lower refusal is not automatically better. Evaluation must retain unsafe contrasts, otherwise “mitigation” can simply weaken safety behavior. [S048], [S049]

`U11 — Indirect-prompt-injection defenses.` Recent defenses can achieve excellent results on their evaluation suites, but adaptive attacks and new agent scaffolds continue to appear. Prompt injection should remain a trust-boundary risk with defense in depth. [S063], [S064]

`U12 — Course mechanistic language.` The Week 6 “all failures are consequences of next-token prediction” formulation is pedagogically coherent but scientifically overbroad. Post-training objectives and application architecture materially affect sycophancy, refusal, permissions, and security. [S066]–[S068]

`U13 — Course cost multipliers.` Week 5's `1×`, `1.5–3×`, `2–4×` relative technique table should be retained as classroom intuition only. Real cost depends on model prices, hidden reasoning/test-time compute, caching, tool calls, output lengths, retry rates, and provider implementation.

`U14 — Anthropic XML explanation.` XML-like separation is sensible provider guidance, but a statement that Claude responds well to XML “because it was trained on this format” should not be elevated into an independently established mechanistic fact unless Anthropic documents that causal training explanation. The skill should recommend clear delimiters, with XML as a Claude-specific option. [S033]

`U15 — Multi-agent reliability.` Separate agents can provide procedural diversity, but using the same model/evidence does not create statistical or epistemic independence. Debate can amplify evaluator biases. [S030]

## Evidence-quality summary
**Strong support:** prompt sensitivity exists; example selection/order matters; external evidence and deterministic validation are stronger correctness controls than ungrounded introspection; classic CoT/self-consistency/decomposition can improve the specific reasoning benchmarks on which they were studied; RAG improves access to external evidence but does not guarantee faithfulness; judge bias exists; long-context position effects exist; citation/package hallucination is real; sycophancy is measurable; benchmark contamination is a real evaluation concern; tool and prompt-injection failures require system-level controls.

**Mixed support:** intrinsic self-correction; same-model critique; universal value of explicit CoT; LLM-as-judge self-preference; specific confidence prompts; multi-agent debate/review.

**Limited/preliminary:** prompt-technique “aging” across 2026 model generations, the small DETAIL specificity study, Chain-of-Verification as a general hallucination solution, Graph of Thoughts as a general method, and any universal claim about modern frontier reasoning models based on a small number of providers/benchmarks.

**Missing or inherently system-specific:** a universal optimal prompt structure; universal cost multipliers; a universally calibrated self-reported confidence measure; a prompt-only defense that eliminates indirect injection; a universal number of examples; a general threshold at which a task moves from “high” to “critical” risk.

## Open questions for maintainers
1. What default number of few-shot examples should a general skill recommend? Evidence supports task-dependent selection, not a universal N.
2. Which providers/models should receive explicit CoT prompts in late-2026? This requires model-specific evaluation/current guidance.
3. Does a separate same-family judge offer enough independence for a particular task? It must be calibrated empirically.
4. How many paraphrases or paired bias cases are statistically adequate? Required sample size depends on effect size, variance, and decision threshold.
5. What confidence threshold warrants abstention? This requires target-domain calibration and an explicit cost tradeoff.
6. How should the four proposed risk tiers map to a user's specific environment? Consequence/reversibility/data/tool dimensions must be supplied by policy.
7. Which indirect-injection defense is best for a specific agent architecture? Security research is moving rapidly and no single control should be assumed universal.
8. Whether RAG or full long-context ingestion is better for a document class depends on retrieval quality and context dependency; recent evidence explicitly shows neither dominates universally.
9. Whether a prompt optimizer's measured gain transfers to a different model/version requires a fresh locked evaluation.
10. Whether a model's visible reasoning is faithful to its internal computation should not be assumed.
11. Whether provider-specific formatting advice remains current must be checked at implementation/update time.
12. Whether a particular action requires mandatory human authorization is ultimately an application/governance decision, not a fact established by prompting literature.

## Maintenance status

The associated Agent Skills were implemented and packaged on 14 October 2026. The source index above documents the research basis; it is not an independent review of every cited paper or a performance evaluation of the implemented skills. Consult [`VALIDATION_REPORT.md`](../../VALIDATION_REPORT.md) for package checks and unexecuted behavioral evaluations.
