<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Content Repurposing

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice.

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-social-distill
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-social-distill
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-social-distill` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr-social-distill. Turn this article into one English LinkedIn post. Explain the useful takeaway before linking the blog; keep third-party experiences attributed to their original author.
```

**Bring:** Source text or URL, requested channels, language, reader and approved voice samples. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Requested platform drafts.
- Source links.
- Adaptation notes.
- Optional carousel or image brief.

## Example

*Illustrative output; replace the sample context with your own.*

Source: a product guide with a tested export example.

LinkedIn: explain the buyer's export problem and the tested solution.

X: isolate one practical detail and keep its source link.

Visual brief: show the actual export steps; do not invent a product screenshot.

## How this workflow approaches the task

### 1. Choose the reader payoff

Identify the specific question, decision or action the piece should help with. Match the source material to that purpose before choosing a format.

### 2. Produce the artifact

Write the requested draft or specification at a usable level of detail. Use source examples and a consistent voice; a list of topics is not a finished article.

### 3. Review the actual result

Check the promise against the body, the facts against their sources, and the format against the delivery surface. Publishing and measurement remain distinct tasks.

**A useful checkpoint:** Original claim + date → reader-facing explanation → practical takeaway → source link. A carousel outline remains an outline until rendered.

## See the complete example

[Open the input brief, editorial decisions and finished output](examples/worked-example.md). This shows the level of detail to ask for—not only the names of the deliverables.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

This workflow starts from supplied material; it does not replace a monthly content strategy or publish automatically.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Content Repurposing** | Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice. |
| [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) | Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. |
| [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) | Build a reusable voice guide from original writing, speech and the author’s own corrections. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
