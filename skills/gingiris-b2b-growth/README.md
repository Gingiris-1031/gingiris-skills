<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# B2B Growth Strategy

[中文](README.zh-CN.md) · [Complete case](examples/worked-example.md) · [All skills](https://tools.gingiris.com/skills/)

Diagnose pricing, buyer urgency and product adoption before choosing a product-led or sales-led motion.

## 1. When this helps

A fictional team reports more trials but an unchanged number of paid accounts and proposes a discount. Only one cohort export is available, so the reported trend cannot be verified. Support notes suggest that importing the first dataset may be a blocker.

This is a growth-motion diagnosis. A forecast or pricing recommendation is not proof of willingness to pay.

## 2. Your inputs and first request

**Bring：** Buyer; price; sales cycle; activation and retention evidence

Start with the materials you have. Ask the assistant to identify missing evidence before it fills a gap with assumptions.

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-b2b-growth
```

Run in a terminal with Node.js/npm; select your assistant. Then send this task in the assistant conversation:

```text
Use gingiris-b2b-growth. Our team reports more trials but an unchanged paid-account count. Using the supplied cohort, diagnose the first activation blocker and compare self-service with an optional assisted-first-import experiment. Do not infer revenue or a trend from one cohort.
Separate evidence, assumptions and unverified items. Deliver a reviewable artifact; do not publish it.
```

<details>
<summary>Browse, try without permanent installation, or troubleshoot</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-b2b-growth
```

The first command lists repository skills. The second prints a prompt and may download supporting files to a temporary folder; it does not perform the task. A remote assistant needs access to those materials. Installation defaults to the current project; add -g for user-level scope. If discovery fails, check the selected assistant, installation scope and session reload requirements. Installing does not connect platform accounts or authorize publication.

</details>

## 3. What the finished delivery looks like

**Deliverables：** Constraint diagnosis; PLG/SLG trade-offs; pricing questions; next experiment

> Teaching cohort: 40 trials → 12 imports → 8 first reports → 4 paid accounts. Diagnose the import gap, test optional assisted activation, and keep support cost visible.

This is a labeled teaching example, not a customer outcome. The linked case contains the supplied inputs, complete worked delivery and review criteria.

[**Read the complete worked case →**](examples/worked-example.md)

## 4. Case and decision rationale

Discounting before observing activation could mask an unresolved product task. The support offer tests a concrete blocker while preserving pricing and buyer consent.

The case shows both the proposed action and the inference we should not make. Use the reasoning with your own evidence; do not copy its fictional numbers into a real claim.

## 5. Acceptance before you use it

Recalculate each denominator; define trial age; identify missing channel mix; separate a paid account from revenue; label the proposal as unrun until actual receipts exist.

- The output answers the requested decision and includes the actual artifact, not only a list of tasks.
- You can trace factual claims and see what remains unverified.
- A proposed experiment, publication or schedule stays labeled as proposed until executed and read back.

[Use the practical Skill evaluation guide](https://tools.gingiris.com/guides/ai-agent-skill-evaluation/)

## Workflow files and related skills

- [SKILL.md](SKILL.md) — the actual workflow instructions
- [deal execution](references/deal-execution.md)
- [podcast evidence](references/podcast-evidence.md)

- [B2B Growth and First-Sale Diagnosis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-b2b-growth) — Diagnose buyer, pricing, delivery and activation constraints before choosing a product-led or sales-led motion.
- [Product-Led Growth Measurement](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/plg-playbook) — Evaluate self-serve onboarding, activation and pricing using a verified Web or CLI measurement path.

---

If this helps you finish a real task, [give Gingiris Skills a star](https://github.com/Gingiris-1031/gingiris-skills). Share the task, the result and what was missing in an Issue; remove private material first.

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
