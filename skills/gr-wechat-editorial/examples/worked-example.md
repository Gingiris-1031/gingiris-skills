# Deliver a reviewable WeChat article package from permitted sources

> All people, products, inputs and counts in this case are teaching reconstructions, not client results or completed live operations.

## Brief

Invented S1: of three participants completing an export task, one finished independently and two needed moderator directions. Invented S2: the team is considering a changed entry but has neither built nor tested it. Reader: a small team preparing its first user study. Scope: a Chinese short article, source map, abstract and layout instructions; no account access.

## Delivered article

Title: Completing the task does not prove the entry was easy to find.

Abstract: Separate independent, assisted and incomplete attempts to see problems that moderator help can hide.

The [Chinese case](worked-example.zh-CN.md) contains the complete requested article. Its argument is: a completion-only log hides intervention; record the three states and the point of assistance; a proposed UI change still needs testing under documented conditions. It does not extrapolate three participants to all users.

## Source map and editorial review

| Passage | Source | Status |
|---|---|---|
| One independent and two assisted completions | S1 | Fictional teaching input |
| Entry change not yet built or tested | S2 | Proposal only |
| Three-state observation log | Editorial suggestion | Not a measured result |

Content review passes within this teaching scope. Author attribution still needs the actual author's confirmation. No cover has been produced and nothing has been uploaded.

## Layout handoff

Put the title in the account editor's title field rather than repeating it in the article H1. Use semantic paragraphs with inline CSS; inspect paragraphs and the article ending on a phone. Example fragment:

```html
<p style="font-size:16px;line-height:1.8;margin:0 0 1.2em;">三个人都完成了任务，看上去是一个很顺利的测试。</p>
```

This is a layout fragment, not a complete HTML deliverable. Uploading would additionally require the full HTML, authorized images, the target account and a draft-ID readback plus visual review. The bundled packaging helper does not publish or turn Markdown into HTML.

[Back to usage guide](../README.md)
