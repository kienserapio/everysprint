---
title: Architecture index
stage: 3
status: approved
owner: maintainer
last_synced: 9d20c7e
---

# Stage 3: Architecture and Systems Engineering

Purpose: index of the architecture documents, their status, and the gate result.

## Files

| File | Contents | Status |
|---|---|---|
| [tdd.md](tdd.md) | Technical design: architecture summary, structure, modules, data files, conventions, commands | approved |
| [infrastructure.md](infrastructure.md) | What runs where, scale, cost, operations checklist | approved |

## Architecture decisions

Lite mode records architecture choices in the [decision log](../DECISIONS.md) instead of separate ADR files.

| Decision | Choice | Date |
|---|---|---|
| D-8 | Static site generated at build time; no server code, no database | 2026-10-07 |
| D-9 | Content in data files; the maintainer updates them on request | 2026-10-07 |
| D-10 | Static host with preview deploys; the bakery owns the accounts | 2026-10-07 |
| D-11 | Uptime check and cookieless analytics; no error-tracking service | 2026-10-07 |
| D-17 | Today's weekday is computed in the browser | 2026-10-15 |

## Gate

Gate: the user approves the architecture, and each significant choice is recorded.

| Check | Result | Evidence |
|---|---|---|
| Interview closed; answers logged in the decision log | pass | D-8 to D-11 |
| Architecture approved by the owner | pass | D-12, 2026-10-07 |
| Each significant choice is recorded | pass | Table above |
| Every infrastructure layer is either filled in or removed | pass | [infrastructure.md](infrastructure.md) |

**Gate result:** passed on 2026-10-07, approved by the owner.
