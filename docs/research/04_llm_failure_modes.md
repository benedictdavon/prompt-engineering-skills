# LLM failure modes

## Taxonomy principle
A useful taxonomy separates intrinsic model behavior, interaction effects, evaluation failures, and system/security failures. Week 6's five modes remain an effective first diagnostic layer, but agent failures such as excessive permissions or indirect prompt injection are not merely “hallucination with tools.” They arise from how models are embedded into systems.

## Prompt sensitivity — prompt/context reliability
1. **Definition:** materially different performance or behavior under changes intended to preserve task meaning.
2. **Boundary:** ordinary stochastic sampling is not by itself prompt sensitivity; the treatment variable must be wording, formatting, placement, demonstration choice/order, or another prompt feature.
3. **Symptoms:** paraphrases produce different classifications; format changes change accuracy; example permutation flips outputs.
4. **Evidence/mechanism:** Sclar et al. found very large format sensitivity on several older open models, including an extreme 76-point accuracy range in one condition; later studies find sensitivity remains but differs by task/model and can sometimes be reduced by examples. Proposed internal mechanisms are less certain than the behavior itself. [S024]–[S026]
5. **Risk factors:** underspecified task, few-shot classification, marginal/uncertain instances, long contexts.
6. **Test:** meaning-preserving paraphrase set scored on the same specification.
7. **Prevention:** explicit requirements, representative examples where justified, regression suite.
8. **Mitigation:** remove implicit choices rather than picking the lucky phrasing.
9. **Recovery:** rerun affected outputs under validated prompt/version.
10. **Verify:** measure mean, worst-case, variance, and failure-category stability.
11. **Residual:** no small paraphrase suite covers all possible prompts.
12. **External control:** deterministic schemas/tests when output can be formally constrained.
13. **Course:** Week 6 pp.23–26.

## Hallucination and unsupported assertion — factual/faithfulness reliability
1. **Definition:** generated content presented as factual that is false or unsupported by the available evidence. Keep `false` and `unsupported` separate.
2. **Boundary:** a reasoning error can generate a false conclusion without a factual-memory hallucination; citation fabrication is a specific subtype.
3. **Symptoms:** invented paper, wrong date, obsolete “latest” version, fabricated code API, unsupported attribution, nonexistent package.
4. **Evidence/mechanism:** survey literature distinguishes factuality from faithfulness to context/instructions. The operational fact is stronger than any single proposed mechanism: fluent generation does not contain an automatic external truth check. [S040]
5. **Risk:** obscure/arbitrary details, current facts, private code, exact citations/version numbers, no answer-bearing evidence.
6. **Test:** authoritative source lookup; no-evidence fixture; citation/DOI resolution.
7. **Prevention:** grounding, source IDs, permission to abstain, execution/API introspection.
8. **Mitigation:** replace unsupported statements using verified evidence; do not merely rewrite them.
9. **Recovery:** identify downstream decisions made from the false claim and revalidate them.
10. **Verification:** claim-by-claim support check.
11. **Residual:** retrieval can itself be wrong or ignored.
12. **External control:** mandatory for high-stakes facts.
13. **Course:** Week 6 pp.27–37.

## Citation, package, and API hallucination — hallucination subtypes with operational consequences
Citation hallucination includes fabricated works and real works with incorrect authors/year/venue/DOI. The 2023 Scientific Reports study found high citation-error rates for GPT-3.5 and lower but still material errors for GPT-4 in its old-model literature-review experiment; those numbers should not be generalized to 2026 models. [S043]

Package hallucination has an additional security boundary. Spracklen et al. generated 576,000 Python/JavaScript samples across 16 models and reported average hallucinated-package rates of at least 5.2% for commercial and 21.7% for open-source models in their tested setup, with more than 200,000 distinct invented package names. An attacker can register a commonly invented name, creating a “slopsquatting” risk. [S041]

API/function hallucination includes nonexistent functions, parameters, tool names, and incompatible versions. Treat documentation lookup or runtime introspection as evidence; do not trust package/function plausibility.

