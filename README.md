# Prompt Engineering and LLM Reliability Skills

Two installable [Agent Skills](https://agentskills.io/specification) for designing LLM prompts and diagnosing failures in model or agent workflows. Maintained for personal use with Claude Code, Codex, and GitHub Copilot.

| Skill | Use for | Skip for |
|---|---|---|
| [prompt-engineering](skills/prompt-engineering/SKILL.md) | Reusable prompts, technique selection, extraction contracts, LLM workflows, prompt evaluation and model migrations | Routine direct questions, simple rewriting and coding unrelated to an LLM workflow |
| [llm-reliability](skills/llm-reliability/SKILL.md) | Hallucination and citation checks, prompt sensitivity, sycophancy, agent/tool errors, prompt injection, evaluation and recovery | Low-stakes formatting or brainstorming with no substantive reliability issue |

The skills use a **balanced activation policy**: basic accuracy and authorization principles apply to everyday work through optional global instructions; detailed procedures are loaded only when the task warrants them. Both skills can be used together when designing a consequential LLM application.

## Install

The repository is distributed through GitHub and the [`skills` CLI](https://github.com/vercel-labs/skills); no npm package publication is required. After publishing it as `benedictdavon/prompt-engineering-skills`:

```bash
# Inspect the available skills
npx skills add benedictdavon/prompt-engineering-skills --list

# Select skills and agents interactively
npx skills add benedictdavon/prompt-engineering-skills

# Install both globally for Claude Code, Codex, and GitHub Copilot
npx skills add benedictdavon/prompt-engineering-skills \
  --skill '*' --global \
  --agent claude-code --agent codex --agent github-copilot --yes

# Install one skill globally
npx skills add benedictdavon/prompt-engineering-skills --skill prompt-engineering --global
npx skills add benedictdavon/prompt-engineering-skills --skill llm-reliability --global
```

Check installed skills and updates with `npx skills ls -g`, `npx skills check`, and `npx skills update -g`.

To test discovery from an extracted working copy before publishing:

```bash
npx --yes skills add . --list
```

The CLI must be available through npm or the local cache. Installing globally makes skills available across projects; it does **not** make their detailed instructions active in every interaction. Agent support and installation paths depend on the CLI version.

## Optional global instructions

To apply a few basic rules on every task, review and manually merge [the AGENTS.md snippet](assets/AGENTS-snippet.md) or [the CLAUDE.md snippet](assets/CLAUDE-snippet.md) into the user-level configuration supported by your agent. Skill installation never changes those files. Existing project-level policies and higher-priority instructions still apply.

## Usage

```text
Use the prompt-engineering skill to design and evaluate a reusable extraction prompt for research PDFs, including missing-evidence cases.
```

```text
Use the llm-reliability skill to diagnose an agent that reported successful tests after a shell command failed. Design a regression test.
```

```text
Use both skills to design a source-grounded code-review workflow with citation checks and read-only repository access.
```

## Contents

```text
skills/
  prompt-engineering/
    SKILL.md
    references/
    evals/
  llm-reliability/
    SKILL.md
    references/
    evals/
assets/                Optional AGENTS.md and CLAUDE.md snippets
docs/                  Architecture, research notes and validation scope
.github/workflows/     Static checks and CLI discovery in CI
validate_bundle.py     Local package validator
VALIDATION_REPORT.md   Checks completed and checks pending
```

Each skill is self-contained for installation: its `SKILL.md` links only to files within that skill. The source literature notes under [`docs/research/`](docs/research/00_README.md) are maintained with the repository and are not needed by installed skills. [Research provenance](RESEARCH_FOUNDATIONS.md) describes evidence limitations and citation-review status.

## Validation

```bash
python3 validate_bundle.py
```

The validator checks skill metadata, fixture structure, internal links, citation identifiers, and basic repository hygiene. GitHub Actions also runs a CLI discovery check. **These checks are not model-behavior evaluations.** The scenario fixtures have not been run as controlled with/without-skill comparisons. See [validation scope](docs/validation-scope.md) and the [latest report](VALIDATION_REPORT.md).

## Publish to GitHub

Create an empty public repository named `prompt-engineering-skills` in your GitHub account. From the extracted `prompt-engineering-skills/` directory:

```bash
git init -b main
git add .
git commit -m "Initial agent skills release"
git remote add origin git@github.com:benedictdavon/prompt-engineering-skills.git
git push -u origin main
```

Use the HTTPS remote instead if SSH access is not configured. Confirm the repository is pushed before using `npx skills add benedictdavon/prompt-engineering-skills`. The release archive intentionally contains no `.git/` history.

## License and security

Original instructions, code, and documentation are licensed under [Apache-2.0](LICENSE). References to research papers and lecture material do not change the rights to those works. The course PDFs are not redistributed. Review [SECURITY.md](SECURITY.md) before running experiments involving external tools or sensitive data.
