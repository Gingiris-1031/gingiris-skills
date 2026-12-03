# Multi-Channel Launch-Day Runbook

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Coordinate channel sequence, owners, tracking and incident response for a product launch day.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill startup-launch
```

Ask your agent:

```text
Use startup-launch. Build a launch-day runbook for our website, email and founder social posts. Include a fallback if signup fails.
```

**Bring:** Launch assets; channels; timezone; owners; capacity. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Day-of schedule.
- Tracking plan.
- Incident fallback.
- Next-day handoff.

## Example

*Illustrative output; replace the sample context with your own.*

Channel / local time / owner / approved asset / tracking link / fallback / actual delivery status.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

The channel mix is broader than Product Hunt. Traffic targets are assumptions until backed by actual channel evidence.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Product Hunt Launch-Day Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/product-hunt-playbook)
- [AI Product Launch Strategy](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/ai-launch-playbook)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
