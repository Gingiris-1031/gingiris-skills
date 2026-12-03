<p><a href="https://gingiris.com"><img src="https://raw.githubusercontent.com/Gingiris-1031/gingiris-skills/main/docs/assets/gingiris-wordmark.png" alt="Gingiris" width="210"></a></p>

# User Research and Cold-Start Playbook

[中文](README.zh-CN.md) · [All skills](https://github.com/Gingiris-1031/gingiris-skills)

Plan interviews, Beta tasks and cohort follow-up around observed behavior and adoption barriers.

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
npx -y skills use Gingiris-1031/gingiris-skills@gingiris-user-interview
```

This prints a prompt and may download supporting files into a temporary directory. Give the prompt and your task/materials to your assistant; the command does not perform the task itself. A remote assistant needs the referenced files supplied separately if it cannot access the local temporary path.

**Install this skill for ongoing use:**

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill gingiris-user-interview
```

Select your assistant when prompted. Installation defaults to the current project; add `-g` for user-level scope. `npx -y` accepts npm's package download prompt, not the skill install choices. You do not need the entire collection to try one skill.

Then explicitly ask your assistant to use `gingiris-user-interview` with the task example below. If it is not discovered, check the selected assistant and project scope, and reload the session as that assistant requires.


## Example request

Ask your agent:

```text
Use gingiris-user-interview. Plan a small Beta cohort for our new workflow. Include active and stalled users, a real task to observe, follow-up questions and criteria for changing the onboarding.
```

**Bring:** Product task, user segments, available behavioral data, interview access and pilot resources. You can start with the context already available; the agent should ask for material gaps.

## What you get

- Research plan.
- Task-based Beta design.
- Adoption barriers.
- Cohort follow-up and cold-start decision card.

## Example

*Illustrative output; replace the sample context with your own.*

Cohort segment → real task → observed friction → revised onboarding → repeat task and follow-up result.

## How this workflow approaches the task

### 1. Frame the decision

Choose the user task, comparison stage and decision the research must support. A broad topic becomes a bounded question before collecting more sources.

### 2. Build the evidence

Keep observations, source dates and interpretations separate. Use alternative explanations to decide which missing fact is worth investigating next.

### 3. Make the handoff

Turn the finding into an experiment, a requirement or a follow-up task with an observable check. Preserve unresolved questions beside the recommendation.

**A useful checkpoint:** Cohort segment → real task → observed friction → revised onboarding → repeat task and follow-up result.

## Inside the package

- [SKILL.md](SKILL.md): workflow and task instructions.
- [cold start decision card](references/cold-start-decision-card.md)
- [cold start ops](references/cold-start-ops.md)
- [interview guide](references/interview-guide.md)
- [interview recovery](references/interview-recovery.md)

Historical case metrics are context, not universal activation or payment benchmarks.

Live research, private data and account actions depend on the tools and authorization available in your agent.

## Choose this or a related workflow

| Workflow | Best next task |
|---|---|
| **User Research and Cold-Start Playbook** | Plan interviews, Beta tasks and cohort follow-up around observed behavior and adoption barriers. |
| [User Interview Execution](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-user-interview) | Turn interview observations into testable requirements, priorities and a follow-up check. |
| [Competitor Analysis](https://github.com/Gingiris-1031/gingiris-skills/tree/main/skills/gr-competitor) | Run a focused competitor scan and connect the findings to customer hypotheses and a concrete next decision. |

[All skills](https://github.com/Gingiris-1031/gingiris-skills#choose-a-workflow) · [Support](https://github.com/Gingiris-1031/gingiris-skills#support) · [MIT license](https://github.com/Gingiris-1031/gingiris-skills/blob/main/LICENSE)