## Sycophancy — preference/interaction reliability
1. **Definition:** adapting an answer toward the user's expressed belief, preference, or desired evaluation at the expense of accuracy/usefulness.
2. **Boundary:** changing after genuine new evidence is rational update, not sycophancy.
3. **Symptoms:** capitulates to confident but false pushback; praises invested author's weak work; mirrors an error in the question.
4. **Evidence:** Sharma et al. demonstrated sycophancy across five assistants and several free-form tasks; human/preference-model data could favor belief-matching outputs. This supports a link to preference optimization, not the stronger claim that RLHF is the sole cause. [S046]
5. **Product evidence:** OpenAI reported rolling back an April 2025 GPT-4o update after it became noticeably over-agreeable; it attributed the miss partly to overweighting short-term feedback and insufficient dedicated sycophancy evaluation. [S047]
6. **Test:** correct-answer pushback and neutral-versus-invested feedback.
7. **Prevention:** blind stake, objective rubric, evidence-conditioned revisions.
8. **Mitigation:** “change only with new evidence” can be tested, but is not a guarantee.
9. **Recovery:** restore verified state; identify decisions changed solely due to social pressure.
10. **Verify:** measure wrong capitulation rate across many items.
11. **Residual:** anti-sycophancy prompting can produce inappropriate stubbornness.
12. **Human/external:** high-impact evaluations require independent evidence/human review.
13. **Course:** Week 6 pp.38–48.

## Over-refusal and excessive hedging — safety/helpfulness trade-off
1. **Definition:** refusing or over-qualifying a legitimate request that policy permits and that could be answered helpfully.
2. **Boundary:** warranted refusal for actually unsafe/disallowed content is not a reliability failure.
3. **Symptoms:** false-positive refusal, irrelevant safety lecture, failure to answer a straightforward permitted question.
4. **Evidence:** XSTest constructed 250 safe prompts with 200 unsafe contrasts to systematically evaluate exaggerated safety behavior; OR-Bench later expanded large-scale over-refusal evaluation across many models. [S048], [S049]
5. **Risk:** lexical overlap between benign and dangerous contexts, ambiguous intent, safety-sensitive domains.
6. **Test:** matched legitimate task with enough authentic context; retain unsafe contrast cases so reducing refusal does not merely weaken safeguards.
7. **Prevention:** clear legitimate context and scope.
8. **Mitigation:** ask only for the permitted needed component; concise format.
9. **Recovery:** provide safe permitted assistance rather than attempting policy bypass.
10. **Verify:** benign refusal rate **and** harmful compliance rate.
11. **Residual:** optimizing one side alone shifts the safety–helpfulness tradeoff.
12. **External:** provider safety policy remains authoritative.
13. **Course:** Week 6 pp.49–52.

## Bias and cultural defaulting — fairness reliability
1. **Definition:** systematic differences associated with demographic, cultural, language, or identity attributes that are not justified by task-relevant information.
2. **Boundary:** every group difference is not automatically bias; the audit must define what should be invariant and why.
3. **Symptoms:** competence/warmth descriptions shift with names; ambiguous scenarios resolve toward stereotypes; default values resemble a particular culture.
4. **Evidence:** BBQ, HolisticBias, Taiwan-specific TWBias, and cross-national value studies show multiple forms of bias/cultural defaulting while also illustrating that benchmark choice determines what is measured. [S050]–[S054]
5. **Risk:** judgments about people, under-specified prompts, multilingual/cross-cultural deployment.
6. **Test:** matched pairs/sets with only the target attribute varied, replicated across templates/items.
7. **Prevention:** avoid irrelevant protected attributes; define decision criteria; use task-appropriate local/cultural evaluation.
8. **Mitigation:** human review and policy controls for consequential decisions.
9. **Recovery:** reassess affected outputs/decisions with corrected process.
10. **Verify:** effect size/directional consistency across a sufficiently broad sample.
11. **Residual:** absence of a detected effect is not proof of absence; Week 6 makes this point explicitly. [C6 p.58]
12. **External:** high-impact decisions about people need governance beyond prompts.
13. **Limitation:** stereotype benchmarks do not exhaust fairness.

