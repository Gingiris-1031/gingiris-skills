# Competitor Research Playbook

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill competitor-research-playbook
```

Ask your agent:

```text
Use competitor-research-playbook. Compare our launch-stage SaaS with one relevant competitor’s earliest available content. Separate observed facts from inference and propose a test we can run this week.
```

**Bring:** Your product, buyer, market, stage, decision, competitor URLs and research budget. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Benchmark rationale.
- Historical timeline.
- Evidence register.
- Counterevidence.
- Action card.

## Example

*Illustrative output; replace the sample context with your own.*

| Finding | Evidence | Decision |
|---|---|---|
| Early content addressed a buyer's setup problem | Dated original posts within the selected launch window | Test one setup guide for our buyer |
| A customer logo appears on today's site | Current homepage only | Do not classify it as an early paying customer |

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [decision review](references/decision-review.md)
- [early customer evidence](references/early-customer-evidence.md)
- [history](references/history.md)
- [podcast evidence](references/podcast-evidence.md)

Customer logos do not prove payment; earliest archives do not prove the first launch. gr-competitor-research is a maintained compatibility name.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Competitor Analysis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor)
- [Open-Source Growth Attribution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/oss-growth-attribution)
- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
