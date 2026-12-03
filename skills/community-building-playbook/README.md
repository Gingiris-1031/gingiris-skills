<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Developer and User Community Playbook

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Plan a community around member value, onboarding, events and observable participation.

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
npx -y skills use Gingiris-1031/gingiris-skills@community-building-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill community-building-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `community-building-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use community-building-playbook. Our developer group has many silent members. Plan one useful event and an onboarding change within four operator hours per week; define participation measures.
```

**Bring:** Product stage, member tasks, existing communities, operator capacity, event resources and current metrics. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Readiness review.
- Platform and onboarding plan.
- Event brief.
- Content rhythm.
- Community health measures.

## Example

*Illustrative output; replace the sample context with your own.*

Member task → useful session → participation action → follow-up help → return participation; member count alone is insufficient.

## How this workflow approaches the task

### 1. Match the participant and task

Start with the audience, member or creator you need to reach and the useful action you can support. Avoid selecting a program only because it is popular.

### 2. Specify the collaboration

Define the brief, support, compensation where relevant, rights and review responsibility. Make the expected contribution understandable to both sides.

### 3. Close the feedback loop

Record delivery and relevant participant response. Use observed questions and repeat participation to improve the next brief or activity.

**A useful checkpoint:** Member task → useful session → participation action → follow-up help → return participation; member count alone is insufficient.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [benchmarks](references/benchmarks.md)
- [templates](references/templates.md)

Named brand cases are reference material. They do not establish the same resources, stage or results for a new community.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Developer and User Community Playbook** | Plan a community around member value, onboarding, events and observable participation. |
| [UGC Creator Program](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-ugc-matrix) | Design creator recruitment, briefs, usage rights and material experiments around a measurable business objective. |
| [User Interview Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-user-interview) | Turn interview observations into testable requirements, priorities and a follow-up check. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
