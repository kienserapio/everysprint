---
title: Decision log
stage: all
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Decision log

Purpose: the single record of what was decided, by whom, and what it affects. Agents read this before asking a question.

<!-- Destination in a project: docs/DECISIONS.md. -->

> **Append-only.** Never edit or delete a decided row. To change a decision, add a new row that names the row it supersedes, and mark the old row's ID in the "Supersedes" column of the new one.

## Open

Questions that are not decided yet. Each has an owner and a date it is needed by. When a question is decided, remove it from this table and add a row to "Decided".

| ID | Question | Options considered | Owner | Needed by |
|---|---|---|---|---|
| O-<n> | <the question, one decision only> | <option A; option B> | <who decides> | <stage or date> |

## Decided

| ID | Date | Question | Decision | Decided by | Affects | Supersedes |
|---|---|---|---|---|---|---|
| D-<n> | <YYYY-MM-DD> | <the question> | <the answer, with the reason in one line> | <user \| role> | <documents, stages, or sprints> | <D-n or blank> |

## Waived gates

<!-- A waived gate is a decision. Record who waived it and the risk accepted. Delete this section if no gate was waived. -->

| Date | Stage | Gate | Waived by | Risk accepted |
|---|---|---|---|---|
| <YYYY-MM-DD> | <n> | <gate text> | <user> | <what could go wrong> |
