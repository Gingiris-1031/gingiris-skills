# Pipeline failures: diagnose before calling a deck complete

This package includes an offline specification audit, **not a renderer**. Use the available renderer only when requested, and inspect its actual images. For bilingual delivery, create `*.zh-CN.*` and `*.en.*` assets with matching purpose/order; translate headings, labels, annotations, footer text and alt text. Proper names and commands can remain unchanged. Validate each language independently because line lengths differ.

| Failure | Detection | Correction and stop condition |
|---|---|---|
| Paragraphs flattened | Compare source paragraph boundaries with card JSON and rendered output | Store `paragraphs` as an array, update the JSON and re-render; do not sprinkle arbitrary blank lines into the original source |
| Metadata leaked into artwork | Audit body/paragraph text for known reserved header keys such as xhs_title, kicker, source_ids, and delimiter-only lines | Remove metadata through the parser's explicit header schema; require zero leaked fields. Do not strip every English `word:` line, which would delete legitimate text such as `API: ...` |
| Page budget exceeded | Compare generated page count with the configured budget and currently verified uploader limit | Reflow or use explicitly chosen dense mode; preserve all source section IDs and complete ending sentence. If material is omitted, record TRUNCATED.txt and reject finished status |

Run `python3 scripts/card_audit.py cards.json`. It checks spec structure, contiguous order, source IDs, required sections, density, known metadata leakage, and reported render measurements. Missing render evidence yields “specification only”, not image QA. A pass is an offline check, not source truth, public-use permission or a live publishing authorization.

The renderer adapter must report body_font_px and overflow per card from actual output, plus a render inspection timestamp. Never invent these fields to get a pass. Review the actual exported images at mobile width; machine checks cannot detect all illegible or misleading layouts.

### Card-audit input contract

The root object has `cards`, `sources` (each with an `id`), `required_section_ids`, `page_budget`, `density_mode` (`ordinary` or `dense`), `dense_mode_requested`, `omitted_sections`, and `rendered`. Each card has consecutive `index` values starting at 1, `heading`, a `paragraphs` string array (or `body`), `source_ids`, and `section_ids`. The ending card must end in terminal punctuation. For an actual rendered delivery, add `render_inspected_at` and each card's `render_check: {"body_font_px": 30, "overflow": false}` using measured values. A specification uses `rendered: false` and leaves render measurements absent.
