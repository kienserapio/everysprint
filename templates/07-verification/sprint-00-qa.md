---
title: Sprint 00 QA report
stage: 7
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Sprint 00 QA report

Purpose: the independent verifier's findings for this sprint: each check, its result, and the evidence.

<!-- Copy to docs/07-verification/sprint-NN-qa.md. Written by an agent that did not build the sprint. Every result needs evidence the verifier produced itself. A check that could not be run is "not run", never "pass". The verifier does not fix anything. -->

## Summary

| Field | Value |
|---|---|
| Sprint plan | `docs/04-planning/sprints/sprint-NN.md` |
| Verifier | <agent or role; confirm it did not build this sprint> |
| Date | <YYYY-MM-DD> |
| Build reviewed | <base commit>..<head commit> |
| Environment | <local \| preview \| staging>, <browser and device or runtime> |
| Verdict | <pass \| fail> |
| Open blockers | <n> |

## Automated checks

| Check | Command | Result | Evidence |
|---|---|---|---|
| Typecheck | `<command>` | <pass \| fail \| not run> | <output summary> |
| Lint | `<command>` | <result> | <output summary> |
| Tests | `<command>` | <result> | <n passed, n failed> |
| Build | `<command>` | <result> | <output summary> |

## Acceptance checks

<!-- One row per acceptance check in the sprint plan, in the same order. -->

| Task | Check | Result | Evidence |
|---|---|---|---|
| <task ID> | <check text from the plan> | <pass \| fail \| not run> | <what was done and observed; screenshot path> |

## Responsive layout

| Page | 360 | 768 | 1280 | Screenshots |
|---|---|---|---|---|
| <page> | <pass \| fail> | <pass \| fail> | <pass \| fail> | `screenshots/sprint-NN/<file>` |

## Accessibility

Target: WCAG 2.2 level AA.

| Check | Method | Result | Evidence |
|---|---|---|---|
| Contrast | <tool> | <result> | <pairs checked> |
| Keyboard access and focus order | Manual | <result> | <pages checked> |
| Focus visibility | Manual | <result> | |
| Names, roles, and labels | <tool and manual> | <result> | |
| Target size | Manual | <result> | |
| Reduced motion | System setting | <result> | |

## Security

| Check | Result | Evidence |
|---|---|---|
| Access rules enforced on the server | <result> | <how it was tested> |
| Input validated | <result> | |
| No secrets in the repository or client bundle | <result> | <search performed> |
| Dependency changes reviewed | <result> | <packages added> |

## Documents in sync

| Document | Matches the code | Notes |
|---|---|---|
| `docs/03-architecture/tdd.md` | <yes \| no> | <drift found> |
| <other technical documents> | <yes \| no> | |

## Blockers

<!-- A blocker stops the sprint from closing. Give enough detail to reproduce it. -->

| ID | Finding | Where | Steps to reproduce | Expected | Actual | Status |
|---|---|---|---|---|---|---|
| B-1 | <finding> | <file, page, or route> | <steps> | <expected> | <actual> | <open \| fixed and re-verified> |

## Non-blocking notes

| ID | Note | Where | Suggested follow-up |
|---|---|---|---|
| N-1 | <observation> | <location> | <next sprint \| backlog \| none> |

## Re-verification

<!-- Added after fixes. The verifier reruns the failed checks and anything the fix could have affected. -->

| Blocker | Fix commit | Rechecked | Result | Evidence | Date |
|---|---|---|---|---|---|
| B-1 | <commit> | <checks rerun> | <pass \| fail> | <evidence> | <YYYY-MM-DD> |

## Verdict

<!-- One paragraph: pass or fail, the number of open blockers, and what must happen before the sprint can close. -->
