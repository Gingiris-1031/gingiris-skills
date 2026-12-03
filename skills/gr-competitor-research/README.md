<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Competitor Research Playbook

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment.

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
npx -y skills use Gingiris-1031/gingiris-skills@competitor-research-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill competitor-research-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `competitor-research-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use competitor-research-playbook. Compare our launch-stage SaaS with one relevant competitor’s earliest available content. Separate observed facts from inference and propose a test we can run this week.
```

**Bring:** Your product, buyer, market, stage, decision, competitor URLs and research budget. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Benchmark rationale.
- Historical timeline.
- Evidence register.
- Counterevidence.
- Action card.

## Example

*Illustrative output; replace the sample context with your own.*

| Finding | Evidence | Decision |
|---|---|---|
| Early content addressed a buyer's setup problem | Dated original posts within the selected launch window | Test one setup guide for our buyer |
| A customer logo appears on today's site | Current homepage only | Do not classify it as an early paying customer |

## How this workflow approaches the task

### 1. Frame the decision

Choose the user task, comparison stage and decision the research must support. A broad topic becomes a bounded question before collecting more sources.

### 2. Build the evidence

Keep observations, source dates and interpretations separate. Use alternative explanations to decide which missing fact is worth investigating next.

### 3. Make the handoff

Turn the finding into an experiment, a requirement or a follow-up task with an observable check. Preserve unresolved questions beside the recommendation.

**A useful checkpoint:** Claim: early blog focused on a buyer task → dated URLs and sampling window → transferability check → one trial topic, not a copied calendar.

## See the complete example

[Open the input brief, editorial decisions and finished output](examples/worked-example.md). This shows the level of detail to ask for—not only the names of the deliverables.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [decision review](references/decision-review.md)
- [early customer evidence](references/early-customer-evidence.md)
- [history](references/history.md)
- [podcast evidence](references/podcast-evidence.md)

Customer logos do not prove payment; earliest archives do not prove the first launch. gr-competitor-research is a maintained compatibility name.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Competitor Research Playbook** | Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment. |
| [Competitor Analysis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor) | Run a focused competitor scan and connect the findings to customer hypotheses and a concrete next decision. |
| [Open-Source Growth Attribution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/oss-growth-attribution) | Reconstruct a repository’s growth timeline and representative content from public evidence, with explicit attribution limits. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
