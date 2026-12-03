# Referral and Sharing Loop Design

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Model a referral, invitation or sharing loop around a real moment of user value and observable conversions.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill viral-marketing-playbook
```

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

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

K-factor scenarios do not guarantee exponential growth; incentives and sharing must remain transparent and voluntary.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Growth Experiment Design](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/growth-hacking-playbook)
- [Product-Led Growth Measurement](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
