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
