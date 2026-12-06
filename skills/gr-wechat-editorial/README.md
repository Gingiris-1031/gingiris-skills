<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# WeChat Editorial Workflow

[中文](README.zh-CN.md) · [Skill directory](https://tools.gingiris.com/skills/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gr-wechat-editorial)

**Deliver a reviewable WeChat article package from permitted sources.** Bring: Reader, purpose, permitted sources, voice and local versus draft-box delivery. Receive the finished draft, table or action card shown in the complete case, with reasoning and acceptance checks.

## When to use it

Use this for the concrete task above. Accounts, data and external tools depend on the runtime. Compare the case inputs with your situation; illustrative counts are not industry benchmarks.



## Inputs and invocation

Bring: Reader, purpose, permitted sources, voice and local versus draft-box delivery.

Requires Node.js/npm, connectivity and a Skills-compatible assistant. Run in a terminal:

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gr-wechat-editorial
```

Choose the assistant when prompted. Default scope is this project; `-g` is user-level. `-y` accepts npm download prompts, not all skill choices. Then ask your assistant:

```text
Use gr-wechat-editorial. Write the Chinese short article from the case inputs with a source map, abstract and layout handoff. Local review only; no draft-box upload.
For a real task, replace the teaching inputs with material you may use.
```

Reuse existing context; ask only for gaps that change the decision. Installation is not task completion. If undiscovered, check the assistant, project scope and session loading.

<details><summary>Browse or try first</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gr-wechat-editorial
```

Browsing does not install. Temporary use prints a prompt and may download supporting files to a temporary folder. Give the prompt and inputs to your assistant; supply files separately if a remote assistant cannot read local paths.

</details>

## Complete delivery preview

This excerpt shows the level of work; open the full case for the complete artifact.


Title: Completing the task does not prove the entry was easy to find.

Abstract: Separate independent, assisted and incomplete attempts to see problems that moderator help can hide.

The [Chinese case](examples/worked-example.zh-CN.md) contains the complete requested article. Its argument is: a completion-only log hides intervention; record the three states and the point of assistance; a proposed UI change still needs testing under documented conditions. It does not extrapolate three participants to all users.


[Complete inputs, output and reasoning](examples/worked-example.md) · [Website case](https://tools.gingiris.com/skills/examples/gr-wechat-editorial/)

## Case and reasoning

All people, products, inputs and counts in this case are teaching reconstructions, not client results or completed live operations. The case separates supported conclusions, unknowns and proposed next actions. Reuse the method, not the invented history as your own result.

## Acceptance criteria

- Complete writing with a source map; an HTML fragment is not presented as a full artifact; local, draft-box and public states remain distinct.
- New facts map to sources; unknown is not zero and a proposal is not a completed action.
- Deliver readable copy or an actionable table; label excerpts, plans and live execution separately.
- Report actual external-tool access; complete independent work when credentials are unavailable.
- Publication, outreach and account writes follow authorization and require separate readback.

## Practical questions

**Does installation run the work?** No. It supplies instructions and references; provide a task and inputs to your assistant.

**Can I use the case directly?** For practice, yes. Do not present invented people, counts or experiences as real outcomes.

**Does this guarantee rankings, citations or growth?** No. Complete documentation and working tools are prerequisites, not measured outcomes.

## Package and related resources

[SKILL.md](SKILL.md) · [templates](references/templates.md) · [review-and-delivery](references/review-and-delivery.md) · [provenance](references/provenance.md)

[Case library and progress](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/CASE-STUDIES.md) · [Citation and GEO definitions](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/GEO-EVIDENCE.md)

If useful, [star the repository](https://github.com/Gingiris-1031/gingiris-skills) or file specific feedback. [Gingiris](https://gingiris.com) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
