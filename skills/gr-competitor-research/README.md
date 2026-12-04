<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Competitor Research Playbook

[中文](README.zh-CN.md) · [Complete case](examples/worked-example.md) · [All skills](https://tools.gingiris.com/skills/)

Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment.

## 1. When this helps

A fictional developer tool wants to copy a larger competitor’s launch strategy. The available material includes an early setup tutorial, a current customer-logo page and an undated traffic chart. The decision is which single asset to build first, not who has the biggest audience.

Choose a named decision and time window. A general company profile is not the same as reconstructing an early acquisition path.

## 2. Your inputs and first request

**Bring：** Your product, buyer, market, stage, decision, competitor URLs and research budget.

Start with the materials you have. Ask the assistant to identify missing evidence before it fills a gap with assumptions.

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s competitor-research-playbook
```

Run in a terminal with Node.js/npm; select your assistant. Then send this task in the assistant conversation:

```text
Use competitor-research-playbook. Compare our launch-stage SaaS with one relevant competitor’s earliest available content. Separate observed facts from inference and propose a test we can run this week.
Separate evidence, assumptions and unverified items. Deliver a reviewable artifact; do not publish it.
```

<details>
<summary>Browse, try without permanent installation, or troubleshoot</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@competitor-research-playbook
```

The first command lists repository skills. The second prints a prompt and may download supporting files to a temporary folder; it does not perform the task. A remote assistant needs access to those materials. Installation defaults to the current project; add -g for user-level scope. If discovery fails, check the selected assistant, installation scope and session reload requirements. Installing does not connect platform accounts or authorize publication.

</details>

## 3. What the finished delivery looks like

**Deliverables：** Benchmark rationale; historical timeline; evidence register; counterevidence; action card

> Early setup tutorial → borrow the runnable-task format. Current customer logos → do not infer early payment. One experiment → ask a matching developer to run the guide.

This is a labeled teaching example, not a customer outcome. The linked case contains the supplied inputs, complete worked delivery and review criteria.

[**Read the complete worked case →**](examples/worked-example.md)

## 4. Case and decision rationale

The transferable unit is the job and proof format, not the competitor’s scale. Contradictory or missing evidence changes the proposed asset.

The case shows both the proposed action and the inference we should not make. Use the reasoning with your own evidence; do not copy its fictional numbers into a real claim.

## 5. Acceptance before you use it

Every real observation needs its original URL, date and scope. Separate logos, usage and payment. Deliver a source ledger, a rejected inference and one experiment the team can actually run.

- The output answers the requested decision and includes the actual artifact, not only a list of tasks.
- You can trace factual claims and see what remains unverified.
- A proposed experiment, publication or schedule stays labeled as proposed until executed and read back.

[Use the practical Skill evaluation guide](https://tools.gingiris.com/guides/ai-agent-skill-evaluation/)

## Workflow files and related skills

- [SKILL.md](SKILL.md) — the actual workflow instructions
- [decision review](references/decision-review.md)
- [early customer evidence](references/early-customer-evidence.md)
- [history](references/history.md)
- [podcast evidence](references/podcast-evidence.md)

- [Competitor Analysis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor) — Run a focused competitor scan and connect the findings to customer hypotheses and a concrete next decision.
- [Open-Source Growth Attribution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/oss-growth-attribution) — Reconstruct a repository’s growth timeline and representative content from public evidence, with explicit attribution limits.
- [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) — Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar.

---

If this helps you finish a real task, [give Gingiris Skills a star](https://github.com/Gingiris-1031/gingiris-skills). Share the task, the result and what was missing in an Issue; remove private material first.

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