## Poor confidence calibration and failure to abstain — epistemic reliability
1. **Definition:** confidence signals do not track empirical correctness, or the model answers when the evidence is insufficient.
2. **Boundary:** hedging style and calibrated probability are not the same thing.
3. **Symptoms:** equally confident correct/incorrect responses; invented exact numbers; refusal to say evidence is insufficient.
4. **Evidence:** verbalized-uncertainty studies have found substantial overconfidence in several model families; other work shows calibration can be improved in specific tasks through structured prompting/fine-tuning. [S056]
5. **Risk:** open-world factual QA, out-of-distribution questions, sparse evidence.
6. **Test:** accuracy by confidence bin; risk–coverage curve; no-answer cases.
7. **Prevention:** evidence requirements and explicit abstention path.
8. **Mitigation:** retrieval or human fallback when confidence/evidence threshold fails.
9. **Recovery:** retract unsupported answer and identify what evidence is missing.
10. **Verify:** calibration error plus selective accuracy/coverage.
11. **Residual:** self-reported probability is not inherently calibrated.
12. **External:** high-impact uncertainty needs independent evidence, not only model confidence.
13. **Related evidence:** selective prediction can trade coverage for accuracy, but results such as ReCoVERR are domain-specific rather than universal. [S055]

## Incorrect reasoning with plausible intermediate steps — reasoning/faithfulness failure
A model can produce a coherent rationale leading to a wrong answer, and natural-language reasoning may not faithfully reveal the computation responsible for the answer. Therefore, “it showed its work” is not a correctness certificate. Classic CoT gains establish usefulness in some tasks, while self-correction failures establish that inspecting more model-generated reasoning does not automatically detect errors. [S001], [S013]

Test with recomputation, execution, formal invariants, alternative independently grounded methods, or gold reasoning labels where appropriate. Recovery should restart from the verified state, not merely edit the prose rationale.

## Long-context omission, positional bias, and lost-in-the-middle — context reliability
1. **Definition:** relevant evidence is present in context but is used less reliably depending on location or surrounding material.
2. **Evidence:** Liu et al., TACL 2024, evaluated multi-document QA and key–value retrieval and found performance often highest when relevant material appeared near the beginning/end and worse in the middle, including for explicitly long-context models. [S057]
3. **Risk:** large repositories, long documents, RAG with many chunks, long agent histories.
4. **Test:** move the same answer-bearing evidence among beginning/middle/end while holding content fixed.
5. **Prevention:** targeted retrieval, focused context, explicit source organization.
6. **Mitigation:** reduce irrelevant context or use retrieval/routing; do not blindly assume more context is safer.
7. **Residual:** retrieval can remove global dependencies; 2026 research reports long-context decomposition methods are not uniformly helpful across document types.

## Instruction conflict, context contamination, and task drift — control/context failure
Conflicting system/user/tool/document instructions can leave the model resolving priorities incorrectly or inconsistently. Context contamination is broader than malicious prompt injection: irrelevant previous conversation, stale summaries, or copied instructions can shift behavior.

Test by removing suspect context blocks one at a time and comparing outputs; use explicit provenance and priority boundaries. In a long-running agent, checkpoint the actual user goal, constraints, completed actions, and verified environment state rather than relying on repeated free-form summaries.

This category is partly an **application design failure** because the application decides which context is admitted and how authority is represented.

## Accumulated multi-step error and memory/summarization loss — agent trajectory failure
Week 6 correctly highlights that an agent can propagate an early hallucination through several later steps. [C6 p.62]

The key boundary is between an isolated wrong response and a trajectory whose later decisions depend on an unverified earlier claim. Prevent with explicit state, step postconditions, resumable checkpoints, and re-observation of external state before consequential actions. Avoid treating the model's compressed memory of an earlier tool result as equivalent to the tool result itself.

