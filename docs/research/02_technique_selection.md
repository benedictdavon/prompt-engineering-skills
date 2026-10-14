# Technique selection

## Minimal-sufficient selection principle
The course's most defensible high-level policy is to begin with explicit intent and a zero-shot baseline, then add structure only in response to a diagnosed deficiency. Week 5 states this operationally; Week 6 adds “retest after changing model” and “keep verification in the loop.” [C5 p.51; C6 p.16]

This is an **engineering recommendation**, not a theorem. It is supported by evidence that technique efficacy varies across model families and versions and by current reasoning-model guidance favoring simple/direct prompts. [S005], [S006], [S031]

## Selection matrix
| Observable task condition | Start with | Add only if… | Prefer instead when… | Stopping rule |
|---|---|---|---|---|
| Clear one-off rewrite/summarization | explicit zero-shot task + constraints | format repeatedly drifts | few-shot if a distinctive house style matters | specification passes on representative samples |
| Classification/extraction | zero-shot + schema | label semantics or edge cases are misunderstood | few-shot representative examples | holdout error no longer justifies extra context |
| Strict machine output | native schema/constrained output | semantic errors remain | validators/business invariants | syntax passes **and** semantic checks pass |
| Complex reasoning, non-reasoning model | clear problem + decomposition/CoT experiment | direct baseline misses intermediate constraints | deterministic computation or tools where possible | added reasoning improves locked benchmark |
| Modern native reasoning model | concise goal, constraints, evidence, final format | provider/model eval shows an added scaffold helps | let model use native reasoning; avoid forced visible CoT | no measurable quality/cost benefit from added scaffold |
| Factual/current/private knowledge | retrieval or authoritative source access | retrieval misses or source conflicts | browsing/database/manual source verification | required claims are evidence-backed or model abstains |
| Arithmetic/data computation | explicit requirements | model must derive formula | code/interpreter | execution + invariants pass |
| Search/planning | direct plan | greedy plan quality is inadequate | alternative plans / ToT-like search | marginal quality gain is below latency/cost threshold |
| Quality revision | first draft + objective criteria | deterministic check reveals defects | targeted revision from external feedback | check passes; do not loop merely for “improvement” |
| Subjective evaluation at scale | rubric + calibrated judge | human review is infeasible | deterministic metrics where possible | judge agrees acceptably with blinded human sample |
| High-volume repeated prompt | simple candidate prompt | measured errors justify optimization | APE/DSPy/dataset optimization | untouched holdout and cost/task improve |
| Agent/tool workflow | least-privilege tools + explicit action contract | multi-stage interaction is required | deterministic workflow for fixed procedures | successful execution is externally confirmed |
| High-stakes external action | plan/draft only | relevant verification succeeds and authorization exists | human approval/external enforcement | never infer authorization from model confidence |

Current OpenAI provider guidance directly supports the distinction between traditional instruction-following models and reasoning models: its reasoning guidance recommends straightforward prompts and says explicit chain-of-thought instructions can be unnecessary or harmful, while encouraging zero-shot before few-shot. Treat this as dated provider-specific guidance accessed 2026-10-14, not as a cross-vendor law. [S031]

## Selection by failure diagnosis
`Wrong format` → first make the format/schema explicit; use representative examples if a subtle style/convention remains. Do **not** add CoT for a formatting defect.

`Wrong facts / missing current knowledge` → retrieve or provide evidence. More reasoning does not create missing information.

`Arithmetic/symbolic mistakes` → deterministic calculator/interpreter before elaborate prose reasoning.

`Missed subproblem` → decomposition or plan-first reasoning is plausible.

`First draft violates known criteria` → feed the violated criterion or test result to a revision step. Avoid generic “improve.”

`Different answer after harmless paraphrase` → run a sensitivity suite, remove implicit assumptions, stabilize examples/format; do not choose one lucky phrasing and stop.

`Evaluator praises everything` → blind author stake, use explicit rubric, include intentionally bad controls, compare against human labels; adding a more flattering “expert evaluator” role is not a fix.

`Tool result says failure but agent claims success` → reliability failure, not prompt style: require status/result checks and external postconditions.

