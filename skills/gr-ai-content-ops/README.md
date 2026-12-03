# AI Content Operations

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-ai-content-ops
```

Ask your agent:

```text
Use gr-ai-content-ops. Our B2B product has two demos and six hours per week. Research an early-stage competitor, propose one useful blog and a native LinkedIn draft, and state what needs verification.
```

**Bring:** Product and competitor URLs, reader, desired action, source material and weekly capacity. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Audience and angle brief.
- SEO/GEO page intent.
- Full drafts.
- Visual briefs.
- Calendar and review ledger.

## Example

*Illustrative output; replace the sample context with your own.*

| Decision | Example output |
|---|---|
| Reader | Operations lead evaluating a voice-agent pilot |
| Question | What happens when a call needs a human? |
| Main asset | Blog explaining handoff conditions, with a tested call transcript |
| Distribution | LinkedIn post explaining one failure case and linking to the guide |
| Missing evidence | Product-specific handoff behavior must be tested before drafting claims |

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [audience first](references/audience-first.md)
- [channels](references/channels.md)
- [competitor content](references/competitor-content.md)
- [delivery](references/delivery.md)

A calendar is a plan, not a scheduled job. Draft quality checks do not establish reader demand or business results.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Competitor Research Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook)
- [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill)
- [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
