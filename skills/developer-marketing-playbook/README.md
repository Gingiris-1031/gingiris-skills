<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Developer Marketing

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Help developers reach a first useful result through documentation, demos, tutorials and relevant community distribution.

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
npx -y skills use Gingiris-1031/gingiris-skills@developer-marketing-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill developer-marketing-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `developer-marketing-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use developer-marketing-playbook. Our SDK attracts visits but few developers complete the quick start. Plan a documentation and demo-led acquisition test.
```

**Bring:** Product/API; developer task; quick start; budget. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Acquisition plan.
- Demo and content backlog.
- Activation checks.

## Example

*Illustrative output; replace the sample context with your own.*

Quick-start page → runnable example → first successful SDK response → event definition; prioritize the first observed failure.

## How this workflow approaches the task

### 1. Find the first useful task

Identify the developer and the result they should reach after installation. Inspect the example, documentation and prerequisites along that path.

### 2. Build the proof asset

Choose a runnable example, tutorial or scenario demonstration that makes the task concrete. Pair distribution copy with the same demonstrated capability.

### 3. Support adoption

Track questions, successful use and repeat contribution separately from attention metrics. Feed the observed friction back into the product and documentation.

**A useful checkpoint:** Quick-start page → runnable example → first successful SDK response → event definition; prioritize the first observed failure.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Focuses on acquisition assets. Use devrel-playbook for a longer-running developer program and its instrumentation.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Developer Marketing** | Help developers reach a first useful result through documentation, demos, tutorials and relevant community distribution. |
| [Developer Relations Operations](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/devrel-playbook) | Connect developer documentation, community activity and events to product adoption with a measurable program. |
| [GitHub README Writing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-readme) | Rewrite a repository introduction around a clear use case, a runnable first step and a verifiable expected result. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
