<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# SEO & AI Search Strategy

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Map buyer questions to useful pages and a measurable SEO/GEO improvement plan.

If this skill helps you, [give Gingiris Skills a star on GitHub](https://github.com/Gingiris-1031/gingiris-skills). Feedback and real use cases are welcome in Issues.

[Explore all skills](https://tools.gingiris.com/skills/) · [Gingiris](https://gingiris.com)


## Browse, try, then install

You need Node.js/npm, network access and an AI assistant that supports Skills. Run commands in a terminal; give the actual work request to your assistant.

**Browse without installing:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
```

Tested with CLI 1.10.0 on 2026-12-03: `Found 66 skills`, with descriptions. The count can change. `skills list` instead lists skills already installed.

**Try without a permanent installation:**

```bash
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-seo-geo
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-seo-geo
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gingiris-seo-geo` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gingiris-seo-geo. Our SaaS has product pages but no comparison content. Map buyer questions to a small set of pages and explain what evidence each needs.
```

**Bring:** Website; product evidence; buyer questions; target markets; search data. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Intent-to-page map.
- Content briefs.
- Technical priorities.
- Citation evidence checks.

## Example

*Illustrative output; replace the sample context with your own.*

Query: can I export my data? Page: export guide. Proof: tested formats and plan limits. CTA: try one export.

## How this workflow approaches the task

### 1. Establish the observation window

Name the site, market, query set and collection dates. Distinguish available measurements from inaccessible sources before diagnosing performance.

### 2. Connect evidence to a page

Explain which reader intent or technical issue affects which URL. A keyword, citation or backlink is meaningful only in its page and audience context.

### 3. Prioritize and verify

Select the smallest useful content or technical change, state its expected signal and recheck after delivery. Keep crawlability, indexing and ranking as separate states.

**A useful checkpoint:** Query: can I export my data? Page: export guide. Proof: tested formats and plan limits. CTA: try one export.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [2c adaptation](references/2c-adaptation.md)
- [comparison pages](references/comparison-pages.md)
- [content sop](references/content-sop.md)
- [geo evidence standard](references/geo-evidence-standard.md)

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **SEO & AI Search Strategy** | Map buyer questions to useful pages and a measurable SEO/GEO improvement plan. |
| [Technical SEO Audit and Monitoring](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-seo-patrol) | Inspect site health, search evidence and metadata issues, then separate verified findings from missing observations. |
| [AI Search Citation Tracking](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-geo-cite) | Check whether selected AI answers cite your pages and prepare evidence-grounded improvements to those pages. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
