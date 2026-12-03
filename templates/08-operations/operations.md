---
title: Operations runbook
stage: 8
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Operations runbook

Purpose: how the running system is watched, maintained, and repaired, and who does what when something goes wrong.

<!-- This is a technical document: it follows what is actually in place. No secrets in this file. Describe roles, not named individuals. -->

## Service overview

| Field | Value |
|---|---|
| What is running | <components and where> |
| Who relies on it | <users and their critical hours> |
| Acceptable downtime | <from infrastructure.md> |
| Maintainer | <role> |
| Escalation contact | <role and how to reach them; no personal details in a public repository> |

## Monitoring

| Signal | Tool | Where to look | Healthy looks like |
|---|---|---|---|
| Uptime | <service> | <dashboard> | <responds within n seconds> |
| Errors | <service> | <dashboard> | <no new error groups> |
| Performance | <service> | <dashboard> | <thresholds> |
| Usage | <analytics service> | <dashboard> | <expected range> |
| Cost | <billing pages> | <where> | <under the monthly budget> |

## Alerts

| Alert | Condition | Goes to | Channel | First response |
|---|---|---|---|---|
| <site down> | <n failed checks> | <role> | <channel> | <section of this runbook> |

Alert test: <date the alert was last tested and what was received>.

## Routine tasks

| Task | Frequency | Steps | Owner |
|---|---|---|---|
| Review errors | <weekly> | <steps> | <role> |
| Update dependencies | <monthly> | <steps> | <role> |
| Test a backup restore | <quarterly> | <steps> | <role> |
| Review costs | <monthly> | <steps> | <role> |
| Renew domain and certificates | <as due> | <steps> | <role> |

## Backups and restore

<!-- Delete if the system stores no data. -->

| Data | Method | Frequency | Retention | Last tested restore |
|---|---|---|---|---|
| <data> | <method> | <frequency> | <duration> | <YYYY-MM-DD, result> |

Restore steps:

1. <step>

## Incident response

### Severity

| Level | Definition | Response time | Example |
|---|---|---|---|
| 1 | <the product is unusable or data is at risk> | <time> | <example> |
| 2 | <a main feature is broken> | <time> | <example> |
| 3 | <minor defect with a workaround> | <time> | <example> |

### Steps

1. Confirm the problem and its scope.
2. Decide: roll back (see `rollback.md`) or fix forward. Roll back when in doubt.
3. Tell the people affected: <who is told, and how>.
4. Restore service.
5. Record the incident in the log below within <n> days.

## Common problems

| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| <symptom> | <cause> | <how to confirm> | <steps> |

## Access

<!-- Which accounts exist and which role holds them. Never credentials. -->

| System | Who has access | How access is granted and removed |
|---|---|---|
| <host, DNS, analytics, repository> | <roles> | <process> |

## Incident log

| Date | Severity | What happened | Cause | Fix | Follow-up |
|---|---|---|---|---|---|
| <YYYY-MM-DD> | <level> | <summary> | <cause> | <fix> | <action and owner> |

## Hand-off notes

<!-- What a new maintainer must know that is not written elsewhere. -->
