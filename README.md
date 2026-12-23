# Delivery Pipeline (Simulated) — Repository Workflow

## Important data note
This package contains a **clearly labeled synthetic demonstration CSV**
because the original `practice-data.csv` was not uploaded in this chat.
Replace `data/practice-data.csv` with the original supplied file before
final submission. Keep the original unchanged elsewhere and retain the
supplied field names and units. `data/data-dictionary.csv` is a readable
transcription of the photographed dictionary; check it against the
original file because the photo truncates some descriptions.

## Project purpose
Demonstrate a Git branch workflow, automated CSV validation, test evidence,
and a protected release path for a fictional delivery pipeline.

## Required fields
`run_id`, `stage`, `status`, `duration_seconds`, `version`

## Validation assumptions
- All five required columns must exist.
- Each required value must be non-blank.
- `duration_seconds` must be numeric and non-negative.
- No allowed-value list for `stage`, `status`, or `version` was visible
  in the supplied brief/dictionary image, so this project does not invent one.
- These are project validation assumptions, not confirmed business rules.

## Run locally
Requires Python 3.9 or later; no third-party packages are needed.

```bash
python -m src.validate data/practice-data.csv
python -m unittest discover -s tests -v
```

## Suggested branch workflow
- `main`: protected stable/release branch
- `develop`: integration branch
- `feature/<name>`: individual changes
- `release/<version>`: release preparation

Example commands:

```bash
git init
git add .
git commit -m "Initial repository workflow"
git branch -M main
git branch develop
git switch -c feature/validation
```

Push to your Git hosting service, then create pull requests:
`feature/*` -> `develop`, and approved release changes -> `main`.

## Protect the release path
In GitHub, open Settings -> Rules -> Rulesets (or Branches, depending
on the interface) and create a rule targeting `main`. Require pull
requests, require the `validate` status check, block force pushes, and
block deletion. If available, require an approval from another reviewer.
Verify the rule is active; repository YAML cannot create this server-side rule.

## Validation cases
Automated tests cover:
- T01 normal row: expected PASS
- T02 header-only/empty data: expected FAIL
- T03 negative duration: expected FAIL
- Additional case: blank required value: expected FAIL

Run the commands and capture your own terminal/CI output as evidence.
Do not claim a test passed until the observed output confirms it.

## Limitations
- Synthetic sample data is for demonstration only and is not the supplied
  24-record practice dataset.
- The original-to-output workflow is represented by preserving the input
  under `data/` and validating it without modifying it. No data cleaning
  or transformation is performed.
- Branch protection must be configured and verified in the hosting UI.
- Do not add credentials, personal information, or production data.
