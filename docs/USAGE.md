# From discovery to a first useful result

Run `npx -y skills add Gingiris-1031/gingiris-skills -l` in a terminal and choose the closest task description. CLI 1.10.0 found 66 skills on 2026-12-03; the inventory may change.

## Try once

```bash
npx -y skills use Gingiris-1031/gingiris-skills@xiaohongshu-founder-ip
```

This prints a prompt for your assistant and may download supporting files to a temporary directory. It does not complete the business task and is not a zero-file operation. Supply your task and source materials with the prompt. Remote assistants may need the referenced local files uploaded separately.

## Install for repeated use

```bash
npx -y skills add Gingiris-1031/gingiris-skills --skill xiaohongshu-founder-ip
```

Choose your assistant. The default scope is the current project; add `-g` for user-level installation. `npx -y` accepts npm's download prompt, not the skill-install choices. Then ask your assistant:

> Use xiaohongshu-founder-ip. In five interviews, three users could not find export. We changed the label but have no outcome data. Write one Chinese note for early-stage founders, three titles and card specifications. Do not publish.

Review the complete draft, evidence boundaries, card specification and unresolved checks. Card JSON is not rendered artwork.

## Three useful starting tasks

- Competitor research: provide product/competitor URLs, market stage and the decision; request sources and one bounded experiment.
- Content operations: provide reader questions, product evidence, channels and quantity; request full drafts, keyword intent, channel adaptations and claim checks.
- Xiaohongshu: provide firsthand material, reader and quantity; reuse other available context.

For shared context, explicitly ask the assistant to read the [optional project brief](../templates/growth-project-brief.md). Preserve sources, dates, assumptions and unresolved questions across handoffs.

## Check and update

`npx -y skills list` shows project installations; `npx -y skills list -g` shows user-level installations. `npx -y skills update` checks updates. If discovery fails, check the selected assistant, installation scope and session reload requirements. Distinguish network/authentication failures from content failures. Installation supplies neither credentials nor permission to publish.
