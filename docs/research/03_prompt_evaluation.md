# Prompt evaluation

## Evaluation principle
A prompt is not “good” in isolation. It is good relative to a defined task distribution, model/version, metric, risk threshold, cost budget, and deployment context. Prompt evaluation should therefore resemble software/model evaluation more than ad hoc conversation tuning.

Multi-prompt research involving millions of instances has shown that reporting one template can produce brittle conclusions; evaluation should include prompt variation rather than treating the chosen wording as a fixed property of a model. [S026]

## Minimum evaluation record
```text
Task:
Target users/use:
Model/provider/version/date:
Prompt/workflow version:
Development set:
Locked holdout:
Edge/adversarial sets:
Baseline:
Candidate:
Sampling/inference parameters:
Tools/retrieval state:
Primary metric:
Secondary metrics:
Failure-severity weighting:
Cost/task:
Latency/task:
Human effort/task:
Pass threshold:
Statistical procedure:
Known limitations:
```

## Metric hierarchy
For objective tasks, prefer deterministic observables:

| Task | Preferred measures |
|---|---|
| Extraction | field precision/recall/F1, exact match, schema validity |
| Classification | accuracy/F1/AUROC as appropriate; per-class breakdown |
| Code | compile/typecheck, tests, execution outcome, security/static checks |
| Data work | numeric equality/tolerance, invariants, reproducibility |
| Tool use | valid call, correct tool/arguments, execution status, postcondition |
| Retrieval QA | answer accuracy + retrieval recall + claim-level support |
| Citation work | citation existence, metadata match, entailment/support |
| Structured generation | schema validity **plus semantic field correctness** |
| Writing | rubric scores plus human preference/outcome where meaningful |

For factual research, separate **correctness**, **source faithfulness**, and **citation correctness**. A sentence can be true but unsupported by the cited paper; a citation can be real but fail to entail the claim.

Walters and Wilder's 2023 study illustrates why citation existence and metadata should be checked separately: across 84 generated literature reviews on 42 topics, they reported fabricated and erroneous citations in both GPT-3.5 and GPT-4, with substantially lower fabrication for GPT-4 but nonzero error remaining. These are old product versions and should not be used as a modern hallucination-rate estimate. [S043]

## Baselines and ablations
Every claimed prompt improvement should have a minimal baseline. For example:

```text
B0: concise zero-shot specification
B1: B0 + examples
B2: B0 + reasoning scaffold
B3: B0 + external retrieval
B4: B0 + verification
```

Do not compare a sophisticated candidate only against a deliberately weak, underspecified prompt. Hold all irrelevant variables constant: model/version, task sample, tool access, schema, sampling parameters, and available evidence.

For compound workflows, remove one component at a time. If `RAG + CoVe + judge` outperforms baseline, an ablation should determine whether retrieval alone explains nearly all of the benefit.

## Development versus holdout
Use at least:

`development data` for prompt writing/optimizer selection;

`locked holdout` for final candidate comparison;

`edge/adversarial suite` for known high-cost failures;

`regression fixtures` retained across model/prompt upgrades.

Repeatedly inspecting the holdout converts it into development data. Automated prompt optimization makes this especially important because evaluating many candidates and selecting the maximum implicitly performs multiple comparisons. APE/DSPy should therefore be treated like model selection rather than casual prose editing. [S019], [S020]

## Robustness suite
For every reusable prompt, test:

`paraphrase robustness`: at least several meaning-preserving formulations;

`example robustness`: alternate demonstration subsets/orderings;

`input-distribution robustness`: routine versus long/noisy/edge inputs;

`position robustness`: move relevant evidence while preserving content;

`model-version robustness`: before and after upgrades;

`sampling robustness`: multiple runs where stochasticity matters.

Sclar et al., POSIX, and broader multi-prompt work establish that meaning-preserving prompt changes can produce substantial variation and that the relevant sensitivity dimension depends on task/model. [S024]–[S026]