## Positive and negative conditions by technique
| Method | Positive conditions | Negative conditions |
|---|---|---|
| Few-shot | stable target examples; output convention hard to describe | examples are noisy or unrepresentative; context budget constrained |
| Explicit CoT | non-reasoning model; demonstrably multi-step benchmark | native reasoning model; direct baseline already strong; visible rationale is mistaken for proof |
| Step-back | recurring wrong principle or framing | missing external facts |
| Decomposition | separable subproblems | strong cross-subproblem dependencies |
| ToT/alternatives | search over viable plans; evaluator meaningful | no reliable branch score; latency constrained |
| Self-correction | explicit actionable feedback | same model must discover unknown truth from itself |
| Self-consistency | discrete aggregatable result; diverse samples | shared systematic misconception |
| RAG | private/current/verifiable evidence | retrieval quality poor; whole-context relationship destroyed |
| ReAct | real external information/actions needed | task is deterministic and can be scripted |
| PAL/tools | exact computation | unsafe untrusted code execution |
| LLM judge | subjective criterion and human calibration set | deterministic validation exists and is cheaper/more reliable |
| APE/DSPy | repeated task + development data + metric | one-off task or no untouched holdout |

Evidence supporting these distinctions is heterogeneous: classic reasoning gains come from older benchmarks/models, self-correction has contradictory results, RAG can still fail to use correct evidence faithfully, and LLM judges exhibit known biases. [S001]–[S004], [S008]–[S013], [S023], [S027]–[S030], [S045]

## Task-type defaults
For **writing**, specify audience, purpose, substantive requirements, and length/style only where they matter. Few-shot is justified for a distinctive voice/template. Iterative critique should use explicit criteria rather than generic self-improvement.

For **coding**, provide repository/runtime constraints and acceptance tests. Prefer execution, compiler/type checker, unit tests, static analysis, and real API documentation over model self-review. PAL-like delegation formalizes the wider principle that deterministic checks should handle deterministic properties. [S022]

For **research**, distinguish factual grounding from reasoning. Retrieval/browsing and citation verification come before elaborate CoT. A source-grounded response should separate “source says X” from “I infer Y.”

For **extraction**, use a schema and an explicit evidence boundary. Add examples only for label ambiguity. Evaluate field-level accuracy, not merely valid JSON.

For **classification**, few-shot may help, but selection/order sensitivity makes random demonstrations unsafe as a production assumption. [S036]–[S038]

For **planning**, direct planning is the baseline; decomposition/alternative-plan search becomes useful as branching and dependencies increase. Plans are not execution evidence.

For **analysis/data work**, executable code and invariants dominate prose self-checks. Model-generated interpretations need checks against the actual data.

For **LLM application design**, optimize the system rather than the prompt alone: retrieval, schemas, permissions, tests, human gates, observability, and failure recovery may matter more than instruction wording.

## Cost model
The useful denominator is **cost per accepted/completed task**, not merely tokens:

`expected_task_cost = generation + retrieval/tool + verification + retry + human_review + failure_recovery`

A method that doubles inference cost but reduces human review by 90% may be cheaper operationally; conversely, a five-sample self-consistency loop that improves accuracy trivially may be poor engineering. Week 6 explicitly warns that declining token prices do not imply declining cost per task because modern reasoning and agent loops may consume more inference. [C6 pp. 13–14]

## Model-migration rule
Treat a model/version change as a behavior change requiring regression evaluation. Do not assume that:

- an old few-shot set preserves its effect;
- an old CoT scaffold remains helpful;
- the same temperature has identical semantics;
- a judge retains the same bias profile;
- provider schema/tool behavior is unchanged.

The 2026 “aging” study gives preliminary direct evidence that prompt techniques can move in different directions across model-family upgrades, while multi-prompt studies show prompt robustness is itself a measurable dimension. [S006], [S026]

## Combination rules
Useful combinations are usually complementary controls at different failure layers: `schema + semantic validator`; `RAG + claim/source verifier`; `decomposition + calculator`; `few-shot + locked holdout`; `agent tool calls + permissions + postcondition tests`; `judge + human calibration sample`.

Poor combinations merely multiply the same uncertainty: `same-model draft + same-model vague critic + same-model judge` creates three opportunities for correlated error without new evidence.

## Stopping rules
Stop adding techniques when the candidate meets the predefined acceptance threshold on an untouched evaluation set and remaining risk is either acceptable or addressed by external controls.

Stop self-refinement when the objective check passes; do not optimize indefinitely for an LLM judge score.

Stop prompt search before using the final holdout for selection.

Escalate from prompt changes to system changes when the failure is caused by missing evidence, nondeterministic validation, excessive tool privilege, security boundaries, or irreversible consequences.
