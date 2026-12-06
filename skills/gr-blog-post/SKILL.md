---
name: gr-blog-post
description: "Prepare source-backed Jekyll article drafts, page ownership, frontmatter and release checks. Use for blog writing, canonical planning and multilingual article handoff. 撰写有证据的Jekyll博客草稿与发布交接。"
metadata:
  author: Iris / Gingiris
  version: "0.3.0"
---

# Jekyll article drafting and release handoff

Start from the reader's task, verified product facts, existing pages and the target repository. Reuse supplied context. Determine whether the user wants a local draft, a repository edit or publication; do not infer all three from “write”.

## Draft

1. Map the main question to an existing page owner. Update a useful same-intent page before creating a duplicate. Keywords inform reader language; do not invent search volume or stuff variants.
2. Write a complete answer with a clear input, steps, output and limitations. Firsthand scenes, numbers and quotes require sources. An author-specific voice guide is optional; it never authorizes invented scenes or mandatory statistics.
3. Use the repository's actual frontmatter and route conventions. Canonical defaults to the actual preferred URL; related but distinct articles need not canonicalize to a “master”. Keep translated pages self-canonical and add reciprocal hreflang only when real alternate pages exist.
4. Add helpful internal links to verified destinations. FAQ markup, if used, must describe visible questions and answers. There is no required number of FAQs or universally optimal passage length.
5. Keep a source map and clearly distinguish teaching examples, self-report, verified facts and unknowns.

## Validate and hand off

Parse frontmatter, build using the target repo's documented command and inspect the rendered article including links and the ending. A successful build is not deployment or indexing. If publication is authorized, follow repository release rules, preserve unrelated edits and read the live URL after deployment. Report draft/build/deploy/index states separately.

No translation or deployment script is promised unless present and tested in the target environment. Do not copy old API credentials or publication commands from historical notes. Respect a request for one language or a short article.

## References and examples

- [Complete case](examples/worked-example.md) / [中文案例](examples/worked-example.zh-CN.md)
- [Evidence and measurement definitions](references/geo-evidence.md)
