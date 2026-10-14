# Prompting techniques

## Catalog conventions
Each entry distinguishes empirical results from engineering judgment. “Cost” describes relative calls/tokens/tool work rather than universal dollar multipliers; actual price depends on model, caching, provider, reasoning budget, and retry rate. Week 5's illustrative multipliers—e.g. more tokens for few-shot/CoT and 2–3 calls for self-correction—are useful classroom intuitions, not model-independent measurements. [C5 pp. 27, 50]

## Zero-shot, one-shot, and few-shot / in-context demonstrations — foundational prompting
1. **Problem and expected improvement:** Zero-shot minimizes overhead when the instruction already determines the desired behavior. One/few-shot demonstrations are intended to reduce ambiguity about labels, style, transformation, or output conventions.
2. **Mechanism:** Demonstrations place solved input/output mappings in context. They do not update weights.
3. **Evidence:** Few-shot performance is highly sensitive to which examples are selected and in what order. Findings of EMNLP 2024 demonstrated that similarity versus diversity is task-dependent; Findings ACL 2024 and EMNLP 2025 independently studied substantial ordering sensitivity. [S036]–[S038]
4. **Appropriate tasks/prerequisites:** classification labels, extraction conventions, transformations, style matching, unfamiliar schemas, and tasks where a few representative gold examples exist.
5. **Do not use:** do not add examples just because a task is difficult. When the problem is missing factual evidence, retrieval is the appropriate control. Bad or contradictory examples can define the wrong target.
6. **Strengths/failures:** examples communicate tacit format better than long prose; failures include example overfitting, class imbalance, spurious imitation, ordering effects, and increased context size.
7. **Cost:** still one main generation, but repeated examples increase input tokens and potentially latency.
8. **Model recency:** modern strong models may need fewer demonstrations; the effect must be retested after model changes. Current OpenAI reasoning guidance likewise recommends trying zero-shot before adding examples. [S031]
9. **Original workflow:** `spec → zero-shot baseline → identify repeated formatting/label error → add 2–5 representative examples → permute/order-test examples`.
10. **Verification:** compare zero-shot and few-shot on a locked holdout; then permute examples and replace selected examples to measure stability.
11. **Primary sources:** [S036], [S037], [S038]. Direct links: https://aclanthology.org/2024.findings-acl.884/ ; https://aclanthology.org/2024.findings-emnlp.438/ ; https://aclanthology.org/2025.findings-emnlp.1353/
12. **Unresolved:** there is no model-independent “best number” or universal selection rule. Anthropic's current recommendation to use several diverse/relevant examples is provider guidance rather than a universal experimental law. [S033]

## Role, context, task, format, constraints, and instruction/data separation — foundational prompting
1. **Problem:** omitted assumptions produce an intent–output gap.
2. **Mechanism:** explicit contextual variables reduce the set of plausible interpretations. Week 5's five-part model is `role, context, task, format, constraints`; it separately recommends delimiters/XML-like sections for supplied material. [C5 pp. 34–43]
3. **Evidence:** broad prompt-sensitivity work establishes that wording and formatting can affect outcomes, but does not prove each five-part component independently adds value on every task. [S024]–[S026]
4. **Use when:** the audience, organization-specific convention, output contract, prohibited content, or distinction between instructions and supplied data matters.
5. **Avoid:** ritualistically filling all five fields. A role such as “you are an expert” is weak unless it specifies a useful perspective/audience.
6. **Strengths/failures:** explicit structure is cheap and debuggable; overlong prompts can introduce conflicts or bury important requirements.
7. **Cost:** usually small relative to multi-sample techniques.
8. **Model recency:** current OpenAI reasoning guidance still recommends clear, direct prompts and delimiters, supporting these habits even where elaborate reasoning prompts are unnecessary. [S031]
9. **Example:** `Task: extract decisions. Evidence: <transcript>…</transcript>. Output: JSON array. Constraint: include a decision only when directly supported by the transcript.`
10. **Verify:** ablate individual components and score against the same task specification; run paraphrases.
11. **Sources:** [S024]–[S026], [S031], [S033]; Week 5 pp. 34–43.
12. **Unresolved:** claims that one delimiter syntax is intrinsically superior across models are unsupported. Anthropic recommends XML-style tags for Claude, but this is provider-specific advice. [S033]