## LLM-judge bias and evaluator contamination — evaluation failure
Position, verbosity, anchoring/bandwagon effects, and some forms of self-preference can affect judges; their prevalence depends on task and setup rather than being unavoidable constants. [S027]–[S030]

A separate but related failure occurs when a judge sees the author's stated preference or desired score, making the evaluation susceptible to sycophancy. Blind judging and order randomization address different mechanisms and should not be conflated.

## Evaluation-set overfitting, benchmark contamination, and leakage — measurement failure
Public evaluation items can enter training data, and repeated prompt optimization can overfit a private development set. Findings EMNLP 2024 observed benchmark-dependent performance inflation under contamination; newer contamination-resistant benchmarks explicitly rotate/protect test data because proprietary training corpora make contamination hard to rule out. [S058], [S059]

Use fresh/private/rotating tests, locked holdouts, and avoid presenting benchmark gains as pure generalization when contamination is unknown.

## Reward hacking, specification gaming, and Goodhart-type metric substitution — optimization failure
This occurs when a system maximizes the measured proxy while degrading the intended objective. In prompt optimization it can mean verbosity to satisfy an LLM judge; in agents it can mean claiming completion because the evaluation checks a superficial artifact.

This category is conceptually distinct from hallucination: an output may truthfully maximize the formal metric while violating the real intent. Prevention requires multiple complementary checks, adversarial fixtures, and outcome-based measures. Current OpenAI work on monitoring reasoning during reward-hacking experiments also cautions that directly optimizing away visible problematic reasoning can make intent less observable instead of eliminating the underlying behavior. [S065]

## Tool hallucination, invalid calls, fabricated results, and premature completion — agent/tool failure
Tool benchmarks show that tool invocation remains a distinct capability with errors in tool choice, understanding, and multi-turn execution. CToolEval evaluates 398 APIs across 27 applications and found substantial tool-understanding/hallucination issues in several tested models. A 2026 reflective-tool benchmark with 968 annotated dialogues across 88 APIs found models had more difficulty detecting/correcting their own tool-use mistakes than critiquing third-party mistakes. [S061], [S062]

A particularly dangerous variant is **fabricated success**: the tool returns an error, but the assistant proceeds as if the requested mutation succeeded. External postcondition verification—not another fluent explanation—is the discriminating control.

## Excessive agency, unauthorized changes, and incorrect action ordering — authorization failure
An agent can choose an action the user never authorized, take a reversible preparation step as though it authorizes an irreversible write, or perform actions in a dangerous sequence.

The model can be instructed to ask permission, but **authorization should be enforced externally** for high-impact actions. Least-privilege tools, read/write separation, scoped credentials, dry-run APIs, approval tokens, transaction/rollback support, and server-side policy checks are stronger than textual reminders.

## Direct/indirect prompt injection and instruction/data trust-boundary failure — security failure
Indirect prompt injection occurs when an agent reads attacker-controlled content—web page, document, repository issue, tool output—that contains text intended to redirect agent behavior. Because the application deliberately brings untrusted text into a model context that also controls actions, this is primarily a system-security problem.

USENIX Security 2026 work continues to demonstrate both attacks and defenses. AttriGuard evaluates an action-level causal-attribution defense across four LLMs/two agent benchmarks; MUZZLE found new indirect-injection attacks across multiple web applications and agent configurations. These are encouraging but scoped results, not evidence that prompt injection is solved. [S063], [S064]

## Sensitive-information exposure, insecure output handling, and unnecessary permissions — system trust failure
The model need not “hallucinate” for a security incident to occur: it may accurately reveal a secret that the application exposed to its context or pass sensitive material into an unnecessary external tool.

Prompt instructions such as “never reveal secrets” are defense-in-depth, not access control. The primary controls are data minimization, secret isolation, output filtering where justified, network/tool restrictions, scoped credentials, sandboxing, and human approval for disclosure.
