# WeChat Editorial Workflow

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn source material into a reviewed Chinese article, formatted HTML and a traceable draft handoff.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-wechat-editorial
```

Ask your agent:

```text
Use gr-wechat-editorial. Use these notes to draft a Chinese article for our Official Account. Preserve source ownership and prepare a local review package; do not publish.
```

**Bring:** Sources, speaker identities, reader, voice references, publication boundaries and delivery stage. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Article Markdown and HTML.
- Source map.
- Review notes.
- Asset checklist.
- Draft receipt when access is available.

## Example

*Illustrative output; replace the sample context with your own.*

article.md + article.html + source-map.md + review notes. Draft creation and draft readback are reported separately.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [provenance](references/provenance.md)
- [review and delivery](references/review-and-delivery.md)
- [templates](references/templates.md)
- [scripts/](scripts/): inspect prerequisites before running a helper.

The included packager runs locally; it is not a WeChat API client. Live draft upload requires an authorized connection.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration)
- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops)
- [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
