# Authorized publishing and result verification

Read only when the user asks to publish or schedule. This skill ships instructions, not an API client. Prefer the available authenticated browser and its documented capabilities. Do not assume a public publishing API exists or does not exist without checking current official documentation.

## Before submission

Confirm the intended account, approved content/assets, public-use permissions, action (draft / schedule / publish), target date and timezone. Existing explicit authorization is sufficient; do not ask again just because a checklist exists. If the user asks only for a draft, stop at a draft.

Read the current editor's title/body/image limits, scheduling window and validation messages. A 20-character title budget and 1-hour-to-14-day scheduling window are historical working assumptions from the input package, not verified current platform rules. Never bypass a rejected time, and never substitute immediate publication for scheduling.

Inspect visible UI before interacting. Use documented browser selectors and input methods; inspect overlays or controlled-input rollback if values fail to persist. Do not hard-code custom-element selectors or coordinates from past sessions.

Before clicking, read back title, ordered image previews, body, schedule mode, exact date/time and timezone. Check the page is not showing a previous success state. Submit once.

## After submission

Read the account's note manager or authoritative result. Match title plus note ID, time and content where available; title alone may match an older note. Record the actual state separately: draft, scheduled, under review, published, rejected or unknown. A successful click is not proof of publication; a scheduled entry is not proof of eventual publication.

If the intended row/time/state cannot be verified, mark **unknown**, stop the batch and inspect existing entries before any further write. Do not classify uncertainty as immediate publication, retry blindly, withdraw or delete automatically. If immediate publication is actually observed instead of scheduling, report the discrepancy and obtain authorization for a corrective action unless already granted.

Only continue a multi-note batch after the preceding note's intended state is verified. Keep a ledger: account, content identifier/hash, title, intended state/time/timezone, observed ID/URL/state/time, verification time and unresolved checks. Reuse the ledger to avoid duplicate submission.

## Scope boundary

WeChat draft APIs and mass-send are a different workflow and are not implemented here. If requested separately, use current official documentation and an appropriate available workflow. Do not infer platform encoding, scheduling or disclosure rules from another service.

## Reported failures and recovery

These incidents were reported in a 2026-12-03 trial, not independently reproduced here and not permanent platform specifications. Check the current UI each time.

| Failure | Detection | Safe next step |
|---|---|---|
| Requested schedule lies outside the allowed window (trial reported 1–14 days; older package assumed 1 hour–14 days) | Read the current date/time picker, timezone and validation; do not resolve the conflicting historical limits by guessing | Keep as draft or propose an allowed date; changing the user's date requires agreement |
| Invalid schedule silently falls back to immediate publication | Immediately before submit, read back schedule mode and exact date/time, not just the filled input | If mode/time changed or cannot be established, do not submit; after a submission verify the manager row, stop on mismatch |
| Submit is a custom element, not a standard button | Inspect current accessible tree/DOM and visible label using the available browser's documented tools | Use a supported live locator or visible UI interaction; do not reuse stale selectors or bypass controls through hidden APIs |
| A dashboard value is abbreviated, e.g. 1.4万 | Preserve raw display, metric name and capture date | Normalize to approximately 14,000 with `approximate=true`; seek exact export/detail for precision-sensitive claims; missing stays unavailable |

Compact-display normalization: 万 means ×10,000, 千 means ×1,000; explicit K/M suffixes mean ×1,000/×1,000,000 only when the current interface uses that convention. A rounded display is not an exact count. Do not infer English units or decimal conventions from another dashboard.

## Default → one check → failure action

| Field | Working default | One concrete check | Failure action |
|---|---|---|---|
| Title | ≤20 characters for drafting | Read current editor counter and validation | Revise the title; do not infer every disabled button is a title error |
| Schedule | Plan ≥1 hour ahead and within 13 days 16 hours, a conservative buffer inside the reported 14-day workflow | Use the visible date/time picker and verify selectable date, persisted mode, time and timezone | If not accepted or not verifiable, keep draft and halt; do not force a field or substitute immediate posting |
| Images | Plan ≤18 pages when using the long-card workflow | Verify current account/uploader page limit and actual exported count | Reflow or propose a split; no silent truncation |

## Ordered batch protocol

1. Run [G1–G4](pre-publish-gates.md), then the window/title/media checks above. The current account UI can override a historical planning assumption; record the observed limit. Never write a rejected date by directly setting an input's value, dispatching hidden events or bypassing picker/server validation.
2. Submit once. Read the note manager and record note ID, title/content identity, exact target timestamp/timezone and observed state. Verify “scheduled” separately from review state; “under review” can coexist with a schedule but is not required on every account. Neither an acceptance toast nor a title alone proves the intended state.
3. Call `python3 scripts/verify_receipt.py receipt.json --halt-file HALT.json`. A mismatch, missing ID/time, stale/unknown readback or observed immediate publication creates a persistent halt flag with reasons and exit code 1. The runner checks that flag before each item. Do not clear it automatically after a later passing check.
4. Reconcile the platform before any retry or corrective write; clearing the halt requires recorded reconciliation and operator approval. A recovery cannot withdraw, delete or change the intended date without authorization.

The supplied report describes a batch of 14 notes in which five out-of-window submissions appeared immediately within three minutes. Treat this as a reported failure scenario, not a freshly reproduced experiment. Never test that failure on a live account.

### Receipt input contract

`receipt.json` contains two objects. `expected` records the authorized `account`, exact `title`, SHA-256 of the final UTF-8 text (`text_sha256`), and timezone-aware `target_at`. `actual` contains those same four fields read back from the platform, plus `note_id`, `state: "scheduled"`, `review_state` (`pending`, `approved` or `not_required`), and timezone-aware `checked_at` captured within five minutes. Missing or mismatched values reject. Record an unavailable content digest as unavailable and reconcile manually; never copy expected values into actual simply to pass.

This helper validates supplied evidence only. It cannot authenticate an account, fetch a note or prove that a scheduled note will eventually publish. Keep the source screenshot/export or platform receipt alongside the JSON, outside the public skill package.
