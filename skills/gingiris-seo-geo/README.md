<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# SEO & AI Search Strategy

[中文](README.zh-CN.md) · [Complete case](examples/worked-example.md) · [All skills](https://tools.gingiris.com/skills/)

Map buyer questions to useful pages and a measurable SEO/GEO improvement plan.

## 1. When this helps

A fictional reporting product gets repeated questions about exporting filtered reports. Its homepage mentions exports, its help page explains only where to click, and a proposed blog would repeat the same answer. The team can improve one page this week.

Use a technical audit workflow for a specific crawling defect; this skill chooses page intent, evidence and priorities.

## 2. Your inputs and first request

**Bring：** Website; product evidence; buyer questions; target markets; search data

Start with the materials you have. Ask the assistant to identify missing evidence before it fills a gap with assumptions.

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-seo-geo
```

Run in a terminal with Node.js/npm; select your assistant. Then send this task in the assistant conversation:

```text
Use gingiris-seo-geo. Our export question already has a help page and we can improve only one page this week. Map the buyer questions to that owner, draft the CSV section and list unverified behavior.
Separate evidence, assumptions and unverified items. Deliver a reviewable artifact; do not publish it.
```

<details>
<summary>Browse, try without permanent installation, or troubleshoot</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-seo-geo
```

The first command lists repository skills. The second prints a prompt and may download supporting files to a temporary folder; it does not perform the task. A remote assistant needs access to those materials. Installation defaults to the current project; add -g for user-level scope. If discovery fails, check the selected assistant, installation scope and session reload requirements. Installing does not connect platform accounts or authorize publication.

</details>

## 3. What the finished delivery looks like

**Deliverables：** Intent-to-page map; content briefs; technical priorities; citation evidence checks

> Existing export help page → tested CSV explanation → sample-export CTA. Keep one page owner; leave untested PDF support unclaimed.

This is a labeled teaching example, not a customer outcome. The linked case contains the supplied inputs, complete worked delivery and review criteria.

[**Read the complete worked case →**](examples/worked-example.md)

## 4. Case and decision rationale

The buyer needs a usable answer and a trustworthy test. Another URL would split ownership without adding a distinct question. A sample export supports a narrow behavior claim, not every file format or account tier.

The case shows both the proposed action and the inference we should not make. Use the reasoning with your own evidence; do not copy its fictional numbers into a real claim.

## 5. Acceptance before you use it

Confirm the existing owner; rerun the fixture export; remove untested capabilities; check visible links and canonical; compare like-for-like page/query data after a stated window.

- The output answers the requested decision and includes the actual artifact, not only a list of tasks.
- You can trace factual claims and see what remains unverified.
- A proposed experiment, publication or schedule stays labeled as proposed until executed and read back.

[Use the practical Skill evaluation guide](https://tools.gingiris.com/guides/ai-agent-skill-evaluation/)

## Workflow files and related skills

- [SKILL.md](SKILL.md) — the actual workflow instructions
- [2c adaptation](references/2c-adaptation.md)
- [comparison pages](references/comparison-pages.md)
- [content sop](references/content-sop.md)
- [geo evidence standard](references/geo-evidence-standard.md)

- [Technical SEO Audit and Monitoring](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-seo-patrol) — Inspect site health, search evidence and metadata issues, then separate verified findings from missing observations.
- [AI Search Citation Tracking](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-geo-cite) — Check whether selected AI answers cite your pages and prepare evidence-grounded improvements to those pages.
- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) — Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar.

---

If this helps you finish a real task, [give Gingiris Skills a star](https://github.com/Gingiris-1031/gingiris-skills). Share the task, the result and what was missing in an Issue; remove private material first.

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
