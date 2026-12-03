<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Agent Workflow Design

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn a recurring expert task into an evaluable agent workflow with input contracts, review gates and recovery.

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
npx -y skills use Gingiris-1031/gingiris-skills@agent-workflow-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill agent-workflow-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `agent-workflow-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use agent-workflow-playbook. Map our weekly research delivery into an agent workflow. Identify which steps stay manual and how we compare quality, cost and rework.
```

**Bring:** Task samples; manual baseline; acceptance rules; tool access. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Workflow map.
- Skill contracts.
- Evaluation plan.
- Escalation and rollback.

## Example

*Illustrative output; replace the sample context with your own.*

Input contract: research brief → evidence collection → analyst review → final report; compare error rate and review hours against the manual baseline.

## How this workflow approaches the task

### 1. Map the work as it happens

Start from actual task examples, handoffs and blockers. Identify which decision or deliverable gets lost in the current process.

### 2. Define ownership and checks

Assign the input, owner, expected output and acceptance condition for each critical handoff. Keep recovery paths explicit when a dependency fails.

### 3. Evaluate the new rhythm

Compare completion, review effort and unresolved blockers with the previous way of working. Adapt the cadence to the team instead of treating it as a universal rule.

**A useful checkpoint:** Input contract: research brief → evidence collection → analyst review → final report; compare error rate and review hours against the manual baseline.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Designs the operating system; it does not build or deploy a production agent merely by installation.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Agent Workflow Design** | Turn a recurring expert task into an evaluable agent workflow with input contracts, review gates and recovery. |
| [Product Engineering Operations Alignment](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-product-dev-ops) | Turn user feedback and delivery constraints into a shared backlog, decision ownership and a reviewable iteration plan. |
| [Growth Workflow Router](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr) | Choose one specialist for a concrete growth problem instead of loading an entire playbook collection. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
