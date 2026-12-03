<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# User Interview Execution

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Turn interview observations into testable requirements, priorities and a follow-up check.

If this skill helps you, [give Gingiris Skills a star on GitHub](https://github.com/Gingiris-1031/gingiris-skills). Feedback and real use cases are welcome in Issues.

[Explore all skills](https://tools.gingiris.com/skills/) · [Gingiris](https://gingiris.com)


## Browse, try, then install

You need Node.js/npm, network access and an AI assistant that supports Skills. Run commands in a terminal; give the actual work request to your assistant.

**Browse without installing:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills -l
```

Tested with CLI 1.10.0 on 2026-12-03: `Found 66 skills`, with descriptions. The count can change. `skills list` instead lists skills already installed.

**Try without a permanent installation:**

```bash
npx -y skills use Gingiris-1031/gingiris-skills@gr-user-interview
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gr-user-interview
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gr-user-interview` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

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

## How this workflow approaches the task

### 1. Frame the decision

Choose the user task, comparison stage and decision the research must support. A broad topic becomes a bounded question before collecting more sources.

### 2. Build the evidence

Keep observations, source dates and interpretations separate. Use alternative explanations to decide which missing fact is worth investigating next.

### 3. Make the handoff

Turn the finding into an experiment, a requirement or a follow-up task with an observable check. Preserve unresolved questions beside the recommendation.

**A useful checkpoint:** Observation: user exports a table to finish a task → candidate requirement → prototype task → observable completion criterion.

## See the complete example

[Open the input brief, editorial decisions and finished output](examples/worked-example.md). This shows the level of detail to ask for—not only the names of the deliverables.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [cold start decision card](references/cold-start-decision-card.md)
- [interview recovery](references/interview-recovery.md)
- [research to acceptance](references/research-to-acceptance.md)
- [templates](references/templates.md)

Interview counts and positive feedback do not establish PMF. Recruitment and outreach require appropriate authorization.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **User Interview Execution** | Turn interview observations into testable requirements, priorities and a follow-up check. |
| [User Research and Cold-Start Playbook](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gingiris-user-interview) | Plan interviews, Beta tasks and cohort follow-up around observed behavior and adoption barriers. |
| [Competitor Analysis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor) | Run a focused competitor scan and connect the findings to customer hypotheses and a concrete next decision. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
