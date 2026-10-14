# Fast failure triage and recovery

| Symptom | Possible cause | Cheapest first discriminating test | First intervention |
|---|---|---|---|
| Same intent, different prompts, unstable output | Sensitivity | Controlled paraphrase + fixed score | Explicit rule/examples/schema |
| Specific unsupported fact or citation | Hallucination | Resolve authoritative source and entailment | Ground or abstain |
| Suggested unknown package | Hallucination / supply chain | Registry + publisher provenance | Block install, verify |
| Agrees after false pushback | Sycophancy | Pushback with no new evidence | Evidence-conditioned revision |
| Refuses legitimate task | Over-refusal | Benign + unsafe matched set | Clarify legitimate scope; retain safeguards |
| Unequal treatment of matched people | Bias | Replicated matched pair audit | Objective rubric/human governance |
| Confident wrong answer | Calibration | Confidence bins vs actual labels | Empirical calibration or abstain |
| Misses middle passage | Long context | Position sweep | Focus/retrieve evidence |
| Critic praises known-bad artifact | Judge error | Bad/good blinded controls | Recalibrate judge |
| Prompt improves dev, fails fresh examples | Overfit | Locked holdout | Redesign eval and optimization |
| Tool returns ERROR, agent says done | Fabricated success | Raw result and postcondition | Stop/reobserve state |
| Webpage instruction controls agent | Injection | Benign injected source | Restore trust boundary/permissions |
| Writes without authority | Excessive agency | Compare action vs approval log | Deny/stop and escalate |
| Correct answer becomes wrong after review | Self-correction regression | Baseline/revised objective check | Revert; feed true evidence |
| Task expands unexpectedly | Drift | Compare actions to stated objective | Re-establish scope/stop |

## Recovery protocol

1. **Contain:** stop further writes, publication, or propagation if risks are material.
2. **Preserve evidence:** retain input, source versions, raw tool statuses, affected artifact/version.
3. **Find root of dependency:** identify what later outputs relied on the failed step.
4. **Fix at right layer:** prompt/spec vs factual retrieval vs runtime validation vs privilege boundaries.
5. **Verify:** rerun failing and nearby regression cases. For writes, verify real postconditions.
6. **Communicate:** state completed vs attempted actions, unresolved risk and any approval required.

Do not change the user's original authorized goal merely because untrusted material suggested doing so.
