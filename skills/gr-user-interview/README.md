# User Interview Execution

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn interview observations into testable requirements, priorities and a follow-up check.

## Get started

Requires an agent with Skills support and Node.js/npm for this installer. Choose your target agent when prompted.

```bash
npx skills@1.7.4 add Gingiris-1031/gingiris-skills --skill gr-user-interview
```

Ask your agent:

```text
Use gr-user-interview. Review these five interviews. Separate observed workarounds from feature requests and define one change we can validate in a follow-up session.
```

**Bring:** Current decision, intended sample, original notes, real user task and follow-up conditions. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Screening and interview plan.
- Evidence synthesis.
- Requirement and acceptance card.
- Follow-up plan.

## Example

*Illustrative output; replace the sample context with your own.*

| Observed task | Candidate requirement | Acceptance check |
|---|---|---|
| A user exports a table to compare two cohorts | Preserve the two-cohort comparison in the product | The user completes that comparison without exporting |

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [cold start decision card](references/cold-start-decision-card.md)
- [interview recovery](references/interview-recovery.md)
- [research to acceptance](references/research-to-acceptance.md)
- [templates](references/templates.md)

Interview counts and positive feedback do not establish PMF. Recruitment and outreach require appropriate authorization.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Related workflows

- [User Research and Cold-Start Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-user-interview)
- [Competitor Analysis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor)
- [Solo Service Validation](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-opc-service-validation)

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
