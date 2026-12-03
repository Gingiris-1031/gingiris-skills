<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Competitor Analysis

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Run a focused competitor scan and connect the findings to customer hypotheses and a concrete next decision.

If this skill helps you, [give Gingiris Skills a star on GitHub](https://github.com/Gingiris-1031/gingiris-skills). Feedback and real use cases are welcome in Issues.

[Explore all skills](https://tools.gingiris.com/skills/) · [Gingiris](https://gingiris.com)


## Browse, try, then install

You need Node.js/npm, network access and an AI assistant that supports Skills. Run commands in a terminal; give the actual work request to your assistant.

**Browse without installing:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
```

Tested with CLI 1.10.0 on 2026-12-03: `Found 66 skills`, with descriptions. The count can change. `skills list` instead lists skills already installed.

**Try without a permanent installation:**

```bash
npx -y skills use Gingiris-1031/gingiris-skills@gr-competitor
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-competitor
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-competitor` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr-competitor. Investigate who appears to buy this competitor. Distinguish named case studies, free users and verified payment evidence, then suggest whom we should interview.
```

**Bring:** Product and competitor URLs, user task, business model, decision and time limit. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Scope and selection rationale.
- Dated sources.
- Unknowns and counterevidence.
- Experiment handoff.

## Example

*Illustrative output; replace the sample context with your own.*

Public logo → payment status unknown → dated case study → buyer-role hypothesis → interview screening question.

## How this workflow approaches the task

### 1. Frame the decision

Choose the user task, comparison stage and decision the research must support. A broad topic becomes a bounded question before collecting more sources.

### 2. Build the evidence

Keep observations, source dates and interpretations separate. Use alternative explanations to decide which missing fact is worth investigating next.

### 3. Make the handoff

Turn the finding into an experiment, a requirement or a follow-up task with an observable check. Preserve unresolved questions beside the recommendation.

**A useful checkpoint:** Public logo → payment status unknown → dated case study → buyer-role hypothesis → interview screening question.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [early customer evidence](references/early-customer-evidence.md)
- [research workflow](references/research-workflow.md)

This is a compact entry to the maintained competitor method; it does not provide a separate dataset or hidden customer records.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Competitor Analysis** | Run a focused competitor scan and connect the findings to customer hypotheses and a concrete next decision. |
| [Competitor Research Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook) | Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment. |
| [User Interview Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-user-interview) | Turn interview observations into testable requirements, priorities and a follow-up check. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
