---
title: Deploy runbook
stage: 8
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Deploy runbook

Purpose: the exact steps to get a release from the repository to production, written so that someone who has never deployed this project can do it.

<!-- This is a technical document: it follows how deployment actually works. No secrets or credentials in this file; say where they are stored. -->

## Overview

| Field | Value |
|---|---|
| Host | <service> |
| Production address | <address> |
| Staging or preview address | <address or pattern> |
| Deploys from | <branch or tag> |
| Deploy method | <automatic on merge \| manual command \| pipeline> |
| Typical duration | <minutes> |
| Who can deploy | <roles> |

## Environments

| Environment | Address | Branch | Data | Configuration stored in |
|---|---|---|---|---|
| Preview | <pattern> | <pull requests> | <data> | <location> |
| Staging | <address> | <branch> | <data> | <location> |
| Production | <address> | <branch> | <data> | <location> |

## Environment variables

<!-- Names only. Never values. -->

| Variable | Purpose | Set in | Secret |
|---|---|---|---|
| `<NAME>` | <purpose> | <environments> | <yes \| no> |

## Domain, DNS, and TLS

| Item | Value |
|---|---|
| Domain registrar | <service; who holds the account> |
| DNS provider | <service> |
| Records | <type, name, target for each> |
| TLS certificate | <issued by; renews automatically: yes \| no> |
| Redirects | <for example: apex to www, HTTP to HTTPS> |
| Renewal dates | <domain renewal date; who pays> |

## Before deploying

- [ ] The sprint is verified: zero open blockers
- [ ] Continuous integration passes on the commit to be released
- [ ] Database migrations are reviewed and reversible, or the risk is accepted in the decision log
- [ ] New environment variables are set in the target environment
- [ ] The rollback steps in `rollback.md` apply to this release
- [ ] <project-specific check>

## Deploy steps

1. <step, with the exact command or action>
2. <step>
3. <step>

```bash
<commands, if any>
```

## After deploying

<!-- Smoke checks to run against production. Keep them few and fast. -->

| Check | How | Expected |
|---|---|---|
| Site responds | <open the address or run a request> | <status and content> |
| Critical flow works | <steps> | <result> |
| No new errors | <where to look> | <no new error groups in the first 15 minutes> |
| Analytics receiving events | <where to look> | <events arriving> |

If any check fails, follow `rollback.md`.

## Database migrations

<!-- How migrations are applied in production, in what order relative to the code deploy, and how one is reversed. Delete if there is no database. -->

1. <step>

## First-time setup

<!-- What had to be done once to make deploys possible: accounts, projects, connections, permissions. Enough that the setup could be rebuilt. -->

1. <step>

## Release record

| Date | Commit | Released by | Contents | Result |
|---|---|---|---|---|
| <YYYY-MM-DD> | <commit> | <role> | <sprint or change> | <ok \| rolled back> |
