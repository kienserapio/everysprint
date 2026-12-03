---
title: Sprint 00 log
stage: 6
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Sprint 00 log

Purpose: what was built in this sprint, by which task, with the evidence, and what was learned.

<!-- Copy to docs/06-development/sprint-logs/sprint-NN.md. The sprint executor adds an entry as each task is built. The independent verifier does not read this log before finishing its own checks. -->

## Summary

| Field | Value |
|---|---|
| Sprint plan | `docs/04-planning/sprints/sprint-NN.md` |
| Started | <YYYY-MM-DD> |
| Built | <YYYY-MM-DD> |
| Base commit | <commit> |
| Head commit | <commit> |
| Tasks built | <n of n> |

## Task entries

### <task ID>: <short name>

| Field | Value |
|---|---|
| Built by | <agent or role> |
| Date | <YYYY-MM-DD> |
| Branch | <branch> |
| Commits | <commits> |

**What changed**

- <file or module>: <change in one line>

**Acceptance checks**

| Check | Result | Evidence |
|---|---|---|
| <check from the sprint plan> | <pass \| fail> | <command and output summary, or screenshot path> |

**Deviations from the plan**

<!-- Anything built differently from the plan or the technical design, and why. Write "None" if none. -->

**Not done**

<!-- Anything in the task that was left out, and why. Write "Nothing" if complete. -->

<!-- Copy the entry for each task. -->

## Gate checks

Run at the head commit, after all tasks are built.

| Check | Command | Result |
|---|---|---|
| Typecheck | `<command>` | <pass \| fail> |
| Lint | `<command>` | <pass \| fail> |
| Tests | `<command>` | <n passed, n failed> |
| Build | `<command>` | <pass \| fail> |
| Application runs | `<command>` | <pass \| fail> |

## Fixes after verification

<!-- Added when the verifier reports blockers. One row per finding. -->

| Finding | Fix | Commit | Re-verified |
|---|---|---|---|
| <finding ID from the QA report> | <what was changed> | <commit> | <yes, date \| pending> |

## Documents updated

| Document | Change |
|---|---|
| <path> | <what was synced> |

## Notes for the next sprint

<!-- Things the next builder should know: surprises, shortcuts taken, follow-up work. -->

- <note>
