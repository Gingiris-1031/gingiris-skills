# Chinese narrative layout

Default for an Iris-style **long draft**: 250–400 Chinese characters, one or two sentences per paragraph, blank lines between paragraphs, no manual line breaks inside a paragraph, one list item per paragraph. Aim for ≤40 Chinese characters per ordinary paragraph.

A single developed sentence with only commas, dashes or quoted speech can exceed 40 characters; keep it intact and flag for human readability review. This exception is what allows the optional ≥45-character sentence in the voice profile. The 250–400 range is not a standard X post allowance.

Run `python3 scripts/layout_check.py draft.txt`. It reports approximate Chinese-character counts, sentence counts and original line numbers as JSON. It makes no API calls and never rewrites text. Warnings are editorial checks, not proof of poor writing or a publishing decision. Validate the final platform length separately with the current editor or twitter-text weighted counter.
