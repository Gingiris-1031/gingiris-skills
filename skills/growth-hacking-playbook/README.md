# Growth Experiment Design

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn a funnel bottleneck into a prioritized experiment with a metric, comparison window and stop rule.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill growth-hacking-playbook
```

Ask your agent:

```text
Use growth-hacking-playbook. Our activation is weak. Design one small experiment with a denominator, comparison window and an inconclusive outcome if data are insufficient.
```

**Bring:** Funnel baseline; hypothesis; sample; cost cap. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Experiment backlog.
- Priority rationale.
- Metric contract.
- Decision log.

## Example

*Illustrative output; replace the sample context with your own.*

Hypothesis / primary metric / denominator / baseline / comparison window / cost cap / stop or inconclusive rule.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

ICE/RICE scores organize judgments; they do not provide statistical confidence or prove causality.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Product-Led Growth Measurement](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook)
- [Seed-Stage Channel Prioritization](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/startup-growth-playbook)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
