# Stage 8: Deployment Engineering and Operations

Deployment Engineering and Operations ships the product and keeps it running. The agent sets up separate staging and production environments, CI, monitoring, and backups, proves that a backup can be restored and that a release can be rolled back, and writes the runbooks. The stage ends when monitoring is live and the rollback has been tried once.

## Purpose

- Put verified work in front of users through a repeatable, documented path.
- Make failures visible: errors, downtime, and broken releases are noticed by a person.
- Make recovery routine: restoring data and reverting a release are practiced before they are needed.

## When to run

Run this stage when:

- The sprints planned for a release have closed in stage 7.
- A first staging deploy is wanted early. Setting up environments and CI during sprint 1 is encouraged; the gate applies before the first production release.
- The infrastructure changes: a new service, a new environment, a host migration.

Entry conditions:

- QA reports for the release have passing verdicts.
- `docs/03-architecture/infrastructure.md` is in sync with the code.
- The user can create or grant access to the hosting, database, and monitoring accounts.

Lite mode writes less:

- One file, `docs/08-operations/deploy.md`, containing the deploy steps, a short rollback section, and the operations checklist.
- `operations.md` and `rollback.md` are not created as separate files.
- A single production environment is acceptable only for a project with no user data, and only with the user's recorded agreement.
- The gate is unchanged: monitoring live, rollback tried once.

## Inputs

| Input | Where it comes from | Required |
|---|---|---|
| Infrastructure plan and scale-and-cost table | `docs/03-architecture/infrastructure.md` | Yes |
| Security model | `docs/03-architecture/add.md` | Yes |
| Build, test, and run commands | `docs/03-architecture/tdd.md`, `docs/06-development/conventions.md` | Yes |
| QA reports and waivers | `docs/07-verification/` | Yes |
| Environment variable names | `.env.example` | Yes |
| Account access for hosts and services | The user | Yes |

## Roles

| Role | Kit subagent | Responsibility |
|---|---|---|
| Lead | `release-engineer` | Sets up environments, CI, monitoring, backups; runs the drills; owns the runbooks |
| Check | `independent-verifier` | Confirms the operations checklist with evidence after the first release |
| Approver | The user | Grants access, enters secrets, approves the production release |

Actions that cost money, touch production data, or change DNS are confirmed with the user before they are run.

## Recommended skills

