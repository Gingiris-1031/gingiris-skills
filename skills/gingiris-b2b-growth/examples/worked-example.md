# Unchanged paid-account count: inspect activation before discounting

> Teaching reconstruction: fictional product, invented data and proposed actions. It draws on recurring operating questions, not an identifiable client record. No client name, original quotation or actual performance result is reproduced.

## 1. Situation and decision

A fictional team reports more trials but an unchanged number of paid accounts and proposes a discount. Only one cohort export is available, so the reported trend cannot be verified. Support notes suggest that importing the first dataset may be a blocker.

## 2. Supplied inputs

| Teaching cohort, observed at trial day 14 | Count |
|---|---:|
| Eligible trials | 40 |
| Imported a valid dataset | 12 |
| Completed the first report | 8 |
| Paid by the observation cutoff | 4 |
| Known acquisition mix | Not supplied |

These invented numbers are a training fixture, not a customer result. The funnel counts describe nested stages; they do not prove what caused payment.

## 3. Copyable request

```text
Use gingiris-b2b-growth. Our team reports more trials but an unchanged paid-account count. Using the supplied cohort, diagnose the first activation blocker and compare self-service with an optional assisted-first-import experiment. Do not infer revenue or a trend from one cohort.
Use the teaching fixture above. Keep invented evidence labeled; return a draft without publishing.
```

## 4. Complete worked delivery

### Diagnosis

Import completion is 12/40 = 30%; report completion is 8/40 = 20%; observed trial-to-paid is 4/40 = 10%. These percentages share the trial denominator. The 4/8 ratio uses report completers instead and must not be presented as trial conversion.

The largest observed drop is before a valid import. This supports investigating setup friction first. It does not prove pricing is correct, and a small cohort cannot choose PLG versus SLG on its own.

### Decision and experiment

| Item | Working plan |
|---|---|
| Immediate decision | Keep current pricing while testing assisted first import |
| Eligible group | Next users with the same intended reporting task and supported file format |
| Intervention | Offer one optional import walkthrough; record whether it is accepted |
| Comparable observation | Same trial age, acquisition source and eligibility where available |
| Primary behavior | Valid import followed by a first report |
| Guardrail | Record support minutes and repeated manual repairs |
| Review rule | Decide after the preset observation window; small samples remain descriptive |

### Ready-to-use invitation

“Would it help to work through your first sample import together? We can check the file format and get one report running. This is optional; we will not change your plan or import production data without your agreement.”

### Interview questions

1. What decision should the first report help you make?
2. What did you try before asking for help?
3. Who owns the data and who approves a paid plan?
4. If the report were working today, what would still stop adoption?

### Decision after the test

If the task completes only with repeated bespoke work, investigate a service-assisted segment and its costs. If users complete the task independently but will not buy, investigate value and buying process. Do not declare either outcome before the test.

### Explicit experiment boundaries

Teaching design: enroll the next ten eligible trials and observe each through trial day 14. Offer at most 30 minutes of optional assistance per trial; log time even if the import fails. These are chosen limits, not observed performance. If the product requires repeated bespoke repair, stop scaling the support offer and review the product or service scope.

Users self-select into assistance. Comparing those who accepted with those who declined does not identify the causal effect of help. Report descriptive completion and support-cost evidence; a causal comparison needs a separately designed study. One cohort provides no revenue series and cannot confirm the reported trend in trial or paid-account counts.

## 5. Why this decision

Discounting before observing activation could mask an unresolved product task. The support offer tests a concrete blocker while preserving pricing and buyer consent.

## 6. Acceptance and next run

Recalculate each denominator; define trial age; identify missing channel mix; separate a paid account from revenue; label the proposal as unrun until actual receipts exist.

Replace the fixture with your own permitted materials before making real-world claims. Record missing inputs as unknown. Outcomes remain unmeasured until an authorized real run supplies evidence.

[Back to the usage guide](../README.md)
