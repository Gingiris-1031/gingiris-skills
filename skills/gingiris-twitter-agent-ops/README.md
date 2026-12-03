# X and Social Account Operations

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Manage source-backed drafts, authorized publishing checks and measured follow-up for a social account.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gingiris-twitter-agent-ops
```

Ask your agent:

```text
Use gingiris-twitter-agent-ops. Prepare one X post from my original note and check its factual claims. If publication is authorized, verify the target account and read back the result.
```

**Bring:** Target account, source material, language, format, authorization scope and analysis window. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Reviewed draft.
- Media readiness checklist.
- Publication receipt when authorized.
- Measurement and recovery notes.

## Example

*Illustrative output; replace the sample context with your own.*

Draft ready → media ready → account confirmed → submission receipt → public readback; failed or unknown delivery stays unresolved.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [three platform visual publishing](references/three-platform-visual-publishing.md)
- [voice and format](references/voice-and-format.md)

A draft does not require analytics credentials. A proposed schedule does not create automation; live posting needs platform access.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill)
- [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration)
- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
