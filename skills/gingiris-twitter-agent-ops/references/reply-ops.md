# Reply operations

Start with a read-only candidate queue. Replying publicly requires authorization for the account and scope; listing candidates or drafting replies does not authorize sending them.

## Reconstruct the gap

Collect mentions with stable IDs, author IDs, timestamps, conversation IDs and `referenced_tweets`. Filter actual replies via `replied_to` relationships; a leading @handle alone is neither necessary nor sufficient. Exclude the current account. Join against the account's own replies by parent ID. Paginate both sides over the **same window**; if only the latest 100 posts are available, label the unreplied set provisional. Missing history is not proof that a reply was never sent. Heuristics cannot establish that an author is human: retain a manual review field.

The supplied 2026-12-03 report described 746 mentions → 392 candidate human replies → 359 apparently unreplied → 217 worthwhile candidates. This run independently counted 217 worklist entries; the upstream counts and classification remain report-derived. Concentration in two posts and old high-impression examples are prioritization clues, not an obligation to contact anyone.

## Optional account-level operating defaults

When recurring reply work is requested, propose ≤5 replies per local day and ≥60 minutes between replies. These are workload defaults, not platform limits or permission to create a scheduler. Prioritize substantive questions or disagreement, then relevant high-reach conversations and contributed experience. Skip abuse-only, emoji-only, promotions, prize draws and already-handled conversation turns. “Already replied to once” refers to this conversation turn, not a lifetime ban on that person.

For the Iris profile, keep replies concise, target ≤140 Chinese characters, and still check **weighted length including punctuation and mentions**; 140 Chinese characters leave no spare standard-post budget. No external links, paid-product pitches, prices or contact handles in this reply workflow. Acknowledge a valid point, add one specific fact, and avoid defensive rhetorical questions. The operator decides borderline recipients; the skill supplies evidence and a draft.

Run G1–G4 per reply and read back the parent relationship. Buffer's current API does not provide comment/reply engagement operations; verify another authorized capability rather than treating first-comment scheduling as reply support. See [platform sources](three-platform-visual-publishing.md).
