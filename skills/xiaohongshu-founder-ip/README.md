<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Xiaohongshu Founder Content

[中文](README.zh-CN.md) · [Skill directory](https://tools.gingiris.com/skills/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/xiaohongshu-founder-ip)

**Turn a founder's real decisions into useful Xiaohongshu posts.**

For founders, independent consultants and service professionals whose writing sounds like a service brochure. This skill finds the reader's problem, preserves the author's voice and produces a full Chinese note, three titles, card specifications and an evidence checklist.

![Six founder content reference cards](assets/founder-case/preview.en.png)

[See the complete input, draft and decisions →](examples/worked-example.md) · [Website case →](https://tools.gingiris.com/skills/examples/xiaohongshu-founder-ip/)

*The preview is typeset artwork made from fictional teaching material, not a client outcome. The skill normally delivers card specifications; image production and visual QA require a separate tool.*

## When to use it

| Starting point | Useful task |
|---|---|
| You have an experience but no clear reader payoff | Find the problem, trade-off and transferable action |
| Your writing lists everything you can do | Turn capabilities into a specific situation and decision |
| Your slides repeat the article | Build a cover, turning point, reasoning, reader action and limit |
| You have historical post data | Compare format and post age; separate observation from attribution |

Without firsthand material, provide one relevant fragment or explicitly request a sourced explainer. This workflow does not invent client stories or promise sales and follower growth.

## Inputs and invocation

You need Node.js/npm, network access and an AI assistant that supports Skills. Install in a terminal:

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s xiaohongshu-founder-ip
```

Select your assistant when prompted. The default scope is the current project; add `-g` for user-level installation. `-y` accepts the npm download prompt, not all skill choices. Then ask your assistant:

```text
Use xiaohongshu-founder-ip.
Reader: independent service founders who struggle to write useful content.
Material: [paste one permitted firsthand record and redaction requirements].
Goal: show how I make decisions and give the reader one small action.
Deliver: one full Chinese note, three titles, six card specifications
and an evidence checklist.
Voice reference: [a paragraph I wrote, optional].
Draft only. Do not publish or invent outcome claims.
```

The assistant reuses existing context and asks only about material gaps: reader, usable evidence, number of notes or available time.

<details><summary>Browse or try before installing</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@xiaohongshu-founder-ip
```

The first command lists repository skills; the count changes with releases. The second prints a prompt and may download references into a temporary directory. Give that prompt and your material to the assistant; it does not run the task itself. Supply references separately if a remote assistant cannot access local files. These command forms were previously checked with CLI 1.10.0. If installation fails, check Node/npm, connectivity, assistant selection and project scope.

</details>

## Preview the complete delivery

| Artifact | What this case contains | Acceptance check |
|---|---|---|
| Complete note | A change from listing services to asking about the immediate problem | Opening, reasoning, trade-off, reader action and uncertainty |
| Three titles | One selected service-list angle plus two alternatives | Promise matches the body; editor length checked separately |
| Six card specifications | Cover → problem → decision → exercise → limit → ending | One idea per page, complete sequence |
| Evidence ledger | What inputs A–C can support | Self-report does not become a proven outcome |
| Preflight checklist | Copy, privacy, images, authorization and readback | Draft acceptance is not publishing success |

[Full case](examples/worked-example.md) · [Chinese deliverable](examples/worked-example.zh-CN.md) · [Card JSON](examples/founder-cards.en.json)

## Case and reasoning

The invented founder used to describe their capabilities, then chose to ask about the prospect's immediate problem first. The case focuses on that decision because the supplied material supports it. It does not claim the new approach won business: no outcome data exists.

The reader gets a concrete exercise: remove the service names from a business introduction and check whether the problem, audience and reasoning remain clear. This makes the post useful while showing the author's judgment.

For account analysis, see the [Chinese data-review example](examples/data-review.zh-CN.md); its sources and historical windows are not predictions for another account. The [product-feedback example](examples/product-feedback.md) remains as a secondary writing scenario.

## Acceptance criteria

- [ ] The opening offers a clear reader payoff, delivered by the body.
- [ ] First-person experiences, quotes and numbers have permitted sources; redaction prevents client identification.
- [ ] Changes in approach, correlations and single-post results are not causal claims.
- [ ] The note is a full draft; card JSON, actual images and publication status are labeled separately.
- [ ] Every export is checked for legibility, overflow and language consistency; platform limits are checked in the current editor.
- [ ] Publishing has separate authorization and readback of note ID, time and visible state; an unknown submission is not retried blindly.

## Package and next steps

[Workflow](SKILL.md) · [Pillars and topics](references/01-pillars-and-topics.md) · [Card specifications](references/02-card-specs.md) · [Titles and covers](references/03-titles-and-covers.md) · [Measurement](references/04-metrics-and-review.md) · [Preflight](references/pre-publish-gates.md) · [Failure recovery](references/05-publishing-and-verification.md) · [Changelog](CHANGELOG.md)

For a monthly cross-platform plan, use [AI Content Operations](../gr-ai-content-ops/README.md). For a closer match to your own writing, use [Brand Voice Calibration](../gr-brand-voice-calibration/README.md).

If this helps, [star the repository](https://github.com/Gingiris-1031/gingiris-skills), open a specific issue or share a permitted use case. [Gingiris](https://gingiris.com) · [MIT license](../../LICENSE)
