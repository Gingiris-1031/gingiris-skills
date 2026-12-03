# Competitor Analysis

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Run a focused competitor scan and connect the findings to customer hypotheses and a concrete next decision.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-competitor
```

Ask your agent:

```text
Use gr-competitor. Investigate who appears to buy this competitor. Distinguish named case studies, free users and verified payment evidence, then suggest whom we should interview.
```

**Bring:** Product and competitor URLs, user task, business model, decision and time limit. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Scope and selection rationale.
- Dated sources.
- Unknowns and counterevidence.
- Experiment handoff.

## Example

*Illustrative output; replace the sample context with your own.*

Public logo → payment status unknown → dated case study → buyer-role hypothesis → interview screening question.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [early customer evidence](references/early-customer-evidence.md)
- [research workflow](references/research-workflow.md)

This is a compact entry to the maintained competitor method; it does not provide a separate dataset or hidden customer records.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [Competitor Research Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/competitor-research-playbook)
- [User Interview Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-user-interview)
- [Solo Service Validation](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-opc-service-validation)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
