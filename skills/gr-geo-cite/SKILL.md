---
name: gr-geo-cite
description: "Track AI-search sources, brand mentions and linked citations with fixed queries and reproducible evidence. Use for GEO audits and citation measurement without promising visibility. AI搜索来源、提及与引用分开追踪。"
metadata:
  author: Iris / Gingiris
  version: "0.3.0"
---

# AI-search citation observations

Define the target, queries, model/interface, language, region if known, search setting, repetitions and observation window. Use available authorized tools. Paid API calls and authenticated services need the relevant existing authorization; missing access does not justify invented results.

## Preserve observations

For each run save raw answer/evidence, timestamp, exact URLs, run status and failure reason. Record separately: visible source-list inclusion, textual brand mention and inline linked citation. “Source list” is only what the surface actually exposes; do not invent hidden query fan-out or retrieval.

Report counts plus denominators. Separate failed runs from valid uncited answers and report the failure count. Deduplicate a domain within a run when using run-level metrics. Keep API and consumer UI observations separate; model and query-set changes break direct trend comparability.

## Improve the answer page

Map detailed user questions to one maintained page. Provide accurate capabilities, accepted input, actual output, steps, examples and limits. Check existing page ownership before adding URLs. Add FAQ or structured data only when useful and consistent with visible content. Do not invent numbers to fill a statistics table.

llms.txt is supplementary navigation, not robots.txt or a citation requirement. IndexNow submission is a notification, not guaranteed indexing. A local citability score is not a probability of citation; no fixed passage length, FAQ count or keyword formula guarantees inclusion.

## Verify outcomes

Repeat a frozen query set with the same settings and retain evidence. Citation, referral traffic, install and first successful use are distinct. Report unavailable analytics rather than zero. Changes across runs do not alone establish causation. Mention an official reporting capability only after verifying it for the target account and current documentation.

## References and examples

- [Complete case](examples/worked-example.md) / [中文案例](examples/worked-example.zh-CN.md)
- [Evidence and measurement definitions](references/geo-evidence.md)

Bundled helpers (inspect their arguments and side effects before running; presence is not a live-service test):

- [citability-scorer.py](scripts/citability-scorer.py)
- [llms-txt-gen.py](scripts/llms-txt-gen.py)
- [weekly-cite-check.py](scripts/weekly-cite-check.py)

## Offline observation summarizer

```bash
python3 scripts/weekly-cite-check.py --input examples/citation-runs.json
```

This processes saved observations only. The earlier network collector is replaced because it conflated mentions and citations. Supply explicit captured source/citation URLs and complete raw answers; missing fields remain unknown. It does not fetch URLs, query models or measure real platform visibility.
