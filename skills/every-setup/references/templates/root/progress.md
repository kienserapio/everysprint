# Progress ledger

One row per task. Update the row when the status changes. Evidence must be something another agent can check: a command and its result, a file path, a commit, or a report.

Status values: `todo`, `in-progress`, `blocked`, `built`, `verified`.

A task is `built` when its builder says the acceptance checks pass. It is `verified` only when the independent verifier's report says so.

| Sprint | Task | Status | Evidence | Date |
|---|---|---|---|---|
| <01> | <task id and short name> | <status> | <command result, file, commit, or report path> | <YYYY-MM-DD> |

## Blocked

<!-- Delete this section when nothing is blocked. -->

| Task | Blocked by | Owner | Since |
|---|---|---|---|
| <task id> | <what is missing> | <who can unblock it> | <YYYY-MM-DD> |
