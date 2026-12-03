<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Open-Source Campaign Execution

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Prepare a concrete open-source campaign around a user task, working demo and evidence-backed distribution choices.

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-oss-marketing
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-oss-marketing
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-oss-marketing` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr-oss-marketing. Create a campaign for one real use case of our open-source tool. Verify the Web/CLI demo and prepare channel-specific drafts.
```

**Bring:** Repo and demo; user scenario; channel evidence; authorization. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Launch contract.
- Scenario content.
- Collection checks.
- Delivery ledger.

## Example

*Illustrative output; replace the sample context with your own.*

Scenario: complete one user task through CLI; keep the recorded result, source command and matching channel draft together.

## How this workflow approaches the task

### 1. Find the first useful task

Identify the developer and the result they should reach after installation. Inspect the example, documentation and prerequisites along that path.

### 2. Build the proof asset

Choose a runnable example, tutorial or scenario demonstration that makes the task concrete. Pair distribution copy with the same demonstrated capability.

### 3. Support adoption

Track questions, successful use and repeat contribution separately from attention metrics. Feed the observed friction back into the product and documentation.

**A useful checkpoint:** Scenario: complete one user task through CLI; keep the recorded result, source command and matching channel draft together.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [channels](references/channels.md)
- [preparation](references/preparation.md)
- [scenario campaigns](references/scenario-campaigns.md)
- [seo geo guide](references/seo-geo-guide.md)

Execution-oriented companion to the broader open-source-marketing-playbook; external posting remains a separate authorized action.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Open-Source Campaign Execution** | Prepare a concrete open-source campaign around a user task, working demo and evidence-backed distribution choices. |
| [Open-Source Launch Readiness](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/open-source-marketing-playbook) | Help non-technical maintainers assemble a usable launch packet and a post-launch contributor and user loop. |
| [GitHub README Writing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-readme) | Rewrite a repository introduction around a clear use case, a runnable first step and a verifiable expected result. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
