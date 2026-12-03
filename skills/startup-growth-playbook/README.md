<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Seed-Stage Channel Prioritization

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Prioritize the next growth channel using product readiness, team capacity and evidence of customer value.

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
npx -y skills use Gingiris-1031/gingiris-skills@startup-growth-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill startup-growth-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `startup-growth-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use startup-growth-playbook. Compare two acquisition channels for our seed-stage product. State what would make us pause acquisition and fix activation first.
```

**Bring:** Stage; retention; candidate channels; resources. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Readiness gate.
- Channel comparison.
- Capped test.
- Decision rule.

## Example

*Illustrative output; replace the sample context with your own.*

Channel candidate → buyer fit → capacity cost → activation readiness → test limit → continue/change/stop.

## How this workflow approaches the task

### 1. State the constraint

Name the product stage, user behavior and decision currently blocking progress. Check what the existing evidence can and cannot explain.

### 2. Choose the narrow next move

Compare the plausible workflows or experiments against buyer fit, capacity and reversibility. Choose the task that resolves the most important uncertainty.

### 3. Set the review decision

Specify the artifact or observation that will support continuing, changing or stopping. A list of channels is not enough to make that decision.

**A useful checkpoint:** Channel candidate → buyer fit → capacity cost → activation readiness → test limit → continue/change/stop.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Prioritization precedes scale. Generic revenue thresholds cannot replace evidence of fit and unit economics.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Seed-Stage Channel Prioritization** | Prioritize the next growth channel using product readiness, team capacity and evidence of customer value. |
| [Go-to-Market Positioning and Channel Plan](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/go-to-market-playbook) | Connect the target buyer, category, differentiator and channel choices in a reusable launch strategy brief. |
| [Growth Experiment Design](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/growth-hacking-playbook) | Turn a funnel bottleneck into a prioritized experiment with a metric, comparison window and stop rule. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
