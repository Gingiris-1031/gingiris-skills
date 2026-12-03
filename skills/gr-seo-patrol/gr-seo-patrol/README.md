# Technical SEO Audit and Monitoring

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Inspect site health, search evidence and metadata issues, then separate verified findings from missing observations.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-seo-patrol
```

Ask your agent:

```text
Use gr-seo-patrol. Investigate an organic-click drop. Compare equivalent windows, inspect affected URLs and distinguish indexing issues from missing data.
```

**Bring:** Domain; affected URLs; comparison window; authorized GSC or analytics. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Audit findings.
- Source and time.
- Repair priorities.
- Verification record.

## Example

*Illustrative output; replace the sample context with your own.*

Affected URL → comparable GSC window → canonical/indexing evidence → confirmed issue or unknown → verification step.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [scripts/](scripts/): inspect prerequisites before running a helper.

Planning a patrol does not schedule it. API inspection, indexing requests, rankings and traffic are separate outcomes.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [AI Search Citation Tracking](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-geo-cite)
- [SEO/GEO Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-seo-geo-agent)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
