# Jekyll Blog Publishing Workflow

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Prepare a source-backed blog article with Jekyll metadata, deliberate canonical links and the requested localization.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-blog-post
```

Ask your agent:

```text
Use gr-blog-post. Prepare a Jekyll post from these sources. Use our approved voice, identify the canonical URL and list localization and link checks before release.
```

**Bring:** Sources; audience; site config; voice; locales. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Article and frontmatter.
- Internal links.
- Localization checklist.
- Release review.

## Example

*Illustrative output; replace the sample context with your own.*

Article file + frontmatter + canonical decision + requested locale checklist; publication is recorded only after deployment readback.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [writing voice iris](references/writing-voice-iris.md)

Site-specific workflow: inspect the actual repository first. It is not a generic one-click publisher for every CMS.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops)
- [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
