<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Brand Voice Calibration

[中文](README.zh-CN.md) · [Skill directory](https://tools.gingiris.com/skills/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gr-brand-voice-calibration)

**Build a testable voice guide from originals and author edits.** Bring: Original samples, liked/disliked passages, author edits and intended context. Receive the finished draft, table or action card shown in the complete case, with reasoning and acceptance checks.

## When to use it

Use this for the concrete task above. Accounts, data and external tools depend on the runtime. Compare the case inputs with your situation; illustrative counts are not industry benchmarks.



## Inputs and invocation

Bring: Original samples, liked/disliked passages, author edits and intended context.

Requires Node.js/npm, connectivity and a Skills-compatible assistant. Run in a terminal:

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gr-brand-voice-calibration
```

Choose the assistant when prompted. Default scope is this project; `-g` is user-level. `-y` accepts npm download prompts, not all skill choices. Then ask your assistant:

```text
Use gr-brand-voice-calibration. Build a provisional Chinese voice guide from the three fictional samples and rewrite the same facts without treating limited samples as a permanent personality.
For a real task, replace the teaching inputs with material you may use.
```

Reuse existing context; ask only for gaps that change the decision. Installation is not task completion. If undiscovered, check the assistant, project scope and session loading.

<details><summary>Browse or try first</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gr-brand-voice-calibration
```

Browsing does not install. Temporary use prints a prompt and may download supporting files to a temporary folder. Give the prompt and inputs to your assistant; supply files separately if a remote assistant cannot read local paths.

</details>

## Complete delivery preview

This excerpt shows the level of work; open the full case for the complete artifact.


| Observation | Rule for this task | Limit |
|---|---|---|
| A and C separate action from uncertainty | State the change, then what remains unknown | Not a ban on confident statements |
| B's absolute outcome is rejected | Avoid unsupported transformation claims | Verified results can be stated specifically |
| C removes the date opening | Do not require a time anchor | Keep dates when they explain the evidence window |
| Originals are brief | Try natural short paragraphs | Three samples do not justify a sentence-length quota |


[Complete inputs, output and reasoning](examples/worked-example.md) · [Website case](https://tools.gingiris.com/skills/examples/gr-brand-voice-calibration/)

## Case and reasoning

All people, products, inputs and counts in this case are teaching reconstructions, not client results or completed live operations. The case separates supported conclusions, unknowns and proposed next actions. Reuse the method, not the invented history as your own result.

## Acceptance criteria

- Every rule has an example and scope limit; rewrites add no facts; author confirmation is separate from editorial inference.
- New facts map to sources; unknown is not zero and a proposal is not a completed action.
- Deliver readable copy or an actionable table; label excerpts, plans and live execution separately.
- Report actual external-tool access; complete independent work when credentials are unavailable.
- Publication, outreach and account writes follow authorization and require separate readback.

## Practical questions

**Does installation run the work?** No. It supplies instructions and references; provide a task and inputs to your assistant.

**Can I use the case directly?** For practice, yes. Do not present invented people, counts or experiences as real outcomes.

**Does this guarantee rankings, citations or growth?** No. Complete documentation and working tools are prerequisites, not measured outcomes.

## Package and related resources

[SKILL.md](SKILL.md) · [performance-hypotheses](references/performance-hypotheses.md) · [calibration](references/calibration.md)

[Case library and progress](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/CASE-STUDIES.md) · [Citation and GEO definitions](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/GEO-EVIDENCE.md)

If useful, [star the repository](https://github.com/Gingiris-1031/gingiris-skills) or file specific feedback. [Gingiris](https://gingiris.com) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