Recommended skills (load if installed). The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| `deploy-to-vercel` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Deployment steps for that hosting platform |
| `expo-dev-client` | [expo/skills](https://github.com/expo/skills) | Development and test builds for apps built with that framework |
| `finishing-a-development-branch` | [obra/superpowers](https://github.com/obra/superpowers) | A routine for closing out and merging a branch |
| `neon-postgres` | [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) | Production database guidance for that platform |
| `supabase-postgres-best-practices` | [supabase/agent-skills](https://github.com/supabase/agent-skills) | Postgres configuration and performance guidance |

Load a vendor skill only when the project uses that vendor. For any host or service, read its current official documentation before running commands; flags and limits change.

## Procedure

### Step 1: Read first

1. Read `WORKFLOW.md`, this file, `infrastructure.md`, the security model, and the QA reports.
2. Read the repository's existing deployment material: CI files, host configuration, container files, scripts.
3. List what is already in place and what the infrastructure plan still requires.
4. Reopen the scale-and-cost table. Update any answer that has changed, and note the change in `docs/DECISIONS.md`.

### Step 2: Separate staging and production

1. Create two deployed environments, staging and production, in addition to local.
2. Give each its own database. Staging never connects to the production database, and production data is never copied to staging without removing personal data.
3. Give each its own secrets, its own third-party keys (test mode on staging where the service offers it), and its own storage.
4. Make the environments differ only by configuration. The same build and the same migration files go to both.
5. Record for each environment: URL, host, database, region, who has access, and how configuration is set.

| | Staging | Production |
|---|---|---|
| Purpose | Final check of a release, drills, demos | Real users |
| Data | Seed or anonymized data | Real data |
| Deploys from | The main branch, automatically | A tagged or approved release |
| Third-party keys | Test mode | Live mode |
| Who can deploy | Agents and maintainers | Approved by the user |

### Step 3: Set up CI and preview deploys

1. On every pull request, CI runs install, typecheck, lint, the tests, and the build. A failure blocks the merge.
2. CI uses a clean environment and a locked dependency install.
3. CI secrets are stored in the CI system's secret settings and are not available to pull requests from untrusted forks.
4. On web, each pull request gets a preview deploy that points at staging or disposable data, never at production data.
5. Merging to main deploys to staging. Production deploys need an explicit approval or a release tag.
6. Record the pipeline in `deploy.md`: triggers, jobs, required checks, and how to rerun.

### Step 4: Manage secrets and configuration

1. Enter secrets in each host's environment settings. The user enters them; they are not pasted into chat.
2. Compare each environment's variables with `.env.example`. Every name is present; no extra unexplained names exist.
3. Record in `operations.md` which secrets exist, where each is set, who can read it, and how to rotate it. Record names only, never values.
4. Rotate any secret that was ever exposed in a commit, a log, or a conversation.

### Step 5: Deploy the first release

1. Deploy to staging. Run the migrations through the documented command.
2. Run a smoke test on staging: the app loads, sign-in works, and the main journey from the latest sprint completes.
3. Set up the production domain, DNS, and TLS. Document the registrar, the records, and who controls them.
4. Deploy to production after the user approves. Run the same smoke test with a test account.
5. Tag the release and add it to `docs/CHANGELOG.md`.
6. Write the exact steps into `deploy.md` as you perform them, so the runbook is a record of what worked.

Migration rules:

- Migrations are forward-only files, applied in order, the same in every environment.
- Take a backup before any migration that drops or rewrites data.
- Prefer changes that keep the previous release working (add first, remove in a later release), so a rollback does not need a schema reversal.

### Step 6: Turn on monitoring

| Monitor | Set up | Prove it works |
|---|---|---|
| Error tracking | Client and server errors reported per environment, with release version; personal data scrubbed | Trigger a test error in production and see it arrive |
| Product analytics | The events built in stage 6, with production and staging separated | Trigger a test event and see it arrive |
| Uptime check | An external check on the main URL and a health endpoint | Point it at a failing URL briefly, or use the service's test alert, and confirm a real person is notified |
| Logs | Host logs retained and searchable; a log service when there is more than one service | Find the smoke test's requests in the logs |
| Alerts | Error spikes and downtime routed to a named person and channel | Confirm receipt of a test alert |

Logs and error reports never contain secrets, passwords, or full personal records. Check a sample.

### Step 7: Set up backups and test a restore

1. Turn on automated database backups, daily at minimum, with the retention the scale-and-cost table calls for.
2. Include uploaded files if the product stores them.
3. Restore one backup into a separate, non-production database.
4. Verify the restore: the schema is complete, row counts for key tables are plausible, and the app can run against it.
5. Record in `operations.md` the date of the drill, how long it took, the exact steps, and who can perform it.

A backup that has never been restored is not counted as a backup.

### Step 8: Write and try the rollback

1. Write `docs/08-operations/rollback.md`:
   - When to roll back, and who decides.
   - How to revert the application to the previous release, as exact steps.
   - What to do about migrations: which are safe to leave, and which need a restore.
   - How to confirm the rollback worked.
   - Who to tell.
2. Try it once. Deploy a harmless change, then roll back by following the document exactly. Staging is acceptable for the drill if it uses the same mechanism as production.
3. Correct the document wherever the steps did not match reality.
4. Record the date and the result of the drill.

### Step 9: Platform variants

Web:

1. Hosting, domain, DNS, and TLS as above; preview deploys per pull request.
2. Confirm caching and compression defaults, and that security headers match the security model.
3. Confirm the sitemap and robots file from stage 6 are served in production, and that staging and previews are not indexable.
4. Rollback is redeploying or promoting the previous release.

Mobile:

1. Builds are produced by a build service or a documented local process, with signing credentials stored in the build system's secret storage.
2. Releases go to an internal test track first, then to a staged rollout where the store offers it.
3. Record version and build number rules, and the store review steps and lead time.
4. A shipped binary cannot be recalled. Rollback means halting the staged rollout, publishing a fixed build, and using server-side switches or over-the-air updates where the platform's rules allow them. Write this into `rollback.md`.
5. Keep the API compatible with at least the previous app version, because users update slowly.
6. Add crash reporting for the native layer, and test it with a test crash in a non-store build.

Projects with both web and mobile do both lists and share the server-side steps.

### Step 10: Write the operations runbook

`docs/08-operations/operations.md` contains:

1. Environments table (from step 2)
2. Services in use, each with its purpose, owner account, and plan
3. Secrets inventory (names only) and the rotation procedure
4. Monitoring: where to look, what each alert means, the first response to each
5. Backups and the restore procedure, with the drill record
6. Routine tasks: dependency updates, certificate and domain renewals, cost review
7. Incident steps: detect, reduce harm (roll back first), investigate, fix, write up
8. Contacts and access: who can deploy, who is alerted
9. The completed operations checklist

### Step 11: Operations checklist and gate

1. Complete each item with evidence (a link, a screenshot path, or command output):

   - [ ] Staging and production are separate, with separate databases.
   - [ ] All secrets are in the hosts' environment settings; none in the repository.
   - [ ] CI passes on the main branch and blocks failing pull requests.
   - [ ] Error tracking received a test error from production.
   - [ ] Analytics received a test event from production.
   - [ ] The uptime check alerted a real person.
   - [ ] A backup was restored once, and the result was verified.
   - [ ] Rollback steps are written and were tried.
   - [ ] Rate limits are active on every public, auth, and AI endpoint.
   - [ ] Domain, DNS, and TLS are documented.

2. Have the `independent-verifier` confirm the evidence with fresh context. It reports; it does not fix.
3. Add `last_synced: <commit>` front matter to each document and update `infrastructure.md` to match what was deployed.
4. Write `docs/08-operations/README.md` with the index, status, and gate result. Update `.everysprint/state.json`.

## Interview

No interview. The user is asked for account access, for secrets to be entered in the hosts, and for approval of the production release and of anything that costs money.

## Outputs

| File path in project | Contents |
|---|---|
| `docs/08-operations/README.md` | Index of files, status, gate result |
| `docs/08-operations/deploy.md` | Environments, pipeline, exact deploy and migration steps, smoke test |
| `docs/08-operations/operations.md` | Services, secrets inventory, monitoring, backups, routine tasks, incidents, checklist |
| `docs/08-operations/rollback.md` | When and how to roll back, migration handling, drill record |
| CI and host configuration | Pipeline and deployment files in the repository |
| `docs/03-architecture/infrastructure.md` (updated) | Synced to what is deployed |

Starting points are in [../templates/08-operations/](../templates/08-operations/).

## Gate

- [ ] Monitoring is live: error tracking, product analytics, and an uptime check each proved with a test signal.
- [ ] The rollback has been tried once, and the document matches what worked.
- [ ] A backup has been restored once and verified.
- [ ] Staging and production are separate, with separate databases and secrets.
- [ ] CI runs on every pull request.
- [ ] The operations checklist is complete, with evidence.
- [ ] The user approved the production release.

## Design Engineering in this stage

The track adds nothing new here. Run one short check after the first production deploy: view the key screens on the production build at 360, 768, and 1280 px, and confirm fonts, images, and themes load as they did in verification. Report differences as findings for stage 7.

## AI Engineering in this stage

On when the product calls a model. The track adds production controls for the AI layer:

- Spending limits, per-user limits, timeouts, and fallbacks are set in production.
- Model calls are traced with cost and latency, without logging sensitive user content.
- Alerts exist for cost spikes and error-rate spikes.
- Model provider keys are separate for staging and production.

Follow [../tracks/ai-engineering/10-cost-latency-observability.md](../tracks/ai-engineering/10-cost-latency-observability.md), and confirm the guardrails in [../tracks/ai-engineering/09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) are active in production.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Staging shares the production database | Both environments have the same connection target | Create a separate database; rotate the credentials |
| Monitoring installed but never tested | No test error, event, or alert on record | Send test signals and record the evidence |
| Alerts go to nobody | The alert destination is an unread channel or a default address | Route to a named person and confirm receipt |
| Backups never restored | No drill record in `operations.md` | Restore into a separate database and verify |
| Rollback written but not tried | No drill date in `rollback.md` | Run the drill; correct the steps |
| Runbook written from memory | The steps fail when followed exactly | Rewrite while performing the steps |
| Secrets pasted into chat or committed | A key appears in a conversation, a commit, or a log | Rotate it; set it in the host; record the name only |
| Destructive migration without a backup | A migration drops or rewrites data with no backup noted | Back up first; split into add-then-remove releases |
| Previews or staging indexed by search engines | Staging URLs appear in search results | Block indexing on non-production environments |
| Mobile rollback assumed to be instant | `rollback.md` says "revert the release" for a store app | Document halting the rollout and shipping a fix |

## Hand-off

Stage 9 (Growth Engineering) needs:

- The production URL or store listing.
- Working product analytics with the events from stage 6.
- Access to search and store consoles, when the user grants it.
- The operations runbook, so growth experiments know how to release and roll back.

Continue with [09-growth-engineering.md](https://github.com/kienserapio/everysprint/blob/main/stages/09-growth-engineering.md).
