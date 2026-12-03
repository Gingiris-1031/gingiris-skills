<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Backlink Research and Outreach Planning

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Find relevant editorial, review and community opportunities and prepare a source-backed outreach plan.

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
npx -y skills use Gingiris-1031/gingiris-skills@gr-backlinks
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-backlinks
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-backlinks` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gr-backlinks. Identify relevant editorial opportunities for our developer tool. Check prior submissions, draft a factual pitch and separate suggested outreach from completed placements.
```

**Bring:** Website, target reader, linkable assets, existing backlink/submission history, hours and budget. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Opportunity shortlist.
- Relevance checks.
- Pitch drafts.
- Submission ledger.
- Measurement plan.

## Example

*Illustrative output; replace the sample context with your own.*

Outlet / audience fit / evidence asset / contact source / draft / submitted status / live URL / referral result.

## How this workflow approaches the task

### 1. Establish the observation window

Name the site, market, query set and collection dates. Distinguish available measurements from inaccessible sources before diagnosing performance.

### 2. Connect evidence to a page

Explain which reader intent or technical issue affects which URL. A keyword, citation or backlink is meaningful only in its page and audience context.

### 3. Prioritize and verify

Select the smallest useful content or technical change, state its expected signal and recheck after delivery. Keep crawlability, indexing and ranking as separate states.

**A useful checkpoint:** Outlet / audience fit / evidence asset / contact source / draft / submitted status / live URL / referral result.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [scripts/](scripts/): inspect prerequisites before running a helper.

Links do not guarantee rankings or AI citations. Wikipedia eligibility and editorial acceptance require independent checks; outreach is not automatic.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **Backlink Research and Outreach Planning** | Find relevant editorial, review and community opportunities and prepare a source-backed outreach plan. |
| [GitHub README Writing](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-readme) | Rewrite a repository introduction around a clear use case, a runnable first step and a verifiable expected result. |
| [Competitor Research Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook) | Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
