# Constructing clear prompts and input contracts

## Zero-shot / few-shot / examples

**Zero-shot**: direct instructions plus relevant task input; best default for ordinary clear tasks. **One/few-shot**: add labeled input→output examples when classification labels, rare conventions, or style are underdetermined. Examples change context, **not model weights**.

- Choose gold examples representing real and difficult cases; avoid contradictory or fabricated outputs.
- Use a separate test set; demonstrations are not evaluation cases.
- Test ordering/subset sensitivity when the workflow is repeated; no universal optimal example count.
- Do not use examples to compensate for missing current/source facts.

Example:

```text
Task: classify incoming requests as bug, feature, or question.
Labels: bug=existing promised behavior fails; feature=new functionality;
question=information request without a requested change.
Return one valid JSON object with label and evidence_quote.
Examples:
Input: "Export button crashes after login." -> {"label":"bug","evidence_quote":"crashes"}
Input: "Can the dashboard support CSV?" -> {"label":"feature","evidence_quote":"support CSV"}
Now classify: <user_message>...</user_message>
```

The ambiguous final example should be tested against reviewer judgment rather than blindly adopting the above label semantics.

## Role / context / task / format / constraints

These are **optional fields** from the Week 5 teaching framework, not a checklist to fill ritualistically.

- Role: useful angle/audience (e.g. "review against Python typing conventions"), not unsupported authority.
- Context: domain rules, cited sources, available tools, actual environment and versions.
- Task: verb + desired transformation or decision.
- Format: natural language outline, table, API/schema, or template.
- Constraints: acceptance criteria, forbidden assumptions, explicit boundaries.

Put instructions in an instruction section, source text in identified data sections. **Delimiters clarify content; they are not security enforcement.**

## Specify before generating

Express success and failure conditions before optimization:

```text
Input contract:
Expected output:
Required observable behavior:
No-evidence / unknown behavior:
Edge cases:
Validation:
```

Wrong specifications also create reliably wrong outputs; confirm acceptance criteria reflect user intent. Avoid converting subjective writing taste into fake numerical certainty.

## Structured output

Use native provider JSON Schema / function argument structure when supported. If unavailable, request explicit JSON and validate it with a parser. Keep **syntax**, **semantic field accuracy**, **cross-field invariants**, and **authorization** separate. `{"source_id":"invented"}` can pass the schema.

## Anti-patterns

- "You are the world's greatest expert" with no criteria or relevant source.
- Five pages of constraints for a trivial rewrite.
- Examples with unmarked failures presented as gold labels.
- Assuming format tags or XML alone block prompt injection.
- Asking for chain-of-thought to fix a missing required field.
- Asking for confidence percentages without calibration.

**Evidence:** [S024](https://arxiv.org/abs/2310.11324), [S036](https://aclanthology.org/2024.findings-acl.884/), [S037](https://aclanthology.org/2024.findings-emnlp.438/), [S032](https://platform.openai.com/docs/guides/structured-outputs). Selection/order effects are experimentally observed but the best demonstrations remain task dependent.
