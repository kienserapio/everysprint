---
title: Evaluation index
stage: ai-track
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Evaluations

Purpose: index of the evaluation suites, what each measures, the thresholds, and the record of results.

<!-- Destination in a project: docs/ai/evals/README.md. Evaluation sets are written before the feature is built and grow whenever a failure is found in use. -->

## Rules

1. Every AI feature has at least one suite before it is built.
2. Cases come from real or realistic inputs, including hard and adversarial ones. No real personal data.
3. Every failure found in verification or production becomes a new case.
4. A prompt or model change ships only when its suites meet their thresholds.
5. Record which model graded a model-graded suite, and check the grader against human judgment on a sample.

## Suites

| Suite | Feature | Measures | Cases | Grader | Threshold | Location |
|---|---|---|---|---|---|---|
| <name> | <feature ID> | <what is scored> | <n> | <exact match \| rubric \| model-graded \| human> | <minimum score> | `<file or folder>` |

## Case format

```json
{
  "id": "<case id>",
  "input": "<input, or a reference to a fixture>",
  "expected": "<expected output or the properties it must have>",
  "tags": ["<normal | edge | adversarial>"],
  "source": "<where the case came from>"
}
```

## Coverage

| Category | Cases | Notes |
|---|---|---|
| Normal use | <n> | |
| Edge cases | <n> | <empty input, very long input, other languages> |
| Adversarial | <n> | <injection attempts, requests outside scope> |
| Past failures | <n> | <each linked to the finding it came from> |

## How to run

```bash
<command to run all suites>
<command to run one suite>
```

## Results

<!-- Append a row for every recorded run. Never overwrite. -->

| Date | Suite | Prompt version | Model | Score | Threshold | Result | Cost of run | Commit |
|---|---|---|---|---|---|---|---|---|
| <YYYY-MM-DD> | <suite> | <version> | <model> | <score> | <threshold> | <pass \| fail> | <amount> | <commit> |

## Known failures

| Case | Suite | Failing since | Cause | Plan |
|---|---|---|---|---|
| <case id> | <suite> | <date> | <cause> | <fix \| accept, with decision ID> |
