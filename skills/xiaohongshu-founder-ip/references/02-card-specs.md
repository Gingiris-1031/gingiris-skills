# Card deck specs

## Suggested production defaults (adapt to the brief)

| Item | Value | Why |
|---|---|---|
| Size | 1080 × 1440 (3:4) | Readable portrait starting format; check current upload support |
| Format | PNG | Inspect exported text clarity; high-quality JPG may also work |
| Pages | 8–12 including cover and ending | Use fewer cards if they fully deliver the argument |
| Colours | 3 total | background + text + one accent. A simple palette reduces visual clutter |
| Body size | ≥30px at 1080 wide | Below that readers must zoom, and they scroll instead |
| Type scale | 4 levels | cover 88–120 / page title 52–60 / body 34–40 / page number 24 |
| Characters per card | ≤130 Chinese characters | Default for ordinary cards; see the explicit dense-mode exception below |
| Page number | `03/11` numeric | Signals position within the deck; measure any completion effect |

## Palettes

| Name | Background | Text | Accent |
|---|---|---|---|
| Sage (default) | `#FFFFFF` | `#000000` | `#C8DBA9` |
| Ice | `#FFFFFF` | `#000000` | `#C5E0E6` |
| Ink | `#1A1A1A` | `#FFFFFF` | `#C8DBA9` |

One palette per deck. No gradients, no drop shadows, no stacks of rounded cards — clean surfaces with generous whitespace read better in feed than decorated ones.

## Page types

**Cover.** Kicker (series + number), main title in at most two lines, one-line subhead, small signature. The cover carries exactly one hook: a large number, a contrast colour block, or a curve. A typography-only cover can work; compare it with a concrete diagram or number.

**Content.** Number, a title of 8–14 characters (verb-first works best), one paragraph ≤130 characters, page number.

**Comparison.** Two values side by side with one arrow between them, for A-versus-B sections.

**Checklist.** A title plus 3–5 single-line items, each with an accent dot.

**Ending.** One line, optionally one action. No QR codes, no contact details.

## Typography

- CJK: a heavier sans (PingFang Semibold, Source Han Sans Bold, Hiragino W6). Light weights blur on phone screens.
- Numerals: a serif (Georgia, Playfair) against the sans CJK. Numbers read as data, not decoration.
- Do not bold keywords inside body text — use line breaks and whitespace for hierarchy. Everything bold equals nothing bold.
- Left-align body text. Centre only the cover and the ending.

## Layout discipline

- Margins ≥96px on all sides; whitespace ≥35% of the canvas.
- Maximum two type weights on one card.
- One idea per card. Two ideas means two cards.
- Vertical rhythm: keep paragraph leading constant across all cards so the deck skims as one document.

## Build order

1. Split the draft by section — one section, one card.
2. Check characters per section; split ordinary cards above 130, or explicitly select and inspect dense mode for a long-form brief.
3. Give each section a 8–14 character title.
4. Find the strongest number in the whole note; that becomes the cover.
5. Write the ending line last, and do not restate the body.

## Pre-publish checklist

- [ ] Title fits the current editor counter; local count is only a draft check
- [ ] Body fits current editor limits and delivers the promised value
- [ ] Agreed image count and dimensions; all actual exports inspected for overflow
- [ ] No WeChat ID, QR code, external link or other-platform watermark in any image
- [ ] Private identifiers redacted or explicitly authorized; required commercial disclosure verified
- [ ] Every number traced to a source; percentages, currencies and dates re-read
- [ ] 3–5 hashtags, brand tag last
- [ ] Schedule time and timezone accepted by the current visible editor
- [ ] After one submission: record actual note ID/time/state; unknown result stops the batch

## Long-form dense mode — explicit, not automatic

For a requested long article, use a planning cap of 18 pages including cover and ending **only after checking the actual uploader's current limit**. The historic 18-page workflow is not proof of a platform-wide maximum. Try content restructuring first. If the user wants a dense text-card format, evaluate 380 → 440 → 500 → 560 → 620 Chinese characters per content card as candidate tiers, not guaranteed capacities. Keep actual body type at least 30px and inspect a 390px preview for readability and overflow. This mode relaxes the ordinary ≤130-character/35%-whitespace target; label the selected mode and density in the delivery.

Never remove a substantive section to meet a page budget. Remove only an empty/redundant continuation marker when content remains complete. If any content is omitted, write `TRUNCATED.txt` listing it and mark the output incomplete; that file does not authorize truncation or publication. If the deck cannot fit legibly, deliver the full draft/specification and propose a split for approval. Read [pipeline failure checks](07-pipeline-failures.md).
