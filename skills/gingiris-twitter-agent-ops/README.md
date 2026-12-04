<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# X and Social Account Operations

[中文](README.zh-CN.md) · [Complete case](examples/worked-example.md) · [All skills](https://tools.gingiris.com/skills/)

Manage source-backed drafts, authorized publishing checks and measured follow-up for a social account.

## 1. When this helps

A fictional founder supplies a product note: in a small usability session, some participants did not find the export action. The label has been changed, but the change has not been retested. The request is one draft, not publication.

Use this for an account workflow. A single draft does not require publishing credentials or create a recurring job.

## 2. Your inputs and first request

**Bring：** Target account, source material, language, format, authorization scope and analysis window.

Start with the materials you have. Ask the assistant to identify missing evidence before it fills a gap with assumptions.

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-twitter-agent-ops
```

Run in a terminal with Node.js/npm; select your assistant. Then send this task in the assistant conversation:

```text
Use gingiris-twitter-agent-ops. Turn the supplied observation into one concise X draft. Check its factual claims, suggest a privacy-safe visual and prepare a reply to someone asking whether the change worked. Draft only.
Separate evidence, assumptions and unverified items. Deliver a reviewable artifact; do not publish it.
```

<details>
<summary>Browse, try without permanent installation, or troubleshoot</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-twitter-agent-ops
```

The first command lists repository skills. The second prints a prompt and may download supporting files to a temporary folder; it does not perform the task. A remote assistant needs access to those materials. Installation defaults to the current project; add -g for user-level scope. If discovery fails, check the selected assistant, installation scope and session reload requirements. Installing does not connect platform accounts or authorize publication.

</details>

## 3. What the finished delivery looks like

**Deliverables：** Reviewed draft; media readiness checklist; publication receipt when authorized; measurement and recovery notes

> “We renamed ‘More’ to ‘Export CSV’ after three of five test participants needed help finding export. We haven’t retested it yet.” The invented teaching numbers are clearly marked; no conversion win is claimed.

This is a labeled teaching example, not a customer outcome. The linked case contains the supplied inputs, complete worked delivery and review criteria.

[**Read the complete worked case →**](examples/worked-example.md)

## 4. Case and decision rationale

A useful observation is enough for a post. The writing stays specific without inventing a success metric or exposing participants.

The case shows both the proposed action and the inference we should not make. Use the reasoning with your own evidence; do not copy its fictional numbers into a real claim.

## 5. Acceptance before you use it

The draft stands alone; each number has a permitted source; no effect is implied before retest; current weighted length is checked before sending; the receipt is not fabricated.

- The output answers the requested decision and includes the actual artifact, not only a list of tasks.
- You can trace factual claims and see what remains unverified.
- A proposed experiment, publication or schedule stays labeled as proposed until executed and read back.

[Use the practical Skill evaluation guide](https://tools.gingiris.com/guides/ai-agent-skill-evaluation/)

## Workflow files and related skills

- [SKILL.md](SKILL.md) — the actual workflow instructions
- [three platform visual publishing](references/three-platform-visual-publishing.md)
- [voice and format](references/voice-and-format.md)

- [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill) — Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice.
- [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) — Build a reusable voice guide from original writing, speech and the author’s own corrections.
- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) — Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar.

---

If this helps you finish a real task, [give Gingiris Skills a star](https://github.com/Gingiris-1031/gingiris-skills). Share the task, the result and what was missing in an Issue; remove private material first.

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
