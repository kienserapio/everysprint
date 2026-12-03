---
title: Design index
stage: 5
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Stage 5: Design Engineering

Purpose: index of the design documents, their status, and the gate result.

<!-- Destination in a project: docs/05-design/README.md. Keep only the rows for files that exist. Reference images go in references/. -->

## Files

| File | Contents | Status |
|---|---|---|
| [ux-spec.md](ux-spec.md) | Site map, flows, screen-by-screen content and behavior | <draft \| in-review \| approved> |
| [design-system.md](design-system.md) | Tokens, components, states, accessibility rules | <status> |
| [component-inventory.md](component-inventory.md) | Every component, its source, and where it is used | <status> |
| [motion-plan.md](motion-plan.md) | What moves, why, and with which tokens | <status> |
| `references/` | Reference images and what to take from each | <count> files |

## Gate

Gate: the user approves the design system and key screens, and contrast passes WCAG 2.2 AA.

| Check | Result | Evidence |
|---|---|---|
| Interview closed; answers logged in the decision log | <pass \| fail> | <decision IDs> |
| Design system approved by the user | <pass \| fail> | <decision ID and date> |
| Key screens approved by the user | <pass \| fail> | <screens, decision ID> |
| Every text and background pair passes WCAG 2.2 AA contrast | <pass \| fail> | <contrast table in design-system.md> |

**Gate result:** <pending \| passed \| waived> on <YYYY-MM-DD>, by <who>.
