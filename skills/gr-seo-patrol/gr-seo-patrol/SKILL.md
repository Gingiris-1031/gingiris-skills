---
name: gr-seo-patrol
description: "Audit supplied or live pages and comparable search data, prioritize evidence-backed fixes and verify results. Use for technical SEO checks, canonical diagnosis and ranking changes. 技术SEO巡检与证据驱动修复。"
metadata:
  author: Iris / Gingiris
  version: "0.3.0"
---

# Technical SEO audit and monitoring

Confirm the target pages, comparison window, available evidence and permitted changes. A task may be a read-only audit; do not rewrite titles or submit URLs automatically.

## Collect and classify

For each URL record fetch time, status, redirect chain, rendered content, robots directives, canonical and relevant internal links. HTTP 200 does not prove useful content, indexing or rank. A search operator is a discovery aid, not a complete index count. Use authorized Search Console evidence when available; otherwise mark indexing unknown.

Keep ranking measurements comparable by query, locale, device, provider and date. Missing history is not a decline. Preserve GSC freshness and dimensions; do not substitute estimates for first-party traffic.

Tag presence is not event receipt. Check analytics configuration separately from observed events, avoiding test pollution of live metrics.

## Decide and fix

Prioritize a concrete user/indexing problem by evidence and impact. Inspect possible soft404s, bad redirects, conflicting canonical and broken routes before cosmetic keyword changes. Confirm true content equivalence before consolidating URLs. Do not force “best/free/year”, competitor links, FAQ counts or link-density quotas onto every page.

A script's score is a heuristic, not an official search metric or a substitute for rendered evidence. Verify scripts and their dependencies before execution; no scheduled automation is created unless requested.

For authorized edits, batch changes under repository rules, build and inspect, then read the live result. Record what changed and the next observation window. No indexing or ranking guarantee follows from a successful deploy.

## References and examples

- [Complete case](examples/worked-example.md) / [中文案例](examples/worked-example.zh-CN.md)
- [Evidence and measurement definitions](references/geo-evidence.md)

Bundled helpers (inspect their arguments and side effects before running; presence is not a live-service test):

- [daily-report.py](scripts/daily-report.py)
- [check-page.py](scripts/check-page.py)
- [check-social.py](scripts/check-social.py)
- [README.md](scripts/README.md)
- [check-site.py](scripts/check-site.py)
- [check-schema.py](scripts/check-schema.py)
- [rescue-post.py](scripts/rescue-post.py)
- [canonical-fix.py](scripts/canonical-fix.py)
