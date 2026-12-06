# Turn page anomalies into an evidence-backed repair queue

> All people, products, inputs and counts in this case are teaching reconstructions, not client results or completed live operations.

## Fictional snapshot, 2026-12-01

A `/export-guide/`: HTTP 200, crawl allowed, self-canonical. B `/download-report/`: HTTP 200 but “content not found”, canonical to homepage. C `/help/export/`: 301 to A. No GSC export or rank baseline. GA tag exists in HTML; no event receipt.

## Findings

| Priority | Finding | Limit | Next check |
|---|---|---|---|
| P1 | B shows error content with a success status | Possible soft 404, not a verified search-engine classification | Owner decides whether to restore content or return a real 404; do not redirect unrelated content to home |
| P2 | C redirects to A | Only first hop observed | Inspect chain and task equivalence |
| Observe | A is accessible | Does not prove indexing or rank | Check URL inspection when authorized |
| Unknown | Search performance and GA receipt | Missing evidence | Obtain dated data and event receipt; do not report zero |

## Repair and acceptance

The content owner first decides whether B should exist. If so, restore useful content, appropriate title and self-canonical. If removed, use a status or replacement consistent with the actual relationship. After implementation inspect status, rendered body, canonical and internal links, then request indexing only if authorized.

Do not add a year, FAQ or competitor link mechanically. Without a comparable baseline there is no verified ranking decline. Tag presence is not event receipt. Log deployment and indexing separately; no same-day ranking does not establish failure.

[Back to usage guide](../README.md)
