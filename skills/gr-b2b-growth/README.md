# B2B Growth and First-Sale Diagnosis

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Diagnose buyer, pricing, delivery and activation constraints before choosing a product-led or sales-led motion.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-b2b-growth
```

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

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [deal execution](references/deal-execution.md)
- [first paid customer](references/first-paid-customer.md)

Historical ARR examples are context. A plan must use your actual sales cycle and acceptance conditions.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Product-Led Growth Measurement](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook)
- [Solo Service Validation](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-opc-service-validation)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
