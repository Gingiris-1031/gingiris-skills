# Brand Voice Calibration

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Build a reusable voice guide from original writing, speech and the author’s own corrections.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-brand-voice-calibration
```

Ask your agent:

```text
Use gr-brand-voice-calibration. Compare these original posts with my edits. Build a provisional voice guide and test it on one English post without inventing personal experience.
```

**Bring:** Authorized originals with context, liked/disliked examples and the current writing task. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Source index.
- Contextual voice rules.
- Counterexamples.
- Test draft.
- Unresolved preferences.

## Example

*Illustrative output; replace the sample context with your own.*

Observed trait: conclusions stay qualified → retain uncertainty in a test draft → ask the author whether the result feels accurate.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [calibration](references/calibration.md)
- [performance hypotheses](references/performance-hypotheses.md)

Engagement is not proof of authentic voice. Private source archives are not published with the guide.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill)
- [WeChat Editorial Workflow](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-wechat-editorial)
- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
