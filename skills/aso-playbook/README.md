<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# App Store Optimization Starter

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Review keywords, store copy, screenshots and ratings as a focused store-listing improvement plan.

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
npx -y skills use Gingiris-1031/gingiris-skills@aso-playbook
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill aso-playbook
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `aso-playbook` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use aso-playbook. Review our iOS listing for one locale. Prioritize a keyword and screenshot hypothesis and define how we evaluate the change.
```

**Bring:** Store URL; locale; query evidence; conversion data. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Keyword intent.
- Listing edits.
- Screenshot brief.
- Test plan.

## Example

*Illustrative output; replace the sample context with your own.*

Locale / query intent / current screenshot message / one proposed variant / comparison window / result or inconclusive.

## How this workflow approaches the task

### 1. Align discovery with the product

Identify the locale, search intent and user task promised by the listing or creator asset. Check that the app can deliver that promise.

### 2. Design one focused variant

Choose a listing message, screenshot or acquisition test with a clear hypothesis. Keep the comparison narrow enough to interpret.

### 3. Measure the whole path

Separate exposure, store visits, installs and activation. Use the appropriate denominator at each step before judging the test.

**A useful checkpoint:** Locale / query intent / current screenshot message / one proposed variant / comparison window / result or inconclusive.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.

Listing-focused starter; use gr-aso for a broader app cold-start plan that also considers creator distribution.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **App Store Optimization Starter** | Review keywords, store copy, screenshots and ratings as a focused store-listing improvement plan. |
| [App Discovery and Cold-Start Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-aso) | Connect store optimization, localization and creator distribution in a bounded app cold-start plan. |
| [Mobile App Growth](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-aso-growth) | Connect app-store positioning with creator-led acquisition and activation measurement. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
