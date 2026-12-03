<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# X and Social Account Operations

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Manage source-backed drafts, authorized publishing checks and measured follow-up for a social account.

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
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-twitter-agent-ops
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gingiris-twitter-agent-ops
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gingiris-twitter-agent-ops` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gingiris-twitter-agent-ops. Prepare one X post from my original note and check its factual claims. If publication is authorized, verify the target account and read back the result.
```

**Bring:** Target account, source material, language, format, authorization scope and analysis window. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Reviewed draft.
- Media readiness checklist.
- Publication receipt when authorized.
- Measurement and recovery notes.

## Example

*Illustrative output; replace the sample context with your own.*

Draft ready → media ready → account confirmed → submission receipt → public readback; failed or unknown delivery stays unresolved.

## How this workflow approaches the task

### 1. Match the participant and task

Start with the audience, member or creator you need to reach and the useful action you can support. Avoid selecting a program only because it is popular.

### 2. Specify the collaboration

Define the brief, support, compensation where relevant, rights and review responsibility. Make the expected contribution understandable to both sides.

### 3. Close the feedback loop

Record delivery and relevant participant response. Use observed questions and repeat participation to improve the next brief or activity.

**A useful checkpoint:** Draft ready → media ready → account confirmed → submission receipt → public readback; failed or unknown delivery stays unresolved.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [three platform visual publishing](references/three-platform-visual-publishing.md)
- [voice and format](references/voice-and-format.md)

A draft does not require analytics credentials. A proposed schedule does not create automation; live posting needs platform access.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **X and Social Account Operations** | Manage source-backed drafts, authorized publishing checks and measured follow-up for a social account. |
| [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill) | Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice. |
| [Brand Voice Calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration) | Build a reusable voice guide from original writing, speech and the author’s own corrections. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)

## 2.4.0: execution checks and bilingual visuals

Adds G1–G4 preflight, runnable offline checks, failure recovery and source-scoped defaults. `-s gingiris-twitter-agent-ops` selects this skill; omitting the selector opens repository selection rather than necessarily installing everything. English and Chinese visuals translate explanatory labels and footer text independently.

[Workflow visual](assets/workflow.en.svg) · [Pre-publish checks](references/pre-publish-gates.md) · [Changelog](CHANGELOG.md)
