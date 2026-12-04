<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Product Launch Strategy

[中文](README.zh-CN.md) · [Complete case](examples/worked-example.md) · [All skills](https://tools.gingiris.com/skills/)

Choose a launch path that fits the buyer, then organize preparation, delivery and activation follow-up.

## 1. When this helps

A fictional developer tool can generate a sample report. The team has a polished announcement but no clean-start installation test or support owner. It has one week to prepare a focused launch.

This organizes readiness and distribution. It does not promise a platform rank or authorize community posting.

## 2. Your inputs and first request

**Bring：** Product; audience; readiness; launch window; resources

Start with the materials you have. Ask the assistant to identify missing evidence before it fills a gap with assumptions.

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-launch
```

Run in a terminal with Node.js/npm; select your assistant. Then send this task in the assistant conversation:

```text
Use gingiris-launch. Plan the launch of our developer tool. Evaluate Product Hunt fit and define the first useful user action after signup.
Separate evidence, assumptions and unverified items. Deliver a reviewable artifact; do not publish it.
```

<details>
<summary>Browse, try without permanent installation, or troubleshoot</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-launch
```

The first command lists repository skills. The second prints a prompt and may download supporting files to a temporary folder; it does not perform the task. A remote assistant needs access to those materials. Installation defaults to the current project; add -g for user-level scope. If discovery fails, check the selected assistant, installation scope and session reload requirements. Installing does not connect platform accounts or authorize publication.

</details>

## 3. What the finished delivery looks like

**Deliverables：** Channel decision; preparation timeline; launch assets; activation follow-up

> One-week launch plan: clean-start test → task-led README and announcement → one relevant community → review first-run completions and blockers.

This is a labeled teaching example, not a customer outcome. The linked case contains the supplied inputs, complete worked delivery and review criteria.

[**Read the complete worked case →**](examples/worked-example.md)

## 4. Case and decision rationale

The launch tells a story the product can currently demonstrate. Distribution follows readiness and audience fit rather than an assumed platform ranking outcome.

The case shows both the proposed action and the inference we should not make. Use the reasoning with your own evidence; do not copy its fictional numbers into a real claim.

## 5. Acceptance before you use it

Another person completes the sample; links resolve; the promise matches the build; public posting is separately authorized; the review distinguishes reach from use.

- The output answers the requested decision and includes the actual artifact, not only a list of tasks.
- You can trace factual claims and see what remains unverified.
- A proposed experiment, publication or schedule stays labeled as proposed until executed and read back.

[Use the practical Skill evaluation guide](https://tools.gingiris.com/guides/ai-agent-skill-evaluation/)

## Workflow files and related skills

- [SKILL.md](SKILL.md) — the actual workflow instructions
- [podcast evidence](references/podcast-evidence.md)

- [Product Hunt Execution Checklist](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ph-launch) — Prepare launch assets, maker copy, responsibilities and follow-up for a scoped Product Hunt launch.
- [Go-to-Market Positioning and Channel Plan](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/go-to-market-playbook) — Connect the target buyer, category, differentiator and channel choices in a reusable launch strategy brief.

---

If this helps you finish a real task, [give Gingiris Skills a star](https://github.com/Gingiris-1031/gingiris-skills). Share the task, the result and what was missing in an Issue; remove private material first.

[Gingiris](https://gingiris.com) · [MIT](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
