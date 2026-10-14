# Design decisions and evidence basis

1. **Two skills:** prompt strategy and reliability have different activation boundaries. This is a maintainability decision based on personal task patterns, not experimental proof.
2. **Balanced activation:** low-risk tasks do not need full reference loading; high-impact prompts/agent failures do. Inspired by progressive disclosure in the [Agent Skills specification](https://agentskills.io/specification).
3. **Small main files:** operational instructions under ~5,000 tokens with selectively loaded references. Reference source: [specification](https://agentskills.io/specification).
4. **External checks dominate blind self-correction:** mixed empirical studies, especially [Huang et al.](https://arxiv.org/abs/2310.01798), and known same-model critique limitations.
5. **Model awareness:** classic CoT benchmarks do not automatically transfer to native reasoning models; current provider guidance and recent prompt-aging studies require local tests.
6. **Separate syntax from semantics:** schema conformance does not guarantee actual factual correctness.
7. **No prompt-only safety claims:** apply runtime least privilege, approval and postcondition verification for consequential tool use.
8. **Research docs are maintenance evidence, not installed runtime dependencies:** keep standalone skills self-contained under `skills/*`.
9. **No unverified improvement claims:** packaging/fixture validation and model performance evaluation are different activities.
