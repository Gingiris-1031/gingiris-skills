# Three-platform delivery: defaults, verification, recovery

Use only for requested channels. Checked against the linked official sources on **2026-12-03**; check again before a live write.

| Channel | Drafting default | Capability check | If it does not fit |
|---|---|---|---|
| X standard post | 220–270 weighted units, maximum 280 | Current editor or official twitter-text; CJK generally counts 2, URLs/emoji have special rules | Shorten with approval or use a requested supported thread/long post; never infer support from subscription alone |
| LinkedIn | 180–300 English words; 240–280 is an optional editorial target | Current editor limit is 3,000 characters, not words; count actual final text | Edit for the reader or provide an article draft |
| Threads | 300–500 characters as a provisional planning budget | Verify the current composer/API limit and connector support; official limit was not independently confirmed in this run | Keep as draft until capability is confirmed |

21:30 / 18:30 / 22:00 Asia/Shanghai for X / LinkedIn / Threads are optional experimental slots, not best-time claims. No automation is created by these defaults.

## Tools and media

- Buffer's official pricing currently permits up to three Free-plan channels and ten queued posts per channel. A slot frees when a post publishes. Account/connector quotas are separate.
- Buffer documents a current GraphQL API. Resolve endpoint, method, authentication and supported mutations from its current reference; do not encode “all Buffer requests always POST” as a universal rule. First-comment support does not provide general engagement replies.
- A remote image must be accessible to the selected publisher, have an appropriate MIME type and remain available at publication time. Test the actual URL using the publisher's supported preview/validation. A reported success with jsDelivr or failure with GitHub raw is an integration observation, **not a permanent domain allow/deny list**. Native uploads may be preferable. Public hosting requires permission.
- X documents HTTP 402 for exhausted credits or spending limits. 401/403 and 429 have different causes; inspect the response. Use a user-approved export or other authorized research source when access is exhausted. Do not bypass quotas.
- A 1080×1350 graphic is an optional visual brief for a process/checklist, not a requirement. Supply separate English and Chinese assets/alt text when requested; translate all explanatory labels, not just the headline. Keep important information in accessible text too. No renderer or publisher is bundled.

## Delivery

G1–G4 → identity/capability/media/time checks → one submission → returned ID → authoritative readback of text, media, time and state. Unknown remains unknown and halts the batch. Scheduled is not published. A log is not the sole authority. Reconcile task-local ledgers and other authorized workflows before recovery.

## Official sources

- [X counting characters](https://docs.x.com/fundamentals/counting-characters)
- [twitter-text official conformance cases](https://github.com/twitter/twitter-text/blob/master/conformance/validate.yml)
- [X response codes](https://docs.x.com/x-api/fundamentals/response-codes-and-errors)
- [Buffer pricing](https://buffer.com/pricing)
- [Buffer API and capability boundaries](https://support.buffer.com/articles/what-is-buffers-api-GtIYIQilz5)
- [Buffer developer reference](https://developers.buffer.com/)
- [LinkedIn post limits](https://www.linkedin.com/help/linkedin/answer/a527226)
