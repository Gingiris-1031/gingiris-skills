---
license: mit
language: [zh, en]
tags: [agent-skills, xiaohongshu, rednote, personal-branding, founder-content, content-marketing, content-operations]
pretty_name: Xiaohongshu Founder IP Content Operations Skill
viewer: false
---

# Xiaohongshu Founder IP Skill · 小红书创始人 IP 图文运营

Turn a founder's first-hand experience into source-backed Xiaohongshu (RED / RedNote) topics, Chinese drafts, card specifications and useful weekly reviews.

把创始人、顾问和运营者的真实经历，整理成读者看得懂、能采取行动的小红书图文。覆盖选题、正文、标题、卡片规格与周复盘；按需求交付单篇或一周计划，不强制日更。

**Version 1.1.1 · Reviewed 2026-12-03 · By Iris / Gingiris · MIT**

## Install / 安装

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill xiaohongshu-founder-ip
```

This is an AI agent instruction package, not a standalone app or a publishing API. Install it in a compatible agent using the command, then describe your task. Planning and drafting need no Xiaohongshu login. Rendering images requires an available image/layout tool; posting requires explicit authorization and an authenticated browser.

这是工作流指令包，不内置小红书账号、图片渲染器或发布接口。只有卡片 JSON 时，会明确标为“卡片规格”，不会把它说成已经生成的图片。

## Is this the right skill? / 适用场景

| Your task / 你的任务 | Result / 交付物 |
|---|---|
| “I have experience but no repeatable content plan.” / 有经验，但不知道写什么 | Audience problem → useful topic → source material → realistic cadence |
| “Turn this experience into one useful note.” / 把这段经历写成一篇图文 | Chinese draft, three title options, evidence map and ordered card JSON |
| “Prepare a readable card deck.” / 准备可读的卡片内容 | Page-by-page headings, body copy and layout specifications; rendered files only when tooling is available |
| “What should change next week?” / 下周该改什么 | Comparable metrics, missing-data notes and one testable change |

Not designed for e-commerce product listings, copied competitor posts or guaranteed viral growth. For cross-channel blog and social strategy, start with [gr-ai-content-ops](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops).

## What to provide / 需要哪些输入

- Account URL if available; target reader and their specific problem / 账号链接、目标读者与问题。
- One or more usable firsthand fragments: an experience, voice transcript, decision record or dated result / 可用的亲历素材与日期。
- Which material may be made public, and what must be anonymized / 公开权限与匿名要求。
- Voice examples, capacity and requested output / 文风样例、产能与本次交付范围。
- For reviews: raw counts, observation windows and metric definitions / 复盘时提供原始数字、观察窗口和口径。

The skill asks only for missing details that change the output. One substantive source can be enough. If evidence is missing, it can produce a plan with gaps marked; it will not manufacture your experience or customer results.

## Try it / 调用示例

```text
用 xiaohongshu-founder-ip 帮我写一篇小红书图文。我面向刚开始做 SaaS 的创始人，每周最多发三篇。
素材：11 月 30 日访谈了五位用户，其中三位找不到导出入口；12 月 1 日改了按钮名称，尚无改版效果数据。可匿名公开。
请先明确读者能学到什么，再给正文、三个标题、逐页卡片 JSON 和待核验项。本次不发布，也不需要渲染图片。
```

```text
Use xiaohongshu-founder-ip to turn this authorized, anonymized founder experience into a useful Chinese RED note. I can publish three times a week. Five users were interviewed; three could not find export. We changed the button label, but have no outcome data yet. Deliver a draft, three titles, a card specification and evidence gaps. Do not publish.
```

## Example output / 输出示意

**Reader problem:** how to make a small usability decision without pretending it has already improved conversion.

**Possible title:** “导出按钮改了，效果还不能下结论”

**Card sequence:** observed user problem → what the five interviews do and do not establish → the label change → next measurement → limits. A concise five-card deck is valid; do not pad it to reach eight pages.

**Evidence boundary:** “Three of five interviewees could not find export” is a supplied observation. “The change raised activation” is unsupported and must stay out of the draft. Verify timing, consent and the next outcome metric before publication. This is an illustrative structure, not a measured growth result.

## Workflow and supporting resources

1. [Pillars and topics](https://github.com/Gingiris-1031/gingiris-skills/blob/main/skills/xiaohongshu-founder-ip/references/01-pillars-and-topics.md): build topics around reader payoff and real evidence.
2. [Card specifications](https://github.com/Gingiris-1031/gingiris-skills/blob/main/skills/xiaohongshu-founder-ip/references/02-card-specs.md): choose a readable starting layout and inspect actual exports.
3. [Titles and covers](https://github.com/Gingiris-1031/gingiris-skills/blob/main/skills/xiaohongshu-founder-ip/references/03-titles-and-covers.md): test accurate hooks and natural search phrases.
4. [Metrics and review](https://github.com/Gingiris-1031/gingiris-skills/blob/main/skills/xiaohongshu-founder-ip/references/04-metrics-and-review.md): preserve denominators, comparable windows and uncertainty.
5. [Publishing verification](https://github.com/Gingiris-1031/gingiris-skills/blob/main/skills/xiaohongshu-founder-ip/references/05-publishing-and-verification.md): submit once when authorized, verify the actual state, stop on uncertainty.

## FAQ / 常见问题

**Does it publish automatically? / 会自动发布吗？**
No. Draft-only requests stop at drafts. Authorized posting needs a supported authenticated browser and current editor checks. Unknown results stop the batch rather than trigger blind retries.

**Must I publish seven notes or use 8–12 cards? / 必须日更、每篇 8–12 张吗？**
No. Cadence, length and card count follow your capacity and the argument. Suggested production defaults are not platform requirements.

**Does it guarantee growth or SEO/GEO results? / 能保证涨粉或搜索排名吗？**
No. It improves reader fit, evidence traceability and clear task descriptions. Search visibility and AI citations require separate measurement; no performance benchmark is claimed.

**How are private sources handled? / 私人素材如何处理？**
Access is not publishing permission. The workflow records permission status and redacts identifying details unless disclosure is authorized.

**Can a note with zero views have a zero save rate? / 零浏览的收藏率是不是零？**
No. Its rate is undefined; missing data is unavailable. Report exclusions and sample sizes instead of mixing them into an average.

## Related skills / 相关技能

- [gr-brand-voice-calibration](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-brand-voice-calibration): derive a voice guide from writing samples.
- [gr-social-distill](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-social-distill): adapt an existing article for social channels.
- [gr-ai-content-ops](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-ai-content-ops): broader evidence-led content strategy.

[Maintained source](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/xiaohongshu-founder-ip) · [Skills directory](https://tools.gingiris.com/skills/) · [Report an issue](https://github.com/Gingiris-1031/gingiris-skills/issues)

## Release note

1.1.1 reconciles the supplied v1.1.0 archive with its older internal version, connects the publishing reference, clarifies adaptable defaults and removes unsupported universal performance claims. It adds explicit evidence/permission handling, incomplete-data math and duplicate-post prevention. The original archive remains unchanged.
