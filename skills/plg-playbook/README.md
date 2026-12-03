# Product-Led Growth Measurement

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Evaluate self-serve onboarding, activation and pricing using a verified Web or CLI measurement path.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill plg-playbook
```

Ask your agent:

```text
Use plg-playbook. Audit our free trial. Verify that the activation event fires correctly, then propose one onboarding or pricing test.
```

**Bring:** Activation definition; events; pricing; cohorts; payment evidence. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Measurement checks.
- Onboarding experiment.
- Pricing acceptance.
- Expansion signals.

## Example

*Illustrative output; replace the sample context with your own.*

Activation event definition → test event → production observation → cohort comparison → onboarding decision.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [measurement and pricing](references/measurement-and-pricing.md)

Activity and API calls are not automatically product value. Enterprise expansion needs its own buyer and payment evidence.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [B2B Growth and First-Sale Diagnosis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-b2b-growth)
- [SaaS Revenue and Retention Planning](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/saas-growth-playbook)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
