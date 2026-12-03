# Content Repurposing

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-social-distill
```

Ask your agent:

```text
Use gr-social-distill. Turn this article into one English LinkedIn post. Explain the useful takeaway before linking the blog; keep third-party experiences attributed to their original author.
```

**Bring:** Source text or URL, requested channels, language, reader and approved voice samples. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Requested platform drafts.
- Source links.
- Adaptation notes.
- Optional carousel or image brief.

## Example

*Illustrative output; replace the sample context with your own.*

Source: a product guide with a tested export example.

LinkedIn: explain the buyer's export problem and the tested solution.

X: isolate one practical detail and keep its source link.

Visual brief: show the actual export steps; do not invent a product screenshot.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

This workflow starts from supplied material; it does not replace a monthly content strategy or publish automatically.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops)
- [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration)
- [X and Social Account Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-twitter-agent-ops)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
