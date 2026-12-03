# Gingiris Skills

**Growth workflows for founders and marketing teams using AI agents.**

Research buyers, plan launches, write useful content and review search performance. Each skill gives your agent a focused method, relevant references and a defined deliverable.

[中文](README.zh-CN.md) · [Browse the catalog](docs/CATALOG.md) · [Website](https://tools.gingiris.com/skills/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gingiris-skills)

## Quick start

Requires Node.js/npm and an agent that supports Skills. Install one workflow; the installer lets you choose the agent.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-ai-content-ops
```

Then give it a specific task:

```text
Use gr-ai-content-ops. We sell a B2B voice-agent product and have six hours
per week for content. Our buyer asks what happens when a call needs a human.
Use our demo and support notes to plan one useful blog and a LinkedIn draft.
Mark any product claims that still need testing.
```

A useful result identifies the reader's decision, a supported article angle, the source evidence, a complete draft and the channel adaptation. See the [worked example](skills/gr-ai-content-ops/README.md#example).

Not sure which workflow fits? Install `gr` instead and describe your current bottleneck.

## Choose a workflow

| Workflow | What it helps you do |
|---|---|
| [Growth Workflow Router](skills/gr/README.md) | Choose one specialist for a concrete growth problem instead of loading an entire playbook collection. |
| [Competitor Research Playbook](skills/competitor-research-playbook/README.md) | Study comparable competitors by buyer, stage and business model, then turn dated evidence into one bounded experiment. |
| [User Interview Execution](skills/gr-user-interview/README.md) | Turn interview observations into testable requirements, priorities and a follow-up check. |
| [AI Content Operations](skills/gr-ai-content-ops/README.md) | Turn audience questions and product evidence into researched topics, complete drafts and a feasible content calendar. |
| [Xiaohongshu Founder Content](skills/xiaohongshu-founder-ip/README.md) | Turn firsthand experience into Chinese RED notes, card specifications and a sustainable publishing plan. |
| [Content Repurposing](skills/gr-social-distill/README.md) | Adapt one supplied article into channel-native social drafts while preserving authorship, evidence and voice. |
| [SEO & AI Search Strategy](skills/gingiris-seo-geo/README.md) | Map buyer questions to useful pages and a measurable SEO/GEO improvement plan. |
| [Product Launch Strategy](skills/gingiris-launch/README.md) | Choose a launch path that fits the buyer, then organize preparation, delivery and activation follow-up. |
| [Open-Source Growth Strategy](skills/gingiris-opensource/README.md) | Choose a launch and adoption strategy from repository readiness, user tasks and team capacity. |
| [B2B Growth and First-Sale Diagnosis](skills/gr-b2b-growth/README.md) | Diagnose buyer, pricing, delivery and activation constraints before choosing a product-led or sales-led motion. |
| [Community Ambassador Programs](skills/community-ambassador-playbook/README.md) | Design a contributor program with distinct volunteer, paid-creator and code-contributor roles. |
| [GitHub README Writing](skills/gr-readme/README.md) | Rewrite a repository introduction around a clear use case, a runnable first step and a verifiable expected result. |

[Full catalog: 66 packages grouped by task →](docs/CATALOG.md)

The catalog includes compatibility names and specialized variants. Package count is not a count of independent methods.

## Build a working sequence

```mermaid
flowchart LR
  A[Buyer or competitor research] --> B[Positioning and decision]
  B --> C[Useful source content]
  C --> D[Channel adaptation]
  D --> E[Review evidence and outcomes]
```

Use the steps your task needs. For example, start with `competitor-research-playbook` to investigate a competitor's early content, use `gr-ai-content-ops` to write for your own audience, then use `gr-social-distill` to adapt the approved article. A skill's README tells you what to provide and what it returns.

## How the repository works

```text
skills/<name>/
├── SKILL.md           Agent instructions
├── README.md          English usage guide
├── README.zh-CN.md    中文使用说明
└── references/        Supporting material, where included
```

Some packages also contain templates or scripts. The installer copies the selected package into your agent's skill location; it does not connect accounts or start campaigns. If the agent cannot find a skill, check the selected host and installation scope, then start a fresh session.

Task instructions may use Chinese, English or both. Some older packages include Japanese and Korean references; follow the files present in that package. Both README languages are available for all 66 packages.

## Contributing

Open an [issue](https://github.com/Gingiris-1031/gingiris-skills/issues) with the skill name, your task, the observed output and what you expected. Remove private customer material from examples. For a documentation correction, keep commands and links consistent with the package's actual files.

## Support

Maintained by **Iris Wei / Gingiris**. For the growth community and the separate paid resource pack, contact **staywildgrow** on WeChat. These are optional; the skills are open source.

[Growth tools and consulting](https://tools.gingiris.com/) · [Report an issue](https://github.com/Gingiris-1031/gingiris-skills/issues) · [MIT license](LICENSE)
