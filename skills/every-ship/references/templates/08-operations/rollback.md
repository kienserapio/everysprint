---
title: Rollback runbook
stage: 8
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Rollback runbook

Purpose: how to return production to the last good release quickly, and the record that proves the steps work.

<!-- This is a technical document. The stage 8 gate requires that rollback has been tried once; record the rehearsal below. -->

## When to roll back

Roll back when any of these is true after a release:

- <a critical flow fails>
- <the error rate rises above the threshold>
- <data is being written incorrectly>

Fix forward instead only when the fix is small, understood, and faster than a rollback.

## Who can roll back

| Role | Can roll back | Needs approval from |
|---|---|---|
| <role> | <yes \| no> | <role or "no one"> |

## Rollback steps: application

Expected duration: <minutes>.

1. <identify the last good release: where to find it>
2. <the exact action or command that restores it>
3. <how to confirm production is serving the last good release>

```bash
<commands, if any>
```

## Rollback steps: database

<!-- Delete if there is no database. State which migrations are reversible and what happens to data written after the release. -->

| Migration type | Reversible | Method | Data written since release |
|---|---|---|---|
| <additive: new table or column> | <yes> | <method> | <kept \| lost> |
| <destructive: dropped or changed column> | <no, restore from backup> | <method> | <lost after the backup time> |

1. <step>

## Rollback steps: configuration

<!-- Environment variables, feature flags, DNS, third-party settings changed with the release. -->

1. <step>

## After rolling back

- [ ] Run the smoke checks from `deploy.md`
- [ ] Confirm the error rate is back to normal
- [ ] Tell the people affected
- [ ] Record the rollback in the release record in `deploy.md`
- [ ] Open a task for the cause; do not redeploy until it is understood

## What rollback does not undo

<!-- Emails sent, payments taken, webhooks delivered, data deleted, caches at the edge or in browsers. State how each is handled. -->

| Side effect | Handling |
|---|---|
| <side effect> | <what to do> |

## Rehearsal record

| Date | Environment | Rolled back from | Rolled back to | Duration | Result | Problems found | Performed by |
|---|---|---|---|---|---|---|---|
| <YYYY-MM-DD> | <staging \| production> | <commit> | <commit> | <minutes> | <success \| failure> | <problems and what was changed in this runbook> | <role> |
