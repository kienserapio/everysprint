---
title: Planning index
stage: 4
status: approved
owner: maintainer
last_synced: 3fa7b15
---

# Stage 4: Implementation Planning

Purpose: index of the planning documents, their status, and the gate result.

## Files

| File | Contents | Status |
|---|---|---|
| [roadmap.md](roadmap.md) | Sprints in order, what each delivers, requirement traceability | approved |
| [sprints/](sprints/sprint-01.md) | One plan per sprint | 3 plans |

Lite mode kept the test checks inside each sprint plan.

## Sprints

| Sprint | Goal | Tasks | Status |
|---|---|---|---|
| [sprint-01.md](sprints/sprint-01.md) | Foundation, Home, and Visit | 5 | verified, 2026-10-16 |
| [sprint-02.md](sprints/sprint-02.md) | Menu, Our story, and Custom orders | 5 | verified, 2026-10-22 |
| [sprint-03.md](sprints/sprint-03.md) | Search, performance, accessibility, launch readiness | 6 | verified, 2026-10-29 |

## Gate

Gate: every task has acceptance checks and fits one agent.

| Check | Result | Evidence |
|---|---|---|
| Every must-have requirement maps to at least one task | pass | Traceability table in the roadmap |
| Every task has acceptance checks that can be run or observed | pass | 16 tasks, 3 to 6 checks each |
| Every task fits one agent in one session | pass | Largest task: S02-T2 Menu page, one page and three components |
| Dependencies between tasks are stated | pass | Task tables in each sprint plan |

**Gate result:** passed on 2026-10-08, checked by the maintainer.
