<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Referral and Sharing Loop Design

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Model a referral, invitation or sharing loop around a real moment of user value and observable conversions.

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
npx -y skills use Gingiris-1031/gingiris-skills@viral-marketing-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill viral-marketing-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `viral-marketing-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use viral-marketing-playbook. Design a referral experiment after users complete a valuable task. State the invite and conversion assumptions and measure retained referrals.
```

**Bring:** User value moment; share action; invite conversion; incentive cost. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Loop sketch.
- Incentive hypothesis.
- K-factor assumptions.
- Test metrics.

## Example

*Illustrative output; replace the sample context with your own.*

Invites per activated user × accepted-invite activation rate = modeled referral coefficient; retained referrals are measured separately.

## How this workflow approaches the task

### 1. State the constraint

Name the product stage, user behavior and decision currently blocking progress. Check what the existing evidence can and cannot explain.

### 2. Choose the narrow next move

Compare the plausible workflows or experiments against buyer fit, capacity and reversibility. Choose the task that resolves the most important uncertainty.

### 3. Set the review decision

Specify the artifact or observation that will support continuing, changing or stopping. A list of channels is not enough to make that decision.

**A useful checkpoint:** Invites per activated user × accepted-invite activation rate = modeled referral coefficient; retained referrals are measured separately.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

K-factor scenarios do not guarantee exponential growth; incentives and sharing must remain transparent and voluntary.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Referral and Sharing Loop Design** | Model a referral, invitation or sharing loop around a real moment of user value and observable conversions. |
| [Growth Experiment Design](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/growth-hacking-playbook) | Turn a funnel bottleneck into a prioritized experiment with a metric, comparison window and stop rule. |
| [Product-Led Growth Measurement](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook) | Evaluate self-serve onboarding, activation and pricing using a verified Web or CLI measurement path. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
