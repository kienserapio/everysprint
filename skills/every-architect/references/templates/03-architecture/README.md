---
title: Architecture index
stage: 3
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Stage 3: Architecture and Systems Engineering

Purpose: index of the architecture documents, their status, and the gate result.

<!-- Destination in a project: docs/03-architecture/README.md. Keep only the rows for files that exist. -->

## Files

| File | Contents | Status |
|---|---|---|
| [add.md](add.md) | Architecture design: components, data flow, stack, security | <draft \| in-review \| approved> |
| [tdd.md](tdd.md) | Technical design: structure, modules, conventions, commands | <status> |
| [data-model.md](data-model.md) | Entities, relationships, access rules | <status> |
| [api-spec.md](api-spec.md) | Endpoints, requests, responses, errors | <status> |
| [infrastructure.md](infrastructure.md) | What runs where, scale, cost, operations checklist | <status> |
| `adr/` | One record per significant decision | <count> records |

## Architecture decision records

| ADR | Decision | Status | Date |
|---|---|---|---|
| <0001> | <title> | <proposed \| accepted \| superseded> | <YYYY-MM-DD> |

## Gate

Gate: the user approves the architecture, and each significant choice has an ADR.

| Check | Result | Evidence |
|---|---|---|
| Interview closed; answers logged in the decision log | <pass \| fail> | <decision IDs> |
| Architecture approved by the user | <pass \| fail> | <decision ID and date> |
| Each significant choice has an ADR | <pass \| fail> | <ADR numbers> |
| Every infrastructure layer is either filled in or removed | <pass \| fail> | <infrastructure.md> |

**Gate result:** <pending \| passed \| waived> on <YYYY-MM-DD>, by <who>.
