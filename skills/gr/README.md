<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Growth Workflow Router

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Choose one specialist for a concrete growth problem instead of loading an entire playbook collection.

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
npx -y skills use Gingiris-1031/gingiris-skills@gr
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr. We have trial signups but few users finish setup. Choose the next research or growth workflow and explain the evidence needed.
```

**Bring:** Product stage, current bottleneck, desired outcome and available evidence. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Route and rationale.
- Minimal missing inputs.
- One specialist handoff.

## Example

*Illustrative output; replace the sample context with your own.*

Signal: setup abandonment → investigate activation behavior → route to user research before proposing a launch campaign.

## How this workflow approaches the task

### 1. State the constraint

Name the product stage, user behavior and decision currently blocking progress. Check what the existing evidence can and cannot explain.

### 2. Choose the narrow next move

Compare the plausible workflows or experiments against buyer fit, capacity and reversibility. Choose the task that resolves the most important uncertainty.

### 3. Set the review decision

Specify the artifact or observation that will support continuing, changing or stopping. A list of channels is not enough to make that decision.

**A useful checkpoint:** Signal: setup abandonment → investigate activation behavior → route to user research before proposing a launch campaign.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Routing does not install missing specialist packages or connect accounts automatically.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Growth Workflow Router** | Choose one specialist for a concrete growth problem instead of loading an entire playbook collection. |
| [User Interview Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-user-interview) | Turn interview observations into testable requirements, priorities and a follow-up check. |
| [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) | Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
