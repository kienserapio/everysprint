---
title: Sprint 00: <goal>
stage: 4
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Sprint 00: <goal>

Purpose: the plan for one sprint, written so that each task can be handed to one agent with no other context.

<!-- Copy to docs/04-planning/sprints/sprint-NN.md. A task fits one agent when it can be finished in one session, touches a known set of files, and has checks that can be run. Split anything larger. -->

## Goal

<!-- One sentence. -->

## Visible result

<!-- What the user will be able to see or do when this sprint is verified. -->

## Inputs

| Document | Why it is needed |
|---|---|
| `docs/02-requirements/prd.md` | <requirement IDs covered> |
| `docs/03-architecture/tdd.md` | <sections that apply> |
| `docs/05-design/design-system.md` | <tokens and components used> |

## Tasks

| ID | Task | Requirement | Depends on | Parallel with | Size |
|---|---|---|---|---|---|
| S00-T1 | <short name> | <FR-n> | <nothing \| task ID> | <task IDs or "none"> | <small \| medium> |

### S00-T1: <short name>

**What to build:** <two or three sentences describing the outcome, not the steps>

**Files expected to change:** <paths or directories>

**Acceptance checks**

- [ ] <observable behavior or command result>
- [ ] <observable behavior or command result>
- [ ] Typecheck, lint, and tests pass

**Recommended skills (load if installed):** <skills, or "none">

**Notes:** <constraints, edge cases, decisions that apply (D-n)>

<!-- Copy the task block for each task. -->

## Sprint acceptance

<!-- Checks that apply to the sprint as a whole, beyond the per-task checks. The independent verifier runs these. -->

- [ ] Every task's acceptance checks pass
- [ ] The application builds and runs
- [ ] <end-to-end flow that must work>
- [ ] Layout holds at 360, 768, and 1280 pixels wide
- [ ] Technical documents match the code

## Out of scope

<!-- Things a builder might be tempted to do in this sprint, and where they belong instead. -->

- <item>: <sprint or "not planned">

## Risks

| Risk | Sign | Response |
|---|---|---|
| <risk> | <how it shows up> | <what to do> |
