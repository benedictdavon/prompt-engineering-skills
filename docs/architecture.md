# Architecture — two skills, separate responsibilities

## Control plane

- `prompt-engineering`: goal/specification, selecting the smallest LLM prompting/workflow intervention, constructing prompts, measuring performance.
- `llm-reliability`: identify failure hypotheses, select tests, apply evidence/security gates, verify and recover.
- Optional global snippets: lightweight general principles. **Installing a skill does not activate it for every request**.

Activate one or both based on the task. Do not route routine editing or formatting into a heavy methodology workflow.

## Resource loading

Only the active skill's `SKILL.md` is needed initially. Read focused skill-local references selectively. Do not assume `docs/research` is present in a global installation of one skill; it serves human maintenance and provenance.

## Layer separation

| Layer | Examples | What it can establish |
|---|---|---|
| Prompt text | examples, delimiters, task constraints | Better conditional input specification |
| Model sampling/search | self-consistency, ToT | Extra candidate generations |
| Grounding | RAG, citations | Evidence access, not guaranteed truth |
| External validation | tests, parsers, source resolver | Specific checked properties |
| Runtime security | sandbox, token scopes, approval | Enforceable action boundary |
| Evaluation | holdouts, human calibration | Scoped empirical evidence of quality |

## Integration with specialized skills

Do not replace domain-review skills (e.g. software design or data science). Those own domain constraints; these two cover *LLM prompt strategy and LLM reliability*. Respect higher-priority instructions, effective runtime permissions, and explicit user requests.