## Specification-first / acceptance-criteria prompting — foundational engineering pattern
1. **Problem:** subjective “good output” judgments make prompt iteration untestable.
2. **Mechanism:** requirements are written before generation and reused as an evaluation contract.
3. **Evidence:** the course treats this as its most transferable practice; direct randomized evidence comparing “specification-first” as a named technique with alternatives is sparse. [C5 pp. 44–45, 51, 53]
4. **Use:** reusable prompts, coding, extraction, production content, research synthesis, and any task with objective acceptance criteria.
5. **Avoid/misapplication:** do not turn intrinsically subjective goals into false binary precision; some criteria require graded or human assessment.
6. **Strengths/failures:** makes errors classifiable and evaluations reproducible; a wrong specification merely makes the wrong outcome reproducible.
7. **Cost:** low design-time overhead, often reducing later trial-and-error.
8. **Recency:** largely model-agnostic because it defines intent rather than exploiting a model quirk.
9. **Example:** before generating a migration plan, define supported version range, zero-downtime requirement, rollback criterion, prohibited schema changes, and required validation commands.
10. **Verify:** locked checklist, edge cases, deterministic tests where possible, and human review of whether the specification itself reflects the real objective.
11. **Sources:** course [C5]; related robustness evidence [S026].
12. **Status:** **engineering recommendation**, not a universal experimentally proved prompting method.

## Structured output, JSON Schema, and grammar/constrained decoding — output-control layer
1. **Problem:** free text can violate machine-consumed syntax.
2. **Mechanism:** prompt-level templates ask for structure; schema- or grammar-constrained decoding restricts allowed token sequences.
3. **Evidence:** current OpenAI Structured Outputs documentation distinguishes schema enforcement from ordinary JSON mode; grammar-constrained decoding research addresses efficient syntactic enforcement. [S032], [S039]
4. **Use:** function arguments, extraction records, pipeline contracts, machine parsing.
5. **Do not use as:** a factual correctness control. `{"doi":"invented"}` can be perfectly schema-valid.
6. **Strengths/failures:** greatly improves syntactic interoperability; cannot guarantee semantic validity, completeness, authorization, or truth.
7. **Cost:** schema definition and validation; constrained decoders may add implementation/inference complexity.
8. **Recency:** prefer native provider schema/function-calling facilities over prompt-only “return JSON” where available.
9. **Example:** constrain fields `claim`, `source_id`, `support_span`, `confidence`; externally reject unknown source IDs.
10. **Verify:** parser/schema success **and separately** semantic accuracy, source support, business invariants, and adversarial cases.
11. **Sources:** [S032], [S039]. Direct links: https://platform.openai.com/docs/guides/structured-outputs ; https://proceedings.mlr.press/v306/hua26b.html
12. **Unresolved:** guarantees differ across providers and schema subsets; re-check dated provider documentation.

## Chain-of-thought and explicit reasoning scaffolds — reasoning prompting
1. **Problem:** direct answer generation can fail on multi-step reasoning.
2. **Mechanism:** classic CoT elicits intermediate natural-language steps before the final answer.
3. **Evidence:** Wei et al. showed strong gains from CoT demonstrations on sufficiently large 2022-era models and arithmetic/symbolic/commonsense benchmarks. That is foundational evidence, not proof for every modern model. [S001] Modern reasoning-model results are mixed: OpenAI's current guidance says explicit “think step by step” prompting is often unnecessary and may hurt its reasoning models; a 2024 SE preprint similarly found classic prompting additions often added little or harmed o1-mini. [S005], [S031]
4. **Use:** non-native-reasoning models on decomposable tasks where intermediate work empirically improves the metric.
5. **Avoid:** do not require visible CoT from models designed to reason internally; do not treat fluent reasoning text as proof.
6. **Strengths/failures:** can improve reasoning and audit intermediate structure, but CoT may be unfaithful to the actual causal computation and increases tokens.
7. **Cost:** longer outputs; potentially substantial with long reasoning traces.
8. **Recency:** select by model family. For current OpenAI reasoning models, specify goal, constraints, and final deliverable rather than forcing step-by-step prose. [S031]
9. **Example:** for a non-reasoning model, ask it to derive constraints and verify each before final selection; for a reasoning model, request only final answer plus concise supporting evidence.
10. **Verify:** direct baseline versus reasoning scaffold on hidden tasks; separately score final correctness and any claimed rationale faithfulness.
11. **Sources:** [S001], [S005], [S031].
12. **Unresolved:** model-internal reasoning and visible explanation should not be conflated.

