<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# SaaS Marketing Stack and Channels

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Choose a manageable marketing stack and channel mix from the product’s stage, buyer journey and reporting needs.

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
npx -y skills use Gingiris-1031/gingiris-skills@saas-marketing-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill saas-marketing-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `saas-marketing-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use saas-marketing-playbook. Audit our marketing tools and channels. Remove overlapping work and choose the minimum stack needed to measure one acquisition experiment.
```

**Bring:** Existing tools; funnel gaps; budget; owner capacity. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Stack shortlist.
- Channel rationale.
- Metric definitions.
- Review plan.

## Example

*Illustrative output; replace the sample context with your own.*

Funnel question → minimum required event → current tool coverage → redundant tool removed → remaining measurement gap.

## How this workflow approaches the task

### 1. Locate the commercial constraint

Identify who pays, why the decision is urgent and what value has actually been experienced. Separate buyer intent from product usage and delivery capacity.

### 2. Compare feasible moves

Evaluate acquisition, activation, pricing and assisted delivery using the available evidence. State the cost and assumptions of each plausible next step.

### 3. Define a decision test

Choose a bounded offer, onboarding or channel test with a defined success signal. Keep recurring revenue, one-off services and collected cash distinct.

**A useful checkpoint:** Funnel question → minimum required event → current tool coverage → redundant tool removed → remaining measurement gap.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Tool prices and capabilities need current verification. Installing this Skill does not subscribe to or configure vendor services.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **SaaS Marketing Stack and Channels** | Choose a manageable marketing stack and channel mix from the product’s stage, buyer journey and reporting needs. |
| [B2B Demand Generation Planning](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/b2b-marketing-playbook) | Build a buyer-specific marketing plan connecting LinkedIn content, outreach drafts and webinar follow-up to qualified demand. |
| [Growth Experiment Design](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/growth-hacking-playbook) | Turn a funnel bottleneck into a prioritized experiment with a metric, comparison window and stop rule. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
