<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# AI Product Launch Strategy

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Plan an AI-specific launch around a demonstrable task, credible positioning and an audience-matched rollout.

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
npx -y skills use Gingiris-1031/gingiris-skills@ai-launch-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill ai-launch-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `ai-launch-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use ai-launch-playbook. Prepare a launch strategy for an AI assistant. Show one task it can complete today and separate working capabilities from roadmap claims.
```

**Bring:** Product demo; buyer; differentiation; rollout constraints. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Positioning and demo brief.
- Waitlist or rollout plan.
- Measurement.

## Example

*Illustrative output; replace the sample context with your own.*

Launch promise: one task demonstrated today; roadmap capabilities remain in a separate planned-features note.

## How this workflow approaches the task

### 1. Choose the launch promise

Define the target user and the task the product can demonstrate now. Evaluate whether the proposed channel reaches that user before assigning launch assets.

### 2. Prepare the user path

Connect the announcement, demo, signup or purchase path and support coverage. Assign owners and acceptance checks to the pieces that must be ready together.

### 3. Run and learn

Record what was delivered, where users stopped and what happened after signup. Use the evidence to decide the next release or channel experiment.

**A useful checkpoint:** Launch promise: one task demonstrated today; roadmap capabilities remain in a separate planned-features note.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

AI-launch positioning differs from building a first MVP; use ai-product-launch for the idea-to-launch planning sequence.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **AI Product Launch Strategy** | Plan an AI-specific launch around a demonstrable task, credible positioning and an audience-matched rollout. |
| [First AI Product Launch Roadmap](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/ai-product-launch) | Organize validation, MVP scope, Beta learning and launch preparation into a practical first-product roadmap. |
| [Go-to-Market Positioning and Channel Plan](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/go-to-market-playbook) | Connect the target buyer, category, differentiator and channel choices in a reusable launch strategy brief. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