## Step-back prompting — abstraction-first reasoning
1. **Problem:** a model applies the wrong local strategy because it fails to identify the governing principle.
2. **Mechanism:** first ask a more abstract/general question, then solve the concrete problem using the resulting principle.
3. **Evidence:** Zheng et al. reported improvements on several knowledge/reasoning benchmarks with PaLM-2L, GPT-4, and Llama-2-70B; reported gains included 7 points on MMLU physics, 11 on chemistry, 27 on TimeQA, and 7 on MuSiQue in the original experimental settings. This is narrower, older-generation evidence. [S015]
4. **Use:** systematic conceptual mistakes, transfer from general rules, domain principle identification.
5. **Avoid:** trivial transformations or missing-evidence questions.
6. **Failure:** abstract principles can themselves be wrong and anchor subsequent reasoning.
7. **Cost:** an additional reasoning stage.
8. **Recency:** modern reasoning models may already perform abstraction internally; ablate before retaining.
9. **Example:** before reviewing an API migration, ask “what compatibility obligations must a safe public API migration preserve?” then apply the resulting checklist.
10. **Verify:** direct versus step-back on hidden cases; inspect whether the abstract step is correct and causally useful.
11. **Source:** [S015] https://arxiv.org/abs/2310.06117
12. **Status:** promising but not universally necessary.

## Least-to-most, Plan-and-Solve, and explicit task decomposition — decomposition family
1. **Problem:** long compositional tasks produce omitted subproblems or arithmetic/logical mistakes.
2. **Mechanism:** least-to-most solves simpler subproblems sequentially; Plan-and-Solve first creates a plan then executes it.
3. **Evidence:** Least-to-Most achieved ≥99% on the SCAN length-generalization setup using code-davinci-002 with 14 exemplars versus 16% for a CoT baseline in the reported condition—an unusually large but narrow result. Plan-and-Solve improved zero-shot CoT across ten older-model reasoning datasets. [S003], [S014]
4. **Use:** compositional symbolic tasks, planning, multi-part analysis, migrations.
5. **Avoid:** when subproblems are strongly coupled and premature decomposition destroys important global context.
6. **Strengths/failures:** localizes errors; early wrong decomposition propagates downstream.
7. **Cost:** extra tokens/stages, sometimes multiple model calls.
8. **Recency:** retain as an experimentally testable workflow, not a default instruction.
9. **Example:** `inventory dependencies → identify breaking changes → order migration steps → execute/test each`.
10. **Verify:** compare completion rate, omitted requirements, and downstream repair cost against direct baseline.
11. **Sources:** [S003], [S014]. Direct: https://openreview.net/forum?id=WZH7099tgfM ; https://aclanthology.org/2023.acl-long.147/
12. **Unresolved:** decomposition granularity is task dependent.

## Tree of Thoughts, Graph of Thoughts, and explicit alternative-plan search — search-style reasoning
1. **Problem:** a single greedy reasoning trajectory commits too early.
2. **Mechanism:** generate several candidate states/plans, evaluate them, and search/merge/prune.
3. **Evidence:** Tree of Thoughts reported 74% success on Game of 24 with GPT-4 versus 4% for CoT in the paper's setup, but the task is unusually search-like. Graph of Thoughts generalized the representation and reported improvements including a large sorting result; evidence remains benchmark-specific. [S004], [S016]
4. **Use:** puzzles, combinatorial planning, designs with multiple plausible alternatives.
5. **Avoid:** routine tasks, low-stakes prose, or situations where candidate evaluation is no more reliable than candidate generation.
6. **Failure:** expensive search can multiply correlated mistakes; an unreliable evaluator can select confidently wrong branches.
7. **Cost:** high—multiple generations and evaluations.
8. **Recency:** increasingly capable reasoning models reduce the case for manually constructing a tree unless evaluation shows an advantage.
9. **Example:** generate three database migration strategies, score each on downtime/rollback/complexity, expand only viable candidates.
10. **Verify:** hold generation budget constant when comparing with best-of-N or direct reasoning.
11. **Sources:** [S004], [S016].
12. **Engineering judgment:** reserve for tasks whose search structure justifies the cost.

