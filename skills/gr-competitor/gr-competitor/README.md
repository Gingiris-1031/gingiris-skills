<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# Competitor Analysis

[中文](README.zh-CN.md) · [Skill directory](https://tools.gingiris.com/skills/) · [Hugging Face](https://huggingface.co/datasets/Gingiris/gr-competitor) · [AnyRival](https://www.anyrival.com/?utm_source=github&utm_medium=readme&utm_campaign=gr-competitor)

**Competitor analysis inside Claude Code, Cursor or any Skills-compatible assistant: turn competitor customer signals into testable buyer hypotheses.** Bring: Our task, buyer hypothesis, dated competitor sources and time budget. Receive the finished draft, table or action card shown in the complete case, with reasoning and acceptance checks.

## When to use it

Use this for the concrete task above. Accounts, data and external tools depend on the runtime. Compare the case inputs with your situation; illustrative counts are not industry benchmarks.



## Need live traffic and SEO data?

This skill works from the sources you bring. For live competitor traffic, SEO and pricing data in the same assistant, connect the [AnyRival MCP server](https://www.anyrival.com/docs/mcp.html) (built by the same team). Its `check_website_traffic` tool is free for signed-in accounts, up to 20 lookups a day.

## Inputs and invocation

Bring: Our task, buyer hypothesis, dated competitor sources and time budget.

Requires Node.js/npm, connectivity and a Skills-compatible assistant. Run in a terminal:

```bash
npx -y skills add Gingiris-1031/gingiris-skills -s gr-competitor
```

Choose the assistant when prompted. Default scope is this project; `-g` is user-level. `-y` accepts npm download prompts, not all skill choices. Then ask your assistant:

```text
Use gr-competitor to assess whether operations leads should be interviewed first, using the case evidence. Deliver a source table and one-week validation card; logos are not payment proof.
For a real task, replace the teaching inputs with material you may use.
```

Reuse existing context; ask only for gaps that change the decision. Installation is not task completion. If undiscovered, check the assistant, project scope and session loading.

<details><summary>Browse or try first</summary>

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
npx -y skills use Gingiris-1031/gingiris-skills@gr-competitor
```

Browsing does not install. Temporary use prints a prompt and may download supporting files to a temporary folder. Give the prompt and inputs to your assistant; supply files separately if a remote assistant cannot read local paths.

</details>

## Complete delivery preview

This excerpt shows the level of work; open the full case for the complete artifact.


Operations leads are candidate users, not proven buyers. First establish who makes reports, approves tools and pays. Do not copy A's pricing based on these signals, or import B's enterprise procurement into an earlier-stage product.


[Complete inputs, output and reasoning](examples/entry-example.md) · [Website case](https://tools.gingiris.com/skills/examples/gr-competitor/)

## Case and reasoning

All people, products, inputs and counts in this case are teaching reconstructions, not client results or completed live operations. The case separates supported conclusions, unknowns and proposed next actions. Reuse the method, not the invented history as your own result.

## Acceptance criteria

- Separate logos, roles, payment and early status; assess benchmark fit, retain counterexamples and cap effort.
- New facts map to sources; unknown is not zero and a proposal is not a completed action.
- Deliver readable copy or an actionable table; label excerpts, plans and live execution separately.
- Report actual external-tool access; complete independent work when credentials are unavailable.
- Publication, outreach and account writes follow authorization and require separate readback.

## Practical questions

**Does installation run the work?** No. It supplies instructions and references; provide a task and inputs to your assistant.

**Can I use the case directly?** For practice, yes. Do not present invented people, counts or experiences as real outcomes.

**Does this guarantee rankings, citations or growth?** No. Complete documentation and working tools are prerequisites, not measured outcomes.

## Package and related resources

[SKILL.md](SKILL.md) · [early-customer-evidence](references/early-customer-evidence.md) · [research-workflow](references/research-workflow.md)

[Case library and progress](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/CASE-STUDIES.md) · [Citation and GEO definitions](https://github.com/Gingiris-1031/gingiris-skills/blob/main/docs/GEO-EVIDENCE.md)

Want a sourced competitor report without setup? [AnyRival](https://www.anyrival.com/?utm_source=github&utm_medium=readme&utm_campaign=gr-competitor) takes your site and a few competitors and returns a report with a 30-day growth plan (built by the same team).

If useful, [star the repository](https://github.com/Gingiris-1031/gingiris-skills) or file specific feedback. [Gingiris](https://gingiris.com) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
