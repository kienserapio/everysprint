---
title: Operations index
stage: 8
status: approved
owner: maintainer
last_synced: 9d20c7e
---

# Stage 8: Deployment Engineering and Operations

Purpose: index of the operations documents and the gate result.

## Files

| File | Contents | Status |
|---|---|---|
| [deploy.md](deploy.md) | Environments, releasing, DNS, monitoring, rollback, release record | approved |

In lite mode, the operations and rollback sections live inside the deploy runbook.

## Gate

Gate: monitoring is live and the rollback has been tried once.

| Check | Result | Evidence |
|---|---|---|
| Uptime check alerts a real person | pass | Test alert on 2026-11-03 |
| Analytics receives events | pass | Test events on 2026-11-03 |
| Rollback tried | pass | Rehearsal on 2026-11-03, 3 minutes |
| Production release approved by the owner | pass | Approved before release, 2026-11-03 |

**Gate result:** passed on 2026-11-03.