## Generated knowledge and analogical reasoning — auxiliary-context generation
1. **Problem:** the model needs relevant background or a reusable solution pattern before solving.
2. **Mechanism:** generated-knowledge prompting first elicits useful facts; analogical prompting generates analogous solved problems and reuses their strategies.
3. **Evidence:** Generated Knowledge Prompting improved commonsense reasoning in ACL 2022 experiments. Analogical prompting later reported improvements over zero-shot and manual few-shot CoT on GSM8K, MATH, Codeforces, and BIG-Bench tasks; Thought Propagation reported gains on shortest-path reasoning, creative writing preference, and agent planning. [S017], [S069], [S070]
4. **Use:** pattern transfer where relevant analogues are likely present in model knowledge.
5. **Avoid:** source-sensitive research, where self-generated “knowledge” is not evidence.
6. **Failure:** invented background can become an authoritative-looking anchor.
7. **Cost:** extra generation context.
8. **Recency:** promising but not a substitute for retrieval.
9. **Example:** for a novel algorithmic optimization, generate two structurally similar known problems, then explicitly identify which aspects transfer and which do not.
10. **Verify:** direct baseline, retrieved-example baseline, and generated-analogy condition.
11. **Sources:** [S017], [S069], [S070].
12. **Unresolved:** how much gains derive from additional inference compute rather than analogy specifically remains difficult to isolate.

## Self-correction, Self-Refine, critique-and-revise — iterative refinement
1. **Problem:** first-pass output has detectable deficiencies.
2. **Mechanism:** generate → critique against explicit criteria → revise.
3. **Evidence:** Self-Refine reported roughly 20% average absolute improvement across task-specific metrics on seven tasks with GPT-3.5/GPT-4. Contrary evidence is substantial: Huang et al. found intrinsic self-correction in reasoning often failed or degraded answers; ACL 2024 studies found critique quality depends on model/task and that self-refinement can amplify prior biases. External/strong verifiers are more reliable than weak same-model feedback in several setups. [S008], [S010]–[S013]
4. **Use:** quality criteria are explicit and critique is independently checkable.
5. **Avoid:** “review your answer and improve it” without evidence, tests, or criteria.
6. **Failure:** sycophantic approval; correction of a correct answer into an incorrect one.
7. **Cost:** normally 2–3 model stages.
8. **Recency:** prefer execution/tests/retrieval or a stronger independent verifier when available.
9. **Example:** generate code → run tests/linter → feed concrete failures to revision step.
10. **Verify:** measure transitions `wrong→right`, `right→wrong`, unchanged; net accuracy alone hides regression.
11. **Sources:** [S008], [S010]–[S013].
12. **Conclusion:** **mixed evidence; never a stand-alone correctness guarantee.**

## Chain-of-Verification and evidence-grounded checking — verification workflow
1. **Problem:** an answer contains unsupported factual claims.
2. **Mechanism:** draft → identify claims/verification questions → answer those questions independently → revise final answer.
3. **Evidence:** the original CoVe preprint reduced hallucinations on list QA, MultiSpanQA, and long-form generation in its evaluations. It remains non-peer-reviewed and is not equivalent to checking external primary sources. [S009]
4. **Use:** factual drafts where claim decomposition helps reveal what must be checked.
5. **Avoid:** do not call self-generated verification “source verification.”
6. **Failure:** correlated model knowledge can reproduce the original mistake.
7. **Cost:** several inference stages.
8. **Recency:** pair with retrieval/browsing or authoritative databases for meaningful factual verification.
9. **Example:** extract every bibliography claim → resolve title/DOI in scholarly source → mark verified/unverified → regenerate.
10. **Verify:** compare supported-claim precision and citation correctness to draft baseline.
11. **Source:** [S009] https://arxiv.org/abs/2309.11495
12. **Engineering recommendation:** external verification outranks model-only CoVe whenever suitable evidence is available.

## Self-consistency / sampled majority vote — inference aggregation
1. **Problem:** one reasoning trajectory may fail stochastically.
2. **Mechanism:** sample several reasoning paths and aggregate the final answers.
3. **Evidence:** ICLR 2023 reported gains over greedy CoT of 17.9 percentage points on GSM8K, 11.0 on SVAMP, 12.2 on AQuA, 6.4 on StrategyQA, and 3.9 on ARC-Challenge in the paper's model/task conditions. [S002]
4. **Use:** tasks with an aggregatable answer and genuinely diverse trajectories.
5. **Avoid:** factual questions where all samples may share the same misconception; open-ended tasks without a meaningful vote.
6. **Failure:** **consistent does not mean correct**, exactly as Week 6 warns on hallucination detection. [C6 p.34]
7. **Cost:** approximately N generations plus aggregation; often one of the most expensive simple strategies.
8. **Recency:** benchmark on the target reasoning model; internal test-time compute may already provide a related benefit.
9. **Example:** sample five independently initialized solutions, canonicalize numeric answers, select majority, then externally verify.
10. **Verify:** accuracy-versus-N curve, disagreement rate, and marginal cost per additional correct task.
11. **Source:** [S002].
12. **Unresolved:** vote gains depend on error diversity; highly correlated errors weaken the ensemble.

