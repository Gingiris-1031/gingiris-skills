<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# B2B Demand Generation Planning

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Build a buyer-specific marketing plan connecting LinkedIn content, outreach drafts and webinar follow-up to qualified demand.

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
npx -y skills use Gingiris-1031/gingiris-skills@b2b-marketing-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill b2b-marketing-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `b2b-marketing-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use b2b-marketing-playbook. Plan a campaign for one B2B buyer role. Connect an educational post, a webinar and a relevant follow-up without assuming every attendee is a lead.
```

**Bring:** Buyer role; offer; sales cycle; evidence; budget. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Message and content plan.
- Outreach drafts.
- Webinar follow-up.
- Lead criteria.

## Example

*Illustrative output; replace the sample context with your own.*

Buyer role → useful educational asset → webinar question → consent-aware follow-up → qualified opportunity criteria.

## How this workflow approaches the task

### 1. Locate the commercial constraint

Identify who pays, why the decision is urgent and what value has actually been experienced. Separate buyer intent from product usage and delivery capacity.

### 2. Compare feasible moves

Evaluate acquisition, activation, pricing and assisted delivery using the available evidence. State the cost and assumptions of each plausible next step.

### 3. Define a decision test

Choose a bounded offer, onboarding or channel test with a defined success signal. Keep recurring revenue, one-off services and collected cash distinct.

**A useful checkpoint:** Buyer role → useful educational asset → webinar question → consent-aware follow-up → qualified opportunity criteria.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Demand-generation focus; use gr-b2b-growth for first-sale constraints, pricing readiness or the broader PLG/SLG choice.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **B2B Demand Generation Planning** | Build a buyer-specific marketing plan connecting LinkedIn content, outreach drafts and webinar follow-up to qualified demand. |
| [B2B Growth and First-Sale Diagnosis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-b2b-growth) | Diagnose buyer, pricing, delivery and activation constraints before choosing a product-led or sales-led motion. |
| [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) | Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
