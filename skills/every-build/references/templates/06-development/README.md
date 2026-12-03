---
title: Development index
stage: 6
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Stage 6: Agentic Development

Purpose: index of the development documents, the sprint logs, and the gate result.

<!-- Destination in a project: docs/06-development/README.md. Keep only the rows for files that exist. -->

## Files

| File | Contents | Status |
|---|---|---|
| [conventions.md](conventions.md) | How code is written, committed, and reviewed in this project | <draft \| in-review \| approved> |
| `sprint-logs/` | One log per sprint: what was built and what was learned | <count> logs |

## Sprint logs

| Sprint | Log | Tasks built | Build status |
|---|---|---|---|
| 01 | `sprint-logs/sprint-01.md` | <n of n> | <in-progress \| built \| verified> |

## Gate

Gate: typecheck, lint, and tests pass, and the application runs. The gate is checked for each sprint.

| Sprint | Typecheck | Lint | Tests | Application runs | Commit |
|---|---|---|---|---|---|
| 01 | <pass \| fail> | <pass \| fail> | <pass \| fail, with counts> | <pass \| fail> | <commit> |

**Gate result:** <pending \| passed \| waived> on <YYYY-MM-DD>, by <who>.
