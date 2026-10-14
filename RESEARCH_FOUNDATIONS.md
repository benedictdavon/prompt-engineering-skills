# Research provenance

The literature notes in [`docs/research/`](docs/research/00_README.md) were adapted from a consolidated report supplied for this project on 14 October 2026. The report surveyed published research, preprints, provider documentation, the Agent Skills specification, and the course material for NYCU's *AI-in-the-Loop in Software Project Cycle* (Weeks 5 and 6).

The bibliography and the original report's evidence classifications appear in [the source index](docs/research/07_research_foundations.md). Source IDs (`S001`, `S002`, and so on) are retained across the notes. Identifiers reflect the source report's numbering, which contains gaps; they are not a claim of a complete numerical sequence.

## Verification status

The publication audit checked the current Agent Skills specification, CLI install options, and selected primary research references. **It did not independently verify every citation, author list, numerical result, or interpretation in the literature notes.** Research statements are useful leads and require direct source inspection when used in consequential technical or academic claims. Model-behavior experiments have not been conducted on these skills.

Course examples are marked `C5` and `C6` where used. Lecture PDFs are not included and retain their original rights. Original operational skill text and repository documentation are covered by the repository [license](LICENSE); the cited works are not relicensed.

## Evidence boundaries

- Foundational methods such as chain-of-thought and self-consistency were evaluated on particular models and benchmarks. Their effects require rechecking on newer models.
- Intrinsic self-correction has conflicting evidence; executable tests and source verification provide a more direct basis for revision when available.
- Retrieval can supply relevant facts without guaranteeing faithful use or correct citation.
- LLM judges have task- and model-dependent biases. A separate judging call is not independent ground truth.
- Prompt injection, tool permissions, and sensitive-data controls need enforcement in the surrounding system.
- The four risk tiers and the minimal-sufficient selection workflow are engineering policies, not experimentally established universal thresholds.

Consult primary papers, authoritative documentation and the target model's behavior before making high-impact changes based on the literature notes.
