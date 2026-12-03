# Growth Diagnosis & Routing

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Identify the product’s growth model and current constraint, then select the narrowest relevant workflow.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gingiris-growth-finder
```

Ask your agent:

```text
Use gingiris-growth-finder. We sell software with an onboarding service. Diagnose whether our next problem is acquisition, delivery capacity or activation.
```

**Bring:** Product URL; buyer; stage; current bottleneck; evidence. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Growth-model diagnosis.
- Missing inputs.
- Specialist selection.

## Example

*Illustrative output; replace the sample context with your own.*

Service-dependent signup: check onboarding capacity before recommending more acquisition.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Growth Workflow Router](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr)
- [B2B Growth and First-Sale Diagnosis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-b2b-growth)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
