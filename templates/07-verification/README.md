---
title: Verification index
stage: 7
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Stage 7: Independent Verification and Validation

Purpose: index of the verification reports and the gate result for each sprint.

<!-- Destination in a project: docs/07-verification/README.md. Reports are written by an independent verifier with fresh context. The verifier reports and never fixes. Screenshots go in screenshots/. -->

## Reports

| Sprint | QA report | Design QA report | Verdict | Open blockers | Date |
|---|---|---|---|---|---|
| 01 | `sprint-01-qa.md` | `sprint-01-design-qa.md` | <pass \| fail> | <n> | <YYYY-MM-DD> |

## Gate

Gate: zero open blockers, and documents in sync. The gate is checked for each sprint; a sprint cannot close until it passes.

| Sprint | Open blockers | Documents in sync | Result |
|---|---|---|---|
| 01 | <n> | <yes \| no> | <pending \| passed \| waived> |

**Gate result:** <pending \| passed \| waived> on <YYYY-MM-DD>, by <who>.