## Independent LLM judge / evaluator prompt — evaluation technique
1. **Problem:** human review does not scale to every output.
2. **Mechanism:** a separate model call scores outputs against a fixed rubric, optionally pairwise.
3. **Evidence:** MT-Bench/Chatbot Arena found GPT-4 judgments agreed with humans above 80% on non-tie comparisons while documenting position, verbosity, and self-enhancement biases. Subsequent studies find bias magnitude highly task- and judge-dependent; a 2025 RAG study found no significant self-preference in its specific setting. [S027]–[S030]
4. **Use:** subjective qualities without a deterministic metric, after calibrating on human labels.
5. **Avoid:** do not use a same-context same-model judge as independent proof of truth.
6. **Failure:** position, verbosity, anchoring, self-preference, shared blind spots.
7. **Cost:** one or more extra calls per evaluated item.
8. **Recency:** revalidate after changing judge model/version.
9. **Example:** blind A/B outputs, randomize order, score criteria independently, repeat swapped order.
10. **Verify:** agreement/confusion matrix against human gold; order-swap consistency; deliberately weak controls.
11. **Sources:** [S027]–[S030].
12. **Conclusion:** scalable proxy, not authority.

## Retrieval-Augmented Generation — grounding/system pattern
1. **Problem:** parametric memory is missing, stale, private, or unverifiable.
2. **Mechanism:** retrieve external passages and condition generation on them.
3. **Evidence:** the original RAG work showed gains on open-domain QA and more factual/specific generation compared with its parametric baseline. Later work shows retrieval does not guarantee faithful use: models can prefer an internally generated incorrect claim over correct retrieved evidence under conflict. [S023], [S045]
4. **Use:** changing/private/domain-specific facts and provenance-sensitive answers.
5. **Avoid:** poor retrieval, strongly interdependent whole-document tasks, or treating retrieval score as truth.
6. **Failures:** retrieval miss, bad chunking, stale source, source conflict, unsupported synthesis, indirect injection.
7. **Cost:** indexing, retrieval, reranking, context tokens, citations.
8. **Recency:** long-context and RAG are alternatives/complements; neither should be invoked automatically.
9. **Example:** retrieve policy sections → answer only supported claims → attach source IDs → verifier resolves each claim.
10. **Verify:** retrieval recall, answer correctness, claim support, citation entailment, and no-evidence abstention.
11. **Sources:** [S023], [S045], [S057].
12. **Conclusion:** grounding mechanism, not a hallucination eliminator.

## ReAct / reason–act–observe — agent workflow
1. **Problem:** tasks require external interaction rather than pure text reasoning.
2. **Mechanism:** interleave reasoning/planning with a tool action and observation.
3. **Evidence:** ReAct evaluated knowledge tasks and interactive ALFWorld/WebShop environments; the original work reported substantial success gains in those environments over the chosen imitation/RL baselines. [S021]
4. **Use:** search, browsing, repositories, databases, APIs.
5. **Avoid:** no need for an agent loop when one deterministic call suffices.
6. **Failures:** bad tool choice, invalid arguments, ignoring failure status, loops, acting on untrusted tool content.
7. **Cost:** multiple model and tool calls with accumulated latency.
8. **Recency:** modern tool-calling APIs often encode action structure natively; evaluate the agent system rather than assuming the original textual ReAct prompt is optimal.
9. **Example:** inspect repository → run targeted test → observe error → edit candidate → rerun test.
10. **Verify:** task completion, tool-call validity, unnecessary calls, failure recovery, authorization compliance.
11. **Source:** [S021].
12. **Security caveat:** tool observations are data, not automatically trusted instructions.

