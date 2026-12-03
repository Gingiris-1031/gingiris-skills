# Open-Source Growth Attribution

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Reconstruct a repository’s growth timeline and representative content from public evidence, with explicit attribution limits.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill oss-growth-attribution
```

Ask your agent:

```text
Use oss-growth-attribution. Reconstruct this repo’s first three months. Align star spikes with original launch posts, label inference and list channels you searched without finding evidence.
```

**Bring:** Repository and product URLs, analysis window, channels of interest and any first-party traffic records. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Stage timeline.
- Original content links.
- Evidence grades.
- Modeled ranges.
- Next-stage research and measurement plan.

## Example

*Illustrative output; replace the sample context with your own.*

Observed: dated post and star spike → inferred: possible amplification → unknown: attributable installs without referral logs.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [api playbook](references/api-playbook.md)
- [attribution model](references/attribution-model.md)
- [evidence schema](references/evidence-schema.md)

Temporal correlation is not exact causal attribution. Public absence does not prove that a channel was unused.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Competitor Research Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook)
- [GitHub README Writing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-readme)
- [Growth Workflow Router](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
