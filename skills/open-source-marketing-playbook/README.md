<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Open-Source Launch Readiness

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Help non-technical maintainers assemble a usable launch packet and a post-launch contributor and user loop.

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
npx -y skills use Gingiris-1031/gingiris-skills@open-source-marketing-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill open-source-marketing-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `open-source-marketing-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use open-source-marketing-playbook. Review whether this project is ready for public discovery. List missing documentation, a first-use demo and a manageable launch-week plan.
```

**Bring:** Repository status; license; setup path; maintainer capacity. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Readiness checklist.
- Launch packet.
- Week-one plan.
- Contributor follow-up.

## Example

*Illustrative output; replace the sample context with your own.*

Readiness item: a new user can install and finish the example; missing setup instructions block promotion until repaired.

## How this workflow approaches the task

### 1. Find the first useful task

Identify the developer and the result they should reach after installation. Inspect the example, documentation and prerequisites along that path.

### 2. Build the proof asset

Choose a runnable example, tutorial or scenario demonstration that makes the task concrete. Pair distribution copy with the same demonstrated capability.

### 3. Support adoption

Track questions, successful use and repeat contribution separately from attention metrics. Feed the observed friction back into the product and documentation.

**A useful checkpoint:** Readiness item: a new user can install and finish the example; missing setup instructions block promotion until repaired.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [iris oss field notes](references/iris-oss-field-notes.md)

Starts with readiness and packaging; use gr-oss-marketing for one scenario campaign or github-stars-playbook for a bounded sprint.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Open-Source Launch Readiness** | Help non-technical maintainers assemble a usable launch packet and a post-launch contributor and user loop. |
| [Open-Source Campaign Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-oss-marketing) | Prepare a concrete open-source campaign around a user task, working demo and evidence-backed distribution choices. |
| [GitHub Growth Sprint](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/github-stars-playbook) | Plan a bounded repository discovery sprint using README readiness, relevant channels and downstream activation checks. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
