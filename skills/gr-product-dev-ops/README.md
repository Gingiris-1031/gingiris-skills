<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Product Engineering Operations Alignment

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn user feedback and delivery constraints into a shared backlog, decision ownership and a reviewable iteration plan.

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-product-dev-ops
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-product-dev-ops
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-product-dev-ops` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr-product-dev-ops. Combine these user reports and engineering constraints into one iteration plan. Separate bugs, user needs, solutions and acceptance owners.
```

**Bring:** Feedback and bugs; backlog; capacity; roles. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Prioritized board.
- Bug report.
- Iteration plan.
- Acceptance ownership.

## Example

*Illustrative output; replace the sample context with your own.*

Feedback item → observed user task → proposed fix → engineering constraint → owner → acceptance task.

## How this workflow approaches the task

### 1. Map the work as it happens

Start from actual task examples, handoffs and blockers. Identify which decision or deliverable gets lost in the current process.

### 2. Define ownership and checks

Assign the input, owner, expected output and acceptance condition for each critical handoff. Keep recovery paths explicit when a dependency fails.

### 3. Evaluate the new rhythm

Compare completion, review effort and unresolved blockers with the previous way of working. Adapt the cadence to the team instead of treating it as a universal rule.

**A useful checkpoint:** Feedback item → observed user task → proposed fix → engineering constraint → owner → acceptance task.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

A suggested sprint rhythm is adjustable. It does not modify your project tracker without an authorized integration.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Product Engineering Operations Alignment** | Turn user feedback and delivery constraints into a shared backlog, decision ownership and a reviewable iteration plan. |
| [User Interview Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-user-interview) | Turn interview observations into testable requirements, priorities and a follow-up check. |
| [Agent Workflow Design](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/agent-workflow-playbook) | Turn a recurring expert task into an evaluable agent workflow with input contracts, review gates and recovery. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
