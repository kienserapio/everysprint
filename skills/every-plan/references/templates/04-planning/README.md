---
title: Planning index
stage: 4
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Stage 4: Implementation Planning

Purpose: index of the planning documents, their status, and the gate result.

<!-- Destination in a project: docs/04-planning/README.md. Keep only the rows for files that exist. -->

## Files

| File | Contents | Status |
|---|---|---|
| [roadmap.md](roadmap.md) | Sprints in order, what each delivers, dependencies | <draft \| in-review \| approved> |
| [test-plan.md](test-plan.md) | What is tested, at which level, and when | <status> |
| `sprints/` | One plan per sprint | <count> plans |

## Sprints

| Sprint | Goal | Tasks | Status |
|---|---|---|---|
| `sprints/sprint-01.md` | <goal> | <count> | <planned \| in-progress \| built \| verified> |

## Gate

Gate: every task has acceptance checks and fits one agent.

| Check | Result | Evidence |
|---|---|---|
| Every must-have requirement maps to at least one task | <pass \| fail> | <traceability table in roadmap.md> |
| Every task has acceptance checks that can be run or observed | <pass \| fail> | <sprint plans> |
| Every task fits one agent in one session | <pass \| fail> | <largest task and its size> |
| Dependencies between tasks are stated | <pass \| fail> | <sprint plans> |

**Gate result:** <pending \| passed \| waived> on <YYYY-MM-DD>, by <who>.
