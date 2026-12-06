# Show the first successful outcome before asking readers to install

> All people, products, inputs and counts in this case are teaching reconstructions, not client results or completed live operations.

## Fictional product facts

CsvCheck has `check.py`, reading a local CSV and checking required headers with Python 3.11 and no third-party dependencies. It reports missing columns without editing input. No UI, hosted service, automatic repair or real usage data exists. Commands below describe the fictional project, not a bundled script in this Skill.

## Before

“A powerful, flexible, intelligent data-quality platform that transforms your workflow.” The reader learns neither input nor output.

## Rewritten README core

# CsvCheck

Check a CSV for missing required columns before uploading it.

For small teams handing off CSVs. Supply a local file and required column names; receive a missing-column report. The input file is unchanged.

### Start

Requires Python 3.11 and this project's source:

```bash
python3 check.py sample.csv --required email,name
```

Sample input:

```csv
email
person@example.invalid
```

Expected output:

```text
Missing required columns: name
```

### Scope

Checks headers, not whether an email address is real. Does not fill missing data or upload files. Confirm permission before processing shared data.

### Troubleshooting

File not found: check the path. Missing columns: correct the source or revisit the real requirements. Invalid argument: inspect project help. Do not fabricate rows to pass a check.

## Acceptance record

The interface and expected output come from a fictional fact card; no real application has been executed. For a real project, run the shortest command in isolation, verify input hashes and output, then record the tested version. Logos, badges and star CTAs cannot substitute for this test. Unsupported cloud and auto-repair claims are omitted.

[Back to usage guide](../README.md)
