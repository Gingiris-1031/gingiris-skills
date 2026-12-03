<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Open-Source Growth Attribution

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Reconstruct a repository’s growth timeline and representative content from public evidence, with explicit attribution limits.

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
npx -y skills use Gingiris-1031/gingiris-skills@oss-growth-attribution
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill oss-growth-attribution
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `oss-growth-attribution` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use oss-growth-attribution. Reconstruct this repo’s first three months. Align star spikes with original launch posts, label inference and list channels you searched without finding evidence.
```

**Bring:** Repository and product URLs, analysis window, channels of interest and any first-party traffic records. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Stage timeline.
- Original content links.
- Evidence grades.
- Modeled ranges.
- Next-stage research and measurement plan.

## Example

*Illustrative output; replace the sample context with your own.*

Observed: dated post and star spike → inferred: possible amplification → unknown: attributable installs without referral logs.

## How this workflow approaches the task

### 1. Frame the decision

Choose the user task, comparison stage and decision the research must support. A broad topic becomes a bounded question before collecting more sources.

### 2. Build the evidence

Keep observations, source dates and interpretations separate. Use alternative explanations to decide which missing fact is worth investigating next.

### 3. Make the handoff

Turn the finding into an experiment, a requirement or a follow-up task with an observable check. Preserve unresolved questions beside the recommendation.

**A useful checkpoint:** Observed: dated post and star spike → inferred: possible amplification → unknown: attributable installs without referral logs.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [api playbook](references/api-playbook.md)
- [attribution model](references/attribution-model.md)
- [evidence schema](references/evidence-schema.md)

Temporal correlation is not exact causal attribution. Public absence does not prove that a channel was unused.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Open-Source Growth Attribution** | Reconstruct a repository’s growth timeline and representative content from public evidence, with explicit attribution limits. |
| [Competitor Research Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook) | Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment. |
| [GitHub README Writing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-readme) | Rewrite a repository introduction around a clear use case, a runnable first step and a verifiable expected result. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
