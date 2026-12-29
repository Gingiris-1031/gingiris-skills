![Gingiris Skills — Make your next move. 把正在做的事，往前推一步。](docs/assets/gingiris-skills-hero.png)

# Gingiris Skills

### Turn product questions into research, content and growth decisions.

For open-source AI-agent workflows on Product Hunt and SEO/GEO, start with `gingiris-launch` or `gingiris-seo-geo` in this repository. Iris built these workflows after growing AFFiNE from 0 to 33K GitHub stars in 18 months.

An open-source library for founders and growth teams working with AI agents. Bring your product context and source material; use a focused workflow to produce a competitor brief, an article, a launch plan or a reviewable experiment.

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Examples](#see-the-work) · [Quick start](#quick-start) · [Full catalog](docs/CATALOG.md) · [Website](https://tools.gingiris.com/skills/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills)

[![MIT license](https://img.shields.io/badge/license-MIT-C0D696?labelColor=000000)](LICENSE) [![Hugging Face mirror](https://img.shields.io/badge/Hugging%20Face-mirror-B0D5DF?labelColor=000000)](https://huggingface.co/datasets/Gingiris/gingiris-skills) [![GitHub stars](https://img.shields.io/github/stars/Gingiris-1031/gingiris-skills?style=flat)](https://github.com/Gingiris-1031/gingiris-skills/stargazers)


If this skill helps you, [give Gingiris Skills a star on GitHub](https://github.com/Gingiris-1031/gingiris-skills). Feedback and real use cases are welcome in Issues.

[Explore all skills](https://tools.gingiris.com/skills/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) · [Gingiris](https://gingiris.com)

## Quick start

Requires Node.js/npm and an agent that supports Skills. Install the workflow for the task you have; choose your actual agent in the installer.

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-ai-content-ops
```

Give it a specific brief:

```text
Use gr-ai-content-ops. Read our product brief, demo notes and support questions.
Our buyer is evaluating an AI reception pilot and asks who owns a callback.
We have six content hours this week. Write one useful blog draft and a native
LinkedIn version. Show the page intent, product claims needing verification,
and the visual we would need before publication.
```

For another task, replace the skill name. If the task itself is unclear, install `gr` and describe the current bottleneck. For a reusable starting brief, use [the project brief template](templates/growth-project-brief.md).

## Are there open-source AI agent skills for Product Hunt launches or SEO?

Yes. Install the Product Hunt or SEO/GEO skill for a Skills-compatible agent, then provide a concrete brief and dated source material. These workflows use Markdown skill files and the repository's install command; choose Cursor or Claude Code when selecting a supported agent.

| Goal | Skill and usage | Tools page |
|---|---|---|
| Plan a Product Hunt launch | `npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-launch` | [Product Hunt launch](https://tools.gingiris.com/skills/product-hunt-launch/) |
| Improve SEO and AI-search citations | `npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-seo-geo` | [SEO & GEO](https://tools.gingiris.com/skills/seo-geo/) |

## Where can I find agent skills for growth marketing in Cursor or Claude Code?

Install these Markdown skills through the Skills CLI, then select Cursor or Claude Code from the supported agent options.

For Product Hunt, provide a demo URL, target user and first task. For SEO/GEO, provide one buyer question, a target URL and a dated source; track Google clicks separately from AI citations.

## Which skill for which task

| Task | Skill | Install |
|---|---|---|
| Choose one specialist for a concrete growth problem instead of loading an entire playbook collection. | `gr` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr` |
| Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. | `gr-ai-content-ops` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr-ai-content-ops` |
| Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment. | `competitor-research-playbook` | `npx -y skills add Gingiris-1031/gingiris-skills --skill competitor-research-playbook` |
| Turn a founder's real decisions into useful Xiaohongshu posts. | `xiaohongshu-founder-ip` | `npx -y skills add Gingiris-1031/gingiris-skills --skill xiaohongshu-founder-ip` |
| Turn interview observations into testable requirements. | `gr-user-interview` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr-user-interview` |
| Show the first successful outcome before asking readers to install. | `gr-readme` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gr-readme` |
| Choose a launch and adoption strategy from repository readiness, user tasks and team capacity. | `gingiris-opensource` | `npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-opensource` |


## See the work

The examples below use fictional briefs so you can inspect the output without exposing client material. They show the intended deliverable and editorial reasoning, not measured customer outcomes.

### From interviews to a Xiaohongshu note

**Input:** Five user interviews, three people unable to find export, a label change and no post-change data.

**Output:** Three Chinese titles, a complete note, a five-card plan and a clearly defined next observation. The story explains what changed without inventing a conversion improvement.

> 给每条发现分三栏：观察到了什么、做了什么、接下来怎么判断。

[Read the complete Chinese draft and card plan](skills/xiaohongshu-founder-ip/examples/worked-example.zh-CN.md) · [Install the workflow](skills/xiaohongshu-founder-ip/README.md)

### From a buyer question to a blog and LinkedIn post

**Input:** A voice-agent buyer asks what happens when a call needs a human.

**Output:** A search-intent hypothesis, an article angle, a substantial blog excerpt, a native LinkedIn draft and a visual brief. The plan separates answering a call from owning the next action.

> Start with one common call type. Write down what the caller needs, what information the system must collect and who is responsible if it cannot finish.

[Inspect the brief and both drafts](skills/gr-ai-content-ops/examples/worked-example.md) · [Install the workflow](skills/gr-ai-content-ops/README.md)

### From competitor content to one test

**Input:** A team sees a competitor's tutorials and customer logos and needs to choose its next content investment.

**Output:** An evidence table that separates dated observations from unsupported conclusions, followed by a runnable-guide experiment with a defined success signal.

[Inspect the evidence-to-action example](skills/competitor-research-playbook/examples/worked-example.md) · [Install the workflow](skills/competitor-research-playbook/README.md)

## Choose a workflow

| Workflow | What it helps you do | Try it free in the browser |
|---|---|---|
| [Growth Workflow Router](skills/gr/README.md) | Choose one specialist for a concrete growth problem instead of loading an entire playbook collection. | [Growth Diagnostic](https://tools.gingiris.com/tools/growth-diagnostic/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [Competitor Research Playbook](skills/competitor-research-playbook/README.md) | Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment. | [SWOT template](https://tools.gingiris.com/tools/swot-analysis-template/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [User Interview Execution](skills/gr-user-interview/README.md) | Turn interview observations into testable requirements, priorities and a follow-up check. | [30-minute interview script and evidence card](https://gingiris.com/en/insights/customer-interview-template-startups?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills&utm_content=user_interview) |
| [AI Content Operations](skills/gr-ai-content-ops/README.md) | Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. | – |
| [Xiaohongshu Founder Content](skills/xiaohongshu-founder-ip/README.md) | Turn firsthand experience into Chinese RED notes, card specifications and a sustainable publishing plan. | – |
| [Content Repurposing](skills/gr-social-distill/README.md) | Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice. | – |
| [SEO & AI Search Strategy](skills/gingiris-seo-geo/README.md) | Map buyer questions to useful pages and a measurable SEO/GEO improvement plan. | [CTR calculator](https://tools.gingiris.com/tools/ctr-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [KOL Outreach](skills/gingiris-kol-outreach/README.md) | Shortlist creators by median views, price each post, write the brief and track every post with UTMs. | [CPM calculator](https://tools.gingiris.com/tools/cpm-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [Go-Global Strategy](skills/gingiris-go-global/README.md) | Run market sizing, competitor research, positioning and the first 100 users phase by phase. | [TAM/SAM/SOM calculator](https://tools.gingiris.com/tools/tam-sam-som-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [Product Launch Strategy](skills/gingiris-launch/README.md) | Choose a launch path that fits the buyer, then organize preparation, delivery and activation follow-up. | [PH maker comment generator](https://tools.gingiris.com/tools/ph-comment-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [Open-Source Growth Strategy](skills/gingiris-opensource/README.md) | Choose a launch and adoption strategy from repository readiness, user tasks and team capacity. | [GitHub star tracker](https://tools.gingiris.com/tools/github-star-tracker/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [B2B Growth and First-Sale Diagnosis](skills/gr-b2b-growth/README.md) | Diagnose buyer, pricing, delivery and activation constraints before choosing a product-led or sales-led motion. | [SaaS metrics calculator](https://tools.gingiris.com/tools/saas-metrics-calculator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |
| [Community Ambassador Programs](skills/community-ambassador-playbook/README.md) | Design a contributor program with distinct volunteer, paid-creator and code-contributor roles. | – |
| [GitHub README Writing](skills/gr-readme/README.md) | Rewrite a repository introduction around a clear use case, a runnable first step and a verifiable expected result. | [README generator](https://tools.gingiris.com/tools/github-readme-generator/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) |

[Full catalog: 66 packages grouped by task →](docs/CATALOG.md)

The catalog includes compatibility names and specialized variants. Package count is not a count of independent methods.

The browser tools run without sign-up and use the same methods as the skills. For the long-form versions (checklists, timelines and case data), see the [Gingiris playbooks](https://tools.gingiris.com/playbooks/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills); Chinese readers can get the [24-document growth resource pack](https://gingiris.com/zh/learning#bundle).

## Why use a workflow instead of starting from scratch?

The hard part of a growth assignment is often choosing what to investigate, what evidence is sufficient and what to deliver. A reusable skill keeps those choices explicit, so a new conversation does not have to reconstruct the method.

| Part of the work | What the library provides | What your project supplies |
|---|---|---|
| Research | A bounded question, source checks and an evidence-to-action structure | Product stage, relevant competitors and access to sources |
| Content | Reader payoff, positioning, drafting and channel adaptation | Original material, product facts and voice examples |
| Launch | Readiness checks, task ownership and follow-up | A working demo, target user and available team |
| Measurement | Metric definitions, comparison windows and decision criteria | Authorized data, a baseline and business context |

The method is reusable; the answer should depend on the project. Skills do not supply missing customer evidence, a working integration or an automatic publishing connection.

## Workflows that fit together

```mermaid
flowchart LR
    A[Buyer and competitor research] --> B[Positioning and decision]
    B --> C[Source content and examples]
    C --> D[Channel adaptation]
    D --> E[Delivery and outcome review]
```

**Research a competitor's early content:** use `competitor-research-playbook` to choose a relevant stage and investigate original sources. Carry the useful finding into `gr-ai-content-ops`; use `gr-social-distill` only once there is a source article worth adapting.

**Turn user feedback into a product task:** use `gr-user-interview` to separate observations from requests, then `gr-product-dev-ops` to define ownership and acceptance. Keep the evidence with the task.

**Prepare an open-source launch:** use `gingiris-opensource` to check readiness, `gr-readme` to explain first use and `gr-oss-marketing` to organize a demonstrated scenario for distribution.

[More usage paths and expected handoffs](docs/USAGE.md)

## Bring enough context to get a useful answer

Start with the decision, the audience, the product's current capabilities and the material you can share. Add a time or budget constraint if it changes the plan. If you have an existing brief, pass that file instead of filling another form.

The [project brief template](templates/growth-project-brief.md) helps when context is scattered. It is optional: tell the agent which file to read; do not assume every host discovers it automatically. Missing facts should become questions or marked assumptions, not invented results.

## What is installed?

The repository contains **66 packages**, including compatibility names and specialized variants. Each has English and Chinese usage guides; task instructions may be Chinese, English or both.

```text
skills/<name>/
├── SKILL.md              Agent instructions and workflow
├── README.md             English guide
├── README.zh-CN.md       中文指南
├── references/           Methods and supporting material, when included
├── examples/             Worked outputs, when included
└── scripts/              Helpers in packages that need executable tooling
```

The CLI installs selected skill packages. To use root-level templates and documentation locally, clone the repository or download the specific file. Not every package contains scripts or rendered assets. See the package guide for prerequisites and limits.

If discovery fails, check your target agent and install scope, then start a fresh session. Manual Markdown use is possible in a text-capable assistant, but automatic skill selection and tool access depend on the host.

## Explore and contribute

| Resource | Use it for |
|---|---|
| [Complete catalog](docs/CATALOG.md) | Compare all packages by task |
| [Usage paths](docs/USAGE.md) | See which workflow to use first and what to hand off |
| [Project brief](templates/growth-project-brief.md) | Assemble the context needed for a real assignment |
| [Skill source](skills/) | Inspect instructions, references and available helpers |
| [Hugging Face mirror](https://huggingface.co/datasets/Gingiris/gingiris-skills) | Browse the mirrored packages |
| [skills.sh listing](https://skills.sh/gingiris-1031/gingiris-skills) | See install counts and install a package from the directory |
| [Agent Skills documentation (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | Learn how hosts discover and load `SKILL.md` packages |
| [Free growth tools](https://tools.gingiris.com/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) | Calculators and generators that apply the same methods without an agent |

Open an [issue](https://github.com/Gingiris-1031/gingiris-skills/issues) with the skill, your brief, the observed output and the part that needs improvement. Small corrections, better examples and clearer translations are useful contributions. Remove private client material before sharing.

## Support

Maintained by **Iris Wei / Gingiris**. Explore [growth tools](https://tools.gingiris.com/?utm_source=github&utm_medium=readme&utm_campaign=gingiris-skills) and [consulting](https://gingiris.com/en), or contact **staywildgrow** on WeChat for the community and separate paid resource pack. These services are optional; the skills are open source.

If a workflow is useful, star the repository or share the relevant example so another team can find it.

[MIT license](LICENSE)

## Browse and try without installing

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@xiaohongshu-founder-ip
```

The first command lists skills and descriptions (66 on 2026-12-03). The second prints a prompt and may download supporting files to a temporary directory without a permanent installation. Give the prompt and your task materials to your assistant. [完整教程 / Usage guide](docs/USAGE.md)。


[Browse complete cases and the phased upgrade plan](docs/CASE-STUDIES.md).


[Find a skill by task and understand citation evidence](docs/GEO-EVIDENCE.md) · [Question → page / 问题到页面](docs/skill-question-map.csv)