## Five-paraphrase experiment template
```text
Hypothesis:
  Candidate prompt is robust to ordinary wording changes.

Controlled:
  Same model/version
  Same item set
  Same tools/evidence
  Same output schema
  Same scoring function

Treatment:
  P0 original + P1..P4 meaning-preserving paraphrases.

Metrics:
  mean task score
  min task score
  standard deviation / range
  pairwise output disagreement
  catastrophic-failure count

Decision:
  Do not select solely on best paraphrase.
  Prefer acceptable worst-case/variance with comparable mean.

Limitation:
  Five prompts sample only a tiny portion of prompt space.
```

The Week 6 lecture uses essentially this five-paraphrase diagnostic and recommends preserving the paraphrases as regression tests. [C6 p.26]

## LLM-as-judge protocol
Use an LLM judge only after defining the rubric independently of candidate outputs.

Blind candidate origin where possible. Randomize A/B position. For pairwise comparison, repeat with swapped order. Keep author/user enthusiasm out of judge context unless it is an evaluation target. Include intentionally poor and intentionally strong calibration examples.

On a labeled calibration set, report:

`human–judge agreement`;

`confusion matrix per criterion`;

`order-swap inconsistency`;

`false-pass rate on deliberately defective outputs`;

`variance across repeated judgments`;

`performance by output length/style`;

`cost/latency`.

The original MT-Bench work both demonstrated useful human agreement and identified position/verbosity/self-enhancement effects; newer results show these biases are conditional rather than universal. [S027]–[S030]

A same-model judge is **not independent evidence**. Different prompts, system messages, or temperatures may reduce some superficial coupling, as Week 5 suggests, but they do not create independent factual knowledge. [C5 pp. 46–49]

## Citation/grounding evaluation template
For each factual claim:

```text
claim_id
claim_text
source_id
source_exists? yes/no
metadata_matches? yes/no
relevant_passage
source_entails_claim? yes/partial/no
claim_overstates_source? yes/no
temporal_status/current_as_of
reviewer
```

A RAG answer receives separate scores for retrieval, claim correctness, and evidence alignment. This matters because evidence conflicts can cause models to follow the wrong context. [S045]

## Prompt-optimization experiment
```text
1. Freeze task specification and metric.
2. Split examples into optimizer-development and untouched holdout.
3. Establish concise manually written baseline.
4. Define search/optimization budget in advance.
5. Optimize only against development data.
6. Evaluate all finalists once on the holdout.
7. Report:
   baseline and candidate score,
   confidence intervals where appropriate,
   number of candidates tried,
   inference cost,
   cost per successful task,
   failure categories,
   model/version.
8. Retain baseline and selected candidate as model-upgrade regression tests.
```

## Statistics
A point estimate without uncertainty is often insufficient. Use paired tests or bootstrap confidence intervals when the same examples are evaluated under two prompts. For rare catastrophic errors, report counts/rates and individual cases rather than hiding them inside mean accuracy. For paired demographic audits, use paired analysis and enough replications to distinguish directional patterns from stochastic noise.

Do not declare “significant” unless a statistical procedure actually supports the statement. Many prompting papers report benchmark gains without the experimental replication needed to characterize every deployment variance; a maintainer should preserve that distinction.

## Cost and latency
Report at least median and tail latency for compound workflows where practical. A multi-call method that raises accuracy but causes unacceptable tail latency is not operationally equivalent to a one-call baseline.

Use:

`cost per accepted task = total inference/tool/human cost / number of tasks meeting acceptance criteria`

rather than cost per raw response.

## Model-upgrade regression report
```text
Old model/version:
New model/version:
Prompt/workflow:
N items:
Primary score old/new:
Robustness score old/new:
Failure-mode counts old/new:
Schema/tool-call rate old/new:
Cost/task old/new:
Latency old/new:
Statistically supported differences:
New qualitative failures:
Decision:
```

The need for this regression discipline is strengthened by model-version studies showing techniques do not transfer monotonically. [S005], [S006]

## What not to optimize
Do not maximize an LLM judge score while ignoring task success, human effort, unsupported citations, or safety. Do not optimize only average accuracy if one rare failure can cause irreversible harm. Do not let validation-set improvements silently redefine the user's actual objective.
