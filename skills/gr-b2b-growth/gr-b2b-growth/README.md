<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# B2B Growth and First-Sale Diagnosis

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Diagnose buyer, pricing, delivery and activation constraints before choosing a product-led or sales-led motion.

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-b2b-growth
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-b2b-growth
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-b2b-growth` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr-b2b-growth. We get demos but no paid pilot. Separate buyer urgency, budget, proof and implementation constraints before proposing more traffic.
```

**Bring:** Buyer and use case; pipeline; price promise; delivery cost. You can start with the context already available; the agent should ask for material gaps.

## What you get

- First-sale diagnosis.
- PLG/SLG choice.
- Pricing acceptance.
- Action plan.

## Example

*Illustrative output; replace the sample context with your own.*

Demo completed → urgency unknown → decision-maker missing → next action: validate buyer ownership before scaling acquisition.

## How this workflow approaches the task

### 1. Locate the commercial constraint

Identify who pays, why the decision is urgent and what value has actually been experienced. Separate buyer intent from product usage and delivery capacity.

### 2. Compare feasible moves

Evaluate acquisition, activation, pricing and assisted delivery using the available evidence. State the cost and assumptions of each plausible next step.

### 3. Define a decision test

Choose a bounded offer, onboarding or channel test with a defined success signal. Keep recurring revenue, one-off services and collected cash distinct.

**A useful checkpoint:** Demo completed → urgency unknown → decision-maker missing → next action: validate buyer ownership before scaling acquisition.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [deal execution](references/deal-execution.md)
- [first paid customer](references/first-paid-customer.md)

Historical ARR examples are context. A plan must use your actual sales cycle and acceptance conditions.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **B2B Growth and First-Sale Diagnosis** | Diagnose buyer, pricing, delivery and activation constraints before choosing a product-led or sales-led motion. |
| [Product-Led Growth Measurement](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook) | Evaluate self-serve onboarding, activation and pricing using a verified Web or CLI measurement path. |
| [Solo Service Validation](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-opc-service-validation) | Test one expertise-based service with a bounded pilot, explicit acceptance criteria and a sustainable delivery budget. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
