<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Growth Experiment Design

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn a funnel bottleneck into a prioritized experiment with a metric, comparison window and stop rule.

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
npx -y skills use Gingiris-1031/gingiris-skills@growth-hacking-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill growth-hacking-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `growth-hacking-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use growth-hacking-playbook. Our activation is weak. Design one small experiment with a denominator, comparison window and an inconclusive outcome if data are insufficient.
```

**Bring:** Funnel baseline; hypothesis; sample; cost cap. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Experiment backlog.
- Priority rationale.
- Metric contract.
- Decision log.

## Example

*Illustrative output; replace the sample context with your own.*

Hypothesis / primary metric / denominator / baseline / comparison window / cost cap / stop or inconclusive rule.

## How this workflow approaches the task

### 1. State the constraint

Name the product stage, user behavior and decision currently blocking progress. Check what the existing evidence can and cannot explain.

### 2. Choose the narrow next move

Compare the plausible workflows or experiments against buyer fit, capacity and reversibility. Choose the task that resolves the most important uncertainty.

### 3. Set the review decision

Specify the artifact or observation that will support continuing, changing or stopping. A list of channels is not enough to make that decision.

**A useful checkpoint:** Hypothesis / primary metric / denominator / baseline / comparison window / cost cap / stop or inconclusive rule.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

ICE/RICE scores organize judgments; they do not provide statistical confidence or prove causality.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Growth Experiment Design** | Turn a funnel bottleneck into a prioritized experiment with a metric, comparison window and stop rule. |
| [Product-Led Growth Measurement](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook) | Evaluate self-serve onboarding, activation and pricing using a verified Web or CLI measurement path. |
| [Seed-Stage Channel Prioritization](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/startup-growth-playbook) | Prioritize the next growth channel using product readiness, team capacity and evidence of customer value. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
