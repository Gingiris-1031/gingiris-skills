<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Jekyll Blog Publishing Workflow

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Prepare a source-backed blog article with Jekyll metadata, deliberate canonical links and the requested localization.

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-blog-post
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-blog-post
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-blog-post` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr-blog-post. Prepare a Jekyll post from these sources. Use our approved voice, identify the canonical URL and list localization and link checks before release.
```

**Bring:** Sources; audience; site config; voice; locales. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Article and frontmatter.
- Internal links.
- Localization checklist.
- Release review.

## Example

*Illustrative output; replace the sample context with your own.*

Article file + frontmatter + canonical decision + requested locale checklist; publication is recorded only after deployment readback.

## How this workflow approaches the task

### 1. Choose the reader payoff

Identify the specific question, decision or action the piece should help with. Match the source material to that purpose before choosing a format.

### 2. Produce the artifact

Write the requested draft or specification at a usable level of detail. Use source examples and a consistent voice; a list of topics is not a finished article.

### 3. Review the actual result

Check the promise against the body, the facts against their sources, and the format against the delivery surface. Publishing and measurement remain distinct tasks.

**A useful checkpoint:** Article file + frontmatter + canonical decision + requested locale checklist; publication is recorded only after deployment readback.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [writing voice iris](references/writing-voice-iris.md)

Site-specific workflow: inspect the actual repository first. It is not a generic one-click publisher for every CMS.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Jekyll Blog Publishing Workflow** | Prepare a source-backed blog article with Jekyll metadata, deliberate canonical links and the requested localization. |
| [AI Content Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops) | Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. |
| [Content Repurposing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill) | Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
