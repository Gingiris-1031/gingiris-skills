---
name: xiaohongshu-founder-ip
description: >-
  Plan and produce source-backed Xiaohongshu (RED / RedNote) founder-brand image-text content: topic selection, Chinese drafts, card specifications, title options and weekly review. Use this skill for founder or consultant personal-brand accounts, including a single note within an ongoing workflow. Publishing requires explicit authorization and an available authenticated browser. 小红书创始人 IP 图文运营、选题、卡片与复盘。
metadata:
  author: Iris / Gingiris
  version: 1.3.0
  tags: [xiaohongshu, rednote, founder-content, personal-brand, content-ops]
---

# Xiaohongshu Founder IP / 小红书创始人 IP 图文运营

Turn first-hand experience into useful image-text notes for a defined reader. Deliver the requested scope: a single draft, a weekly plan, a card specification, or a review. Do not expand a draft request into account operation.

## Intake: ask only what is missing

Reuse supplied context; never ask the user to repeat it. For an ordinary draft, ask only missing essentials in one short question: **Where is the firsthand material? Who is it for? How many notes are needed?** If the request already implies one note, use one. If the reader is unclear, propose a reader assumption and proceed with an editable draft. Missing firsthand material must remain an evidence gap, never an invented experience.

Account URL, business goal, voice examples and capacity are optional enrichments, not an intake form. Ask about capacity only for a schedule; confirm account and timing only for authorized publication. Default to one Chinese draft, three titles and card specifications, no external publication; use supplied wording as the initial voice. List assumptions briefly in the delivery. Competitor URLs are optional public format references, not permission to copy.

If source material is missing, offer a topic plan with marked evidence gaps or ask for one relevant fragment. One substantive firsthand source may be enough; 3–5 fragments are a useful target, not a minimum gate. Never invent personal scenes, customers, quotes, outcomes or metrics. Public reference material may support a sourced explainer, but must not become the founder's claimed experience.

## Evidence and privacy

For each factual claim keep a source pointer, date/context, and status (verified from supplied material, self-report, public source, illustrative, or unresolved). Access to private chats, recordings or client data is not permission to publish them. Redact identifying details unless disclosure is authorized; paid promotion still requires permission and the platform's current disclosure process. For this publishing workflow, exclude contact handles, QR codes and external sales links from both body and images. This is a conservative content policy, not an unverified claim about ranking penalties. A pinned-post redirect is not automatically compliant: use it only when separately authorized and verified against current platform/account rules. Paid brand mentions still need permission and current commercial disclosure.

Date time-sensitive statements and preserve original event dates. Use the founder's normal register; reader benefit and a supported argument matter more than length or keyword density.

## Workflow

1. **Choose the requested scope and reader payoff.** Read [pillars and topics](references/01-pillars-and-topics.md) for planning. Derive pillars from actual work and select topics with a practical next step or a useful perspective. Set cadence from capacity; seven notes is an optional planning example, not a daily-posting rule.
2. **Draft from evidence.** For a substantial Chinese note, start around 600–900 Chinese characters and 4–7 sections if appropriate; adapt to the argument and current editor limits. Keep each section useful on its own. Missing evidence stays an explicit check, not polished invented copy.
3. **Write titles and search context.** Read [titles and covers](references/03-titles-and-covers.md). Offer three accurate titles with local character counts. Use 20 characters as a conservative drafting budget; verify the actual editor counter before posting. Match one reader query naturally in title/opening/body; do not promise rankings or AI citations.
4. **Prepare cards.** Read [card specs](references/02-card-specs.md). A 1080×1440, 8–12-card deck is a starting format, not a platform requirement. Shorter decks are valid. Deliver ordered card JSON and readable copy. If a renderer is available and requested, produce images and inspect them on mobile; otherwise label the deliverable “card specification, not rendered images”.
5. **Review evidence and the actual output.** Run [G1–G4](references/pre-publish-gates.md) and [pipeline checks](references/07-pipeline-failures.md). Verify numbers, derived calculations, denominators, cohort comparability, permissions, dates, title/body consistency, card order and text fit. A source-backed number does not validate its causal interpretation. See the numerical and attribution checks in [metrics](references/04-metrics-and-review.md). Do not claim image QA without inspecting rendered images.
6. **Publish only within authorization.** Read [publishing and verification](references/05-publishing-and-verification.md) before any external write. Verify the account, content, timezone and intended state; use current visible editor constraints, submit once and read back from the note manager. Unclear results stop the batch, not trigger resubmission.
7. **Review comparable results.** Use the [recomputed one-account baseline](references/06-baseline.md) as a dated reference, not an industry standard. Read [metrics](references/04-metrics-and-review.md). Preserve observation windows, denominators, missing data and attribution limits; propose one small experiment, not a causal verdict from a small sample.

## Defaults with verification

Use 20-character draft titles, source-led card layouts and a conservative ≥1-hour/≤13-day-16-hour scheduling plan when relevant. For each, record the current editor/uploader check and the failure action in [publishing and verification](references/05-publishing-and-verification.md). Unknown capability stops the write, not the drafting work. A bilingual visual request needs independently inspected English and Chinese assets, including labels and footer text.

## Deliverables

- Plan: agreed number of topics, reader problem, payoff, source pointer, evidence gaps, intended format and next action.
- Draft: Chinese note, three title candidates and local counts, evidence map, ordered card JSON, unresolved checks. The schema below is a specification, not an executable renderer.
- Review: dated metrics, strongest/weakest comparable notes, plausible explanations and one next experiment.
- Authorized publication: note ID/URL if available, target time and timezone, observed state, verification time and any unresolved issue. Distinguish draft, scheduled, under review and published.

```json
{
  "title": "示意标题",
  "size": [1080, 1440],
  "cards": [
    {"index": 1, "type": "cover", "heading": "读者的问题", "body": "具体收益", "source_ids": []},
    {"index": 2, "type": "content", "heading": "一个可执行判断", "body": "待填入有来源的内容", "source_ids": ["S1"]}
  ],
  "sources": [{"id": "S1", "pointer": "user-provided fragment", "status": "unresolved", "public_permission": "unknown"}],
  "unresolved_checks": ["Replace illustrative copy; verify source and permission"]
}
```

No account credentials, scraping service, image renderer or publishing API is bundled. Use available authorized tools; their absence does not prevent planning or drafting.

## Worked examples

For input-to-delivery structure, see [the complete draft example](examples/worked-example.zh-CN.md). For a data-led note with corrected calculations, three titles and six-card JSON, see [the review regression example](examples/data-review.zh-CN.md). These examples demonstrate output quality, not independently audited customer outcomes.
