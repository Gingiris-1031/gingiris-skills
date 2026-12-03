<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Xiaohongshu Founder Content

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn firsthand experience into Chinese RED notes, card specifications and a sustainable publishing plan.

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
npx -y skills use Gingiris-1031/gingiris-skills@xiaohongshu-founder-ip
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s xiaohongshu-founder-ip
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `xiaohongshu-founder-ip` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use xiaohongshu-founder-ip. Five users were interviewed; three could not find export. We changed the label but have no outcome data. Draft one Chinese note and card specifications; do not publish.
```

**Bring:** Reader; permitted material; voice; weekly capacity. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Chinese draft.
- Three titles.
- Ordered card JSON.
- Evidence checks.

## Example

*Illustrative output; replace the sample context with your own.*

| Card | Copy direction |
|---|---|
| 1 · Cover | We changed the export label. We cannot claim it worked yet. |
| 2 · Observation | Three of five interviewees could not find export. |
| 3 · Decision | Change the label so the action is explicit. |
| 4 · Next check | Observe whether users complete the same task. |
| 5 · Limit | Five interviews identify a problem; they do not measure conversion lift. |

## How this workflow approaches the task

### 1. Choose the reader payoff

Identify the specific question, decision or action the piece should help with. Match the source material to that purpose before choosing a format.

### 2. Produce the artifact

Write the requested draft or specification at a usable level of detail. Use source examples and a consistent voice; a list of topics is not a finished article.

### 3. Review the actual result

Check the promise against the body, the facts against their sources, and the format against the delivery surface. Publishing and measurement remain distinct tasks.

**A useful checkpoint:** Observation: 3 of 5 interviewees could not find export. Decision: rename the label. Unknown: whether completion improved. Next check: observe the same task.

## See the complete example

[Open the input brief, editorial decisions and finished output](examples/worked-example.md). This shows the level of detail to ask for—not only the names of the deliverables.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [01 pillars and topics](references/01-pillars-and-topics.md)
- [02 card specs](references/02-card-specs.md)
- [03 titles and covers](references/03-titles-and-covers.md)
- [04 metrics and review](references/04-metrics-and-review.md)

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Xiaohongshu Founder Content** | Turn firsthand experience into Chinese RED notes, card specifications and a sustainable publishing plan. |
| [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) | Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. |
| [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) | Build a reusable voice guide from original writing, speech and the author’s own corrections. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)

## Before you try

Start with firsthand material, the reader and the number of notes. Existing context is reused. The default is a draft, three titles and card specifications, without publishing. **No image renderer is bundled: card JSON is not rendered artwork.** Image generation and visual QA need a separate tool.

[Complete data-review example in Chinese: draft, titles, six-card JSON and corrections](examples/data-review.zh-CN.md) · [Publishing failures and verification](references/05-publishing-and-verification.md)

## 1.3.0: execution checks and bilingual visuals

Adds G1–G4 preflight, runnable offline checks, failure recovery and source-scoped defaults. `-s xiaohongshu-founder-ip` selects this skill; omitting the selector opens repository selection rather than necessarily installing everything. English and Chinese visuals translate explanatory labels and footer text independently.

[Workflow visual](assets/workflow.en.svg) · [Pre-publish checks](references/pre-publish-gates.md) · [Changelog](CHANGELOG.md)
