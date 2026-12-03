---
title: Operations index
stage: 8
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Stage 8: Deployment Engineering and Operations

Purpose: index of the operations documents, their status, and the gate result.

<!-- Destination in a project: docs/08-operations/README.md. Keep only the rows for files that exist. -->

## Files

| File | Contents | Status |
|---|---|---|
| [deploy.md](deploy.md) | How a release reaches production | <draft \| in-review \| approved> |
| [operations.md](operations.md) | Monitoring, alerts, routine tasks, incident response | <status> |
| [rollback.md](rollback.md) | How to undo a release, and the record of the rehearsal | <status> |

## Production

| Field | Value |
|---|---|
| Production address | <address> |
| First release | <YYYY-MM-DD>, commit <commit> |
| Current release | <YYYY-MM-DD>, commit <commit> |

## Gate

Gate: monitoring is live, and rollback has been tried once.

| Check | Result | Evidence |
|---|---|---|
| Error tracking receives a test error | <pass \| fail \| not applicable> | <reference> |
| Analytics receives a test event | <pass \| fail> | <reference> |
| Uptime check alerts a real person | <pass \| fail> | <test alert, date> |
| Rollback tried once | <pass \| fail> | <rollback.md, rehearsal record> |
| Operations checklist in `docs/03-architecture/infrastructure.md` complete | <pass \| fail> | |

**Gate result:** <pending \| passed \| waived> on <YYYY-MM-DD>, by <who>.
