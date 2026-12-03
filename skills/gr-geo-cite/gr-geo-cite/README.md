# AI Search Citation Tracking

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Check whether selected AI answers cite your pages and prepare evidence-grounded improvements to those pages.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-geo-cite
```

Ask your agent:

```text
Use gr-geo-cite. Check a fixed set of buyer questions for citations to our domain. Record answer links and date, then propose supported page changes.
```

**Bring:** Domain; exact queries; engine and locale; source pages. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Citation ledger.
- Query evidence.
- Page improvements.
- Separate traffic review.

## Example

*Illustrative output; replace the sample context with your own.*

Exact query / engine / locale / timestamp / answer URL / cited page; a brand mention without a link is recorded separately.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [scripts/](scripts/): inspect prerequisites before running a helper.

No special file, schema or submission guarantees AI citation. An engine mention, a cited URL and a referral visit are different signals.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Technical SEO Audit and Monitoring](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-seo-patrol)
- [SEO & AI Search Strategy](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-seo-geo)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
