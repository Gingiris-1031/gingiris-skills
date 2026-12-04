<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# AI Content Operations

[中文](README.zh-CN.md) · [Complete case](examples/worked-example.md) · [All skills](https://tools.gingiris.com/skills/)

Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar.

## 1. When this helps

A fictional voice-assistant team has six editorial hours a week. The buyer is an operations lead planning a reception pilot. The product team can demonstrate request capture but has not verified every handoff integration. The content must help the buyer specify a pilot without inventing product behavior.

Use a repurposing workflow when the source article already exists and only channel adaptation is needed.

## 2. Your inputs and first request

**Bring：** Product and competitor URLs, reader, desired action, source material and weekly capacity.

Start with the materials you have. Ask the assistant to identify missing evidence before it fills a gap with assumptions.

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gr-ai-content-ops
```

Run in a terminal with Node.js/npm; select your assistant. Then send this task in the assistant conversation:

```text
Use gr-ai-content-ops. Using the supplied buyer question and task-led demo as a format reference, create one complete blog, a native LinkedIn draft and a four-week plan within six hours per week. Mark product and search evidence still missing.
Separate evidence, assumptions and unverified items. Deliver a reviewable artifact; do not publish it.
```

<details>
<summary>Browse, try without permanent installation, or troubleshoot</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gr-ai-content-ops
```

The first command lists repository skills. The second prints a prompt and may download supporting files to a temporary folder; it does not perform the task. A remote assistant needs access to those materials. Installation defaults to the current project; add -g for user-level scope. If discovery fails, check the selected assistant, installation scope and session reload requirements. Installing does not connect platform accounts or authorize publication.

</details>

## 3. What the finished delivery looks like

**Deliverables：** Audience and angle brief; SEO/GEO page intent; full drafts; visual briefs; calendar and review ledger

> One buyer question → a complete handoff guide, native LinkedIn draft, visual brief and four-week plan. The case includes the full copy, not only topic titles.

This is a labeled teaching example, not a customer outcome. The linked case contains the supplied inputs, complete worked delivery and review criteria.

[**Read the complete worked case →**](examples/worked-example.md)

## 4. Case and decision rationale

The blog gives the buyer a decision tool. The social post explains a concrete tension before linking to it. A monthly plan reuses the same question while leaving room for observed reader feedback.

The case shows both the proposed action and the inference we should not make. Use the reasoning with your own evidence; do not copy its fictional numbers into a real claim.

## 5. Acceptance before you use it

The full draft answers the promised question; no fictional integration is claimed; keyword demand remains a hypothesis; the CTA matches the buyer task; each week fits the stated capacity and has an observable review signal.

- The output answers the requested decision and includes the actual artifact, not only a list of tasks.
- You can trace factual claims and see what remains unverified.
- A proposed experiment, publication or schedule stays labeled as proposed until executed and read back.

[Use the practical Skill evaluation guide](https://tools.gingiris.com/guides/ai-agent-skill-evaluation/)

## Workflow files and related skills

- [SKILL.md](SKILL.md) — the actual workflow instructions
- [audience first](references/audience-first.md)
- [channels](references/channels.md)
- [competitor content](references/competitor-content.md)
- [delivery](references/delivery.md)

- [Competitor Research Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook) — Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment.
- [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill) — Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice.
- [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) — Build a reusable voice guide from original writing, speech and the author’s own corrections.

---

If this helps you finish a real task, [give Gingiris Skills a star](https://github.com/Gingiris-1031/gingiris-skills). Share the task, the result and what was missing in an Issue; remove private material first.

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
