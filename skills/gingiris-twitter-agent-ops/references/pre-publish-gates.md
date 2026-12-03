# G1–G4 pre-publish gates

Run `python3 scripts/prepublish_gate.py draft.json` from this skill folder. Exit 0 means offline review passed; exit 1 rejects with explicit reasons. The script never sends a request, posts content, reads secrets or creates automation. Malformed or missing fields fail closed.

| Gate | Check | Stop condition |
|---|---|---|
| G1 State | Exact status `待发`, existing publishing authorization | Published/skipped/withdrawn/unknown or authorization absent |
| G2 Deduplication | Current platform readback ≤5 minutes old, tied to account/platform/author/workflow/slot/text digest; existing queue and history | Existing, pending, unknown or mismatched delivery; stale evidence |
| G3 Evidence | Text-bound factual review, mapped numeric spans and dated scoped sources with public-use permission | Unmapped numbers, unresolved source, missing source/date/scope or changed text |
| G4 Clients | Human privacy review; anonymized consulting clients in this profile; approved paid brand with commercial disclosure | Named consulting client, missing paid brand/permission/disclosure |

A literal same-day ban would conflict with a two-slot schedule. Deduplicate actual intent and content; enforce any daily limit only in the explicitly selected account plan. Account + platform must match; also reconcile other authors/workflows to avoid posting the same content twice.

## Input contract

Required object fields:

- `status`: exactly `待发`; `authorized`: true only when the user's actual authorization covers the action.
- `text`: final body; `context`: nonempty `account`, `platform`, `author`, `workflow`, `slot_id`.
- `review`: `text_sha256` of UTF-8 text, `all_factual_claims_mapped: true`, `privacy_checked: true`, supplied after actual review.
- `live_state`: same five context fields, `text_sha256`, timezone-aware `checked_at`, `intent_state: "confirmed_absent"` from authoritative readback.
- `history`: list, possibly empty after actual reconciliation; entries include context fields, `text_sha256`, `state`.
- `claims`: list of `{span, source_ids}`. Map all factual claims, including durations and spelled-out numbers. The script only detects digit-based omissions; human coverage review remains necessary.
- `sources`: list of `{id, pointer, date, scope, status, public_permission}`. Allowed statuses: `verified`, `self-report`, `public`; the permission boolean must reflect actual permitted disclosure.
- `entities`: list of `{kind, name, named, permission, disclosure_checked}` as relevant. Empty is valid only after real privacy review. `kind` may be `consulting_client` or `paid_partner`.

Generate a digest with `python3 -c "import hashlib; print(hashlib.sha256('exact final text'.encode()).hexdigest())"`, or calculate it from the JSON's `text` to avoid newline differences. Never fabricate live-state or review assertions to obtain a pass. These booleans are auditable operator assertions, not automated fact or identity verification.

Publication still requires platform capacity, current text length, correct media and time, one submission and verified readback. A pass expires when the text, account, schedule intent or platform state changes. For batch scheduling, a persisted halt flag also blocks the next item until reconciled.
