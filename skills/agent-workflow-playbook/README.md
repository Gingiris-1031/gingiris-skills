# Agent Workflow Design

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn a recurring expert task into an evaluable agent workflow with input contracts, review gates and recovery.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill agent-workflow-playbook
```

Ask your agent:

```text
Use agent-workflow-playbook. Map our weekly research delivery into an agent workflow. Identify which steps stay manual and how we compare quality, cost and rework.
```

**Bring:** Task samples; manual baseline; acceptance rules; tool access. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Workflow map.
- Skill contracts.
- Evaluation plan.
- Escalation and rollback.

## Example

*Illustrative output; replace the sample context with your own.*

Input contract: research brief → evidence collection → analyst review → final report; compare error rate and review hours against the manual baseline.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Designs the operating system; it does not build or deploy a production agent merely by installation.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Product Engineering Operations Alignment](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-product-dev-ops)
- [Growth Workflow Router](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