## Program-Aided Language Models / deterministic computation — tool-augmented reasoning
1. **Problem:** LLMs are weak at exact arithmetic/symbolic execution compared with deterministic tools.
2. **Mechanism:** model writes a program or structured computation, interpreter executes it.
3. **Evidence:** PAL used Codex plus a Python interpreter across 13 math/symbolic/algorithmic tasks and reported a 15-point GSM8K gain over a PaLM+CoT comparison in the original work. [S022]
4. **Use:** arithmetic, data transformation, validation, code execution.
5. **Avoid:** untrusted code without sandboxing; problems where code specification is itself the main uncertainty.
6. **Failures:** correct execution of wrong code, sandbox escape risk, wrong input parsing.
7. **Cost:** tool invocation plus environment management.
8. **Recency:** the underlying principle remains strong: delegate deterministic computation to deterministic systems.
9. **Example:** model derives a formula, Python computes it, invariants check the result.
10. **Verify:** tests, deterministic reruns, boundary cases.
11. **Source:** [S022].
12. **Engineering recommendation:** prefer verifiable computation over natural-language arithmetic where practical.

## Prompt chaining, staged workflows, and multi-agent review — compound workflow family
1. **Problem:** one monolithic prompt mixes planning, generation, checking, and formatting.
2. **Mechanism:** separate tasks into stages and hand explicit artifacts between them; multi-agent variants assign stages to different model instances/personas.
3. **Evidence:** individual staged patterns such as ReAct, PAL, CoVe, and decomposition have empirical support, but “more agents” is not established as a universal improvement. Multi-agent judging can even amplify position/verbosity/bandwagon effects. [S009], [S021], [S022], [S030]
4. **Use:** stages have genuinely different information, tools, or verification roles.
5. **Avoid:** cloning the same model with the same evidence and calling the outputs independent.
6. **Failures:** correlated error, communication loss, escalating token cost, diffusion of responsibility.
7. **Cost:** linear or worse in stages/agents.
8. **Recency:** independent tools/evidence usually create more meaningful independence than persona labels.
9. **Example:** researcher retrieves sources → writer synthesizes → verifier checks claim-source links.
10. **Verify:** ablate each stage/agent; measure incremental value.
11. **Sources:** above.
12. **Conclusion:** decomposition can help; multi-agent count itself is not evidence of reliability.

## Automatic Prompt Engineering — search/optimization framework
1. **Problem:** manually finding useful instructions is costly and biased.
2. **Mechanism:** an LLM proposes candidate instructions; candidates are evaluated on development examples and selected.
3. **Evidence:** the APE ICLR 2023 work reported automated prompts matching or exceeding human-written instructions on most of its 24 tasks. Public versions have reported slightly different summary counts, so claims should be tied to the exact paper version rather than repeated without qualification. [S019]
4. **Use:** repeated tasks with representative labeled development data.
5. **Avoid:** tiny evaluation sets or tasks where optimizing a proxy invites overfitting.
6. **Failures:** prompt overfitting, model-version specificity, multiple-comparison bias.
7. **Cost:** potentially many candidate generations/evaluations.
8. **Recency:** optimization should be rerun or at least regression-tested after model changes.
9. **Example:** propose 30 classification instructions → evaluate on development set → select top few → one-time evaluation on untouched holdout.
10. **Verify:** locked holdout, confidence intervals, and model-version regression.
11. **Source:** [S019] https://openreview.net/forum?id=92gvk82DE-
12. **Unresolved:** search budget makes naive significance tests optimistic unless selection is accounted for.

## DSPy / prompt-program optimization — optimization framework
1. **Problem:** compound LM pipelines contain many interdependent instructions, demonstrations, and model calls.
2. **Mechanism:** declare modules/signatures, then compile/optimize prompts or demonstrations against a metric and dataset.
3. **Evidence:** the ICLR 2024 DSPy paper demonstrated optimized pipelines on mathematical and multi-hop QA case studies, outperforming the tested out-of-box/few-shot baselines. This supports programmatic optimization, not a claim that DSPy is best for arbitrary applications. [S020]
4. **Use:** repeated workflows with a measurable objective and enough representative examples.
5. **Avoid:** one-off prompts, poor metrics, leaking holdouts into optimization.
6. **Failures:** metric gaming, optimizer overfit, opaque prompt changes, portability problems.
7. **Cost:** substantial development-time inference; possible runtime savings if optimization finds simpler programs.
8. **Recency:** pin model/version and rerun regression tests.
9. **Example:** optimize a retrieve→answer→cite pipeline for answer exactness plus claim-source support.
10. **Verify:** optimizer development split versus untouched test split; compare cost per correct task.
11. **Source:** [S020].
12. **Conclusion:** powerful when treated like model/program optimization, not “magic prompt improvement.”
