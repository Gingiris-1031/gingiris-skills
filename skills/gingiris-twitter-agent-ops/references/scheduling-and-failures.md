# Scheduling and silent failure

Use only for an authorized recurring operation. Optional Iris account schedule: primary checks at 07:30 / 12:30 Asia/Shanghai and verification checks at 08:10 / 13:10. These are a proposed profile, not scheduled jobs created by installation. They imply two possible slots, **not** a universal one-post-per-day restriction. Keep separate author/workflow/platform queues and deduplicate the actual delivery intent.

| Symptom | Check | Recovery |
|---|---|---|
| Run directory exists but is empty | Require a nonempty draft/receipt artifact plus live platform readback | Mark failed/unknown; a cron nextRun or log is not delivery proof |
| Credentials disappeared | Run a startup presence check against configured references, then a supported read-only identity check | Restore via the configured provider/approved backup; never paste keys into a report or copy another account's credentials |
| Request timed out | Search existing platform/queue entries by content hash, account and slot | Unknown or pending means hold; never blindly resend |
| Primary slot did not run | Check original authorization, time relevance, G1–G4 and confirmed absence in the platform | A fallback may submit only if all checks pass and recovery sending was already authorized |

The supplied incident summary reports six empty-run dates (11-05, 11-06, 11-14, 11-15, 11-20, 11-22) and eight credential-directory incidents. They are operator reports, not independently reconstructed incidents in this package. Do not turn those counts into platform reliability claims.

`python3 scripts/startup_check.py startup.json` checks presence of declared nonempty artifacts and credential **references** without printing their values. It cannot prove authentication or account identity. Perform live readback with the chosen supported tool. No destructive restoration or credential discovery is bundled.
