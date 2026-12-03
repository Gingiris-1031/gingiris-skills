# An interview observation becomes an acceptance test

## Brief

In this fictional interview, a user exports a table and compares two cohorts in a spreadsheet. The product team asks whether it should build a more prominent export button.

## Follow the task

Ask what comparison the user needs, how often it occurs and what happens after export. A requested interface change is one possible solution; the underlying task may be comparing the cohorts.

## Synthesis

| Layer | Example |
|---|---|
| Observation | The user leaves the product to compare two cohorts |
| Task | Understand which cohort behaves differently |
| Candidate explanation | The current product does not support the required comparison |
| Alternative | The user needs a calculation available only in the spreadsheet |
| Next probe | Ask the user to walk through the spreadsheet calculation |

## Requirement card

**Candidate requirement:** Compare two selected cohorts with the relevant measure visible in one view.

**Evidence:** One observed workflow. Prevalence and priority are not established.

**Acceptance task:** Give a participant the same comparison question. Observe whether they can select the two cohorts, interpret the result and explain their conclusion without exporting.

**Failure signal:** The participant still exports because a required calculation or context is absent.

**Next decision:** Improve the comparison, improve export, or defer the feature based on the task evidence and delivery cost.

## Handoff

Keep participant statements separate from the team's interpretation. Attach the observed workflow and unresolved questions to the requirement; a quote by itself is not a validated priority. This is an illustrative acceptance design, not a completed usability test.
