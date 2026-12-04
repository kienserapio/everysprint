# Stage 3: Architecture and Systems Engineering

Architecture and Systems Engineering decides how the product is built before anything is built. The agent interviews the user about scale, platforms, and constraints, then writes the system design, the data model, the API surface, the stack with one Architecture Decision Record (ADR) per significant choice, the security model, and an infrastructure plan in which each service is added only when its trigger is true.

## Purpose

- Turn the approved requirements into a design that agents can build without guessing.
- Make each significant technical choice once, with its reason and its rejected alternatives on record.
- Keep infrastructure small: add a service when it is needed, not because it is common.

## When to run

Run this stage when:

- Stage 2 has passed its gate.
- An approved change (through `/every:amend`) affects the data model, the API, the stack, or the infrastructure.

Entry conditions:

- `docs/02-requirements/prd.md` is approved.
- Open decisions marked "needed by stage 3" are listed in `docs/DECISIONS.md`.

Lite mode writes less:

- One document, `docs/03-architecture/tdd.md`, with short sections for the data model, the API, and the infrastructure table.
- ADRs only for choices that depart from what the repository already uses or that are costly to reverse.
- `add.md`, `data-model.md`, `api-spec.md`, and `infrastructure.md` are not created as separate files.
- The interview covers the core questions only.

## Inputs

| Input | Where it comes from | Required |
|---|---|---|
| PRD and user stories | `docs/02-requirements/` | Yes |
| Decision log | `docs/DECISIONS.md` | Yes |
| Feasibility findings and constraints | `docs/01-discovery/research-brief.md` | If present |
| Existing code, schema, and configuration | The repository | If present |
| Current official documentation for each candidate technology | The web or a documentation tool | Yes, for every choice |

## Roles

| Role | Kit subagent | Responsibility |
|---|---|---|
| Lead | `architect` | Runs the interview, designs the system, writes the architecture documents |
| Support | `adr-writer` | Writes one ADR per significant choice |
| Support | `researcher` | Checks current documentation, limits, and pricing for candidate technologies |
| Approver | The user | Answers the interview and approves the architecture |

## Recommended skills

Recommended skills (load if installed). The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| `domain-modeling` | [mattpocock/skills](https://github.com/mattpocock/skills) | Help naming entities and their relationships |
| `codebase-design` | [mattpocock/skills](https://github.com/mattpocock/skills) | Vocabulary for module boundaries and interfaces |
| `to-spec` | [mattpocock/skills](https://github.com/mattpocock/skills) | Help turning decisions into a written specification |
| `supabase-postgres-best-practices` | [supabase/agent-skills](https://github.com/supabase/agent-skills) | Postgres schema and query guidance |
| `neon-postgres` | [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) | Guidance for serverless Postgres on that platform |
| `turborepo` | [vercel/turborepo](https://github.com/vercel/turborepo) | Monorepo structure and task configuration |
| `stripe-best-practices` | [stripe/ai](https://github.com/stripe/ai) | Payment integration guidance when money changes hands |

Load a vendor skill only after the matching technology has been chosen through an ADR.

## Procedure

### Step 1: Read first

1. Read `WORKFLOW.md`, this file, the PRD, the user stories, and `docs/DECISIONS.md`.
2. Read the repository: manifest, lockfile, configuration, existing schema or migrations, CI files, and `.env.example`.
3. List what already exists and must be kept. An existing stack is the default; replacing any part of it needs an ADR.
4. List the technical questions the PRD raises: accounts, roles, files, payments, messaging, search, offline use, AI calls.

### Step 2: Interview

1. Use the same protocol as stage 2: live in chat, one decision per question, two to four options with the recommended one first, batches of four at most.
2. Ask only the questions in the Interview section that reading did not answer.
3. Append each answer to `docs/DECISIONS.md` with the date.
4. Close the interview with a summary and a confirmation before writing any document.

### Step 3: System design

Write `docs/03-architecture/add.md` (Architecture Design Document) with these sections:

1. Context and constraints (link the PRD; do not restate it)
2. System diagram (a fenced `mermaid` block or a plain-text diagram)
3. Components and their responsibilities
4. Data flow for the two or three most important user stories
5. Stack, one line of reason per layer, each linking its ADR
6. Security and access model (see step 7)
7. Failure modes: what breaks, what the user sees, how it recovers
8. What changes at ten times the load

Keep the number of components as small as the stories allow. Each component must be justified by a user story or a constraint.

### Step 4: Data model

Write `docs/03-architecture/data-model.md`:

1. List the entities from the user stories. Use the PRD's words for names.
2. For each entity give the fields, types, required or optional, defaults, and constraints.
3. State relationships and cardinality. Include an entity-relationship diagram.
4. State ownership for every entity: which user, role, or tenant can read and write each record.
5. Mark personal and sensitive fields, and state retention and deletion behavior.
6. List indexes with the query each one serves.
7. State the migration approach: migration files checked in, applied in order, never edited after release.

### Step 5: API surface

Write `docs/03-architecture/api-spec.md`:

1. List every operation the interface or an outside client needs, grouped by resource.
2. For each operation give the method and path (or procedure name), who may call it, the input shape, the output shape, and the error cases.
3. State the conventions once: error format, pagination, idempotency for writes that may be retried, versioning.
4. State where input is validated. Every boundary validates: client input, webhooks, third-party responses.
5. Map each operation to the user story it serves. An operation with no story is removed.

### Step 6: Stack selection and ADRs

1. List the layers that need a choice: language, web or mobile framework, data store, data access, auth, state management, forms and validation, testing, package manager, hosting.
2. For each layer, compare at least two candidates against the project's constraints: team familiarity, maintenance after hand-off, cost, lock-in, and fit with what exists.
3. Check current official documentation for each candidate. Do not rely on memory for versions, limits, or prices.
4. Write one ADR per significant choice. A choice is significant when it is costly to reverse, when it departs from what the repository already uses, or when reasonable engineers would disagree.
5. Name ADR files `docs/03-architecture/adr/0001-<decision>.md`, numbered in order, one decision per file.

ADR format:

```markdown
# ADR 0001: <decision in a few words>

- Date: 2026-12-03
- Status: proposed | accepted | superseded by ADR 00NN

## Context
What forces the choice: requirements, constraints, what already exists.

## Decision
What is chosen, in one or two sentences.

## Alternatives rejected
Each alternative and the reason it lost.

## Consequences
What becomes easier, what becomes harder, and what would cause a revisit.
```

An accepted ADR is never rewritten. A change of mind is a new ADR that supersedes the old one.

### Step 7: Security model

Write the security and access section of `add.md`. Cover each point or state that it does not apply:

1. Authentication: how users prove identity; session lifetime; account recovery.
2. Authorization: roles, what each may do, and where the rule is enforced. Enforce on the server or in the database, never in the interface alone.
3. Tenant isolation, when more than one organization shares the system.
4. Input validation and output encoding at every boundary.
5. Secrets: which exist, where they live, who can read them. Never in the repository or in chat.
6. Sensitive data: what is stored, what is encrypted, what is logged, what is never logged.
7. Abuse: rate limits on public, auth, and costly endpoints.
8. Dependencies: how updates and known vulnerabilities are handled.
9. Top threats: the three to five most likely attacks on this product and the control for each.

### Step 8: Technical design

Write `docs/03-architecture/tdd.md` (Technical Design Document):

1. Repository structure
2. Modules and their interfaces
3. Data access patterns
4. State management
5. Error handling
6. Testing approach (unit, integration, end-to-end; what each covers)
7. Conventions: naming, commits, branches
8. Build, run, test, and lint commands

### Step 9: Infrastructure plan

Write `docs/03-architecture/infrastructure.md`. Copy the table below, fill the "This project" column, and delete rows that do not apply.

The rule: a layer is added when its trigger is true. Error tracking and product analytics are the exceptions; they are on from day one, because a problem that was never recorded cannot be diagnosed later. Vendor names are examples only; each real choice goes through an ADR.

| Layer | Add when | Examples | This project |
|---|---|---|---|
| Hosting | Always. Choose a long-running host when a process outlives a request or a fixed cost is required | For example a managed web platform, a container host, or a virtual server | |
| Database | Any data must persist | For example managed Postgres | |
| Environments | Always: local, staging, production, with separate databases | | |
| Auth | There are accounts | For example a managed auth service or an auth library | |
| Authorization | More than one role or tenant | For example row-level security or a policy layer | |
| File storage | Users upload files | For example S3-compatible object storage | |
| Cache | The same expensive read repeats, or a measured page is slow | For example the host's cache or a key-value store | |
| Rate limiting | Any public form, auth endpoint, or AI endpoint exists | For example a key-value store with a counter | |
| Queues and background jobs | Email batches, webhooks, retries, or work longer than a request | For example a job service or a database-backed queue | |
| Scheduled jobs | Work recurs on a clock | For example host cron or a CI schedule | |
| Realtime | Live updates are part of the product | For example websockets or a managed realtime service | |
| Search | Search is a core feature and database text search is not enough | Start with database full-text search | |
| Email | The product sends mail | For example SMTP or a transactional email service | |
| Payments | Money changes hands | For example a payment processor on web, a store billing service on mobile | |
| Error tracking | Always, from day one | For example a hosted error tracker | |
| Product analytics | Always, from day one | For example a hosted or self-hosted analytics tool | |
| Logs | Always: host logs. A log service when there is more than one service | | |
| Uptime check | Anything is in production | For example an external ping with alerts | |
| CI | Always: typecheck, lint, and tests on every pull request | | |
| Preview deploys | Always on web: one per pull request | | |
| Backups | Anything is in production: daily, with one tested restore | | |
| Secrets | Always: host environment settings; `.env` locally; never in the repository or chat | | |
| Mobile delivery | Any mobile app | For example a build service and store test tracks | |
| AI layer | The product calls a model | See the AI Engineering section below | |

For every row marked "not yet", write the trigger that would add it. That is the plan for growth.

Then fill the scale-and-cost table. Revisit it in stage 8.

| Question | Answer |
|---|---|
| Expected users in month 1 and month 6 | |
| Peak requests per minute | |
| Largest table after one year (rows) | |
| Data that must never be lost | |
| Acceptable downtime | |
| Monthly budget | |
| First thing that breaks under load | |
| What is done about it, and when | |

Any price or limit written here carries a source link and a checked date.

### Step 10: Self-check and gate

1. Trace every "must" user story through the design: screen or client, API operation, data entities. Fix any story that cannot be traced.
2. Check that every stack layer in `add.md` links an ADR or states "unchanged from existing repository".
3. Check that no infrastructure row is on without a true trigger, except error tracking and product analytics.
4. Add `last_synced: <commit>` front matter to each document.
5. Write `docs/03-architecture/README.md` with the index, status, and gate result.
6. Present the system diagram, the stack table, and the infrastructure table to the user and ask for approval. Record it in `docs/DECISIONS.md` and update `.everysprint/state.json`.

## Interview

Questions marked (core) are asked in lite mode too.

1. How many users at launch and after six months? (core)
2. Web, mobile, or both? Is offline use needed? (core)
3. Are there accounts? Roles? More than one organization? (core)
4. What must integrate (payments, email, calendars, existing systems)? (core)
5. What already exists that must be kept (repository, database, hosting)? (core)
6. Where does it deploy, and who pays for it?
7. What happens if it is down for an hour?
8. What must be fast, and how fast?
9. Who maintains it after hand-off, and how technical are they?
10. What is the monthly running budget?
11. Which data must never be lost, and how long is it kept?

## Outputs

| File path in project | Contents |
|---|---|
| `docs/03-architecture/README.md` | Index of files, status, gate result |
| `docs/03-architecture/add.md` | Context, diagram, components, data flow, stack, security model, failure modes |
| `docs/03-architecture/tdd.md` | Repository structure, modules, patterns, conventions, commands |
| `docs/03-architecture/data-model.md` | Entities, fields, relationships, ownership, indexes, migrations |
| `docs/03-architecture/api-spec.md` | Operations, access, shapes, errors, conventions |
| `docs/03-architecture/infrastructure.md` | Trigger table and scale-and-cost table |
| `docs/03-architecture/adr/0001-<decision>.md` | One ADR per significant choice |
| `docs/ai/ai-spec.md` | AI track only: model use, routing, evaluation approach |

Starting points are in [../templates/03-architecture/](../templates/03-architecture/).

## Gate

- [ ] The interview is closed and logged.
- [ ] Every "must" user story traces to API operations and data entities.
- [ ] Every significant choice has an ADR with context, decision, rejected alternatives, and consequences.
- [ ] The security model covers authentication, authorization, validation, secrets, and sensitive data.
- [ ] The infrastructure table is filled; each added layer has a true trigger; error tracking and product analytics are on.
- [ ] The scale-and-cost table is filled, with unknown answers marked as unknown.
- [ ] The user has approved the architecture.

## Design Engineering in this stage

On when the project has an interface. The track adds experience architecture: the screen map, navigation, and main flows, which decide routes and shape the API and data model.

Follow [../tracks/design-engineering/03-experience-architecture.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/03-experience-architecture.md). When choosing a front-end framework or component foundation, read [../tracks/design-engineering/libraries.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/libraries.md) so the stack ADRs do not rule out the interface the project needs.

## AI Engineering in this stage

On when the product calls a model. The track adds the AI specification, written to `docs/ai/ai-spec.md`.

| Decision | Track file |
|---|---|
| Which models, and how requests are routed | [../tracks/ai-engineering/02-models-and-routing.md](../tracks/ai-engineering/02-models-and-routing.md) |
| Whether retrieval is needed, and over which data | [../tracks/ai-engineering/05-retrieval.md](../tracks/ai-engineering/05-retrieval.md) |
| Tools the model may call, and agent boundaries | [../tracks/ai-engineering/06-tools-and-agents.md](../tracks/ai-engineering/06-tools-and-agents.md) |
| Output schemas at the model boundary | [../tracks/ai-engineering/07-structured-outputs.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/07-structured-outputs.md) |
| Safety and abuse controls | [../tracks/ai-engineering/09-guardrails.md](../tracks/ai-engineering/09-guardrails.md) |
| Budgets for cost and latency, and what is traced | [../tracks/ai-engineering/10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md) |

Model choice is a significant choice and gets an ADR. AI endpoints always trigger rate limiting.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Stack chosen by habit | An ADR lists no rejected alternatives | Compare at least two candidates against the constraints |
| Infrastructure added by default | A row is on and its trigger is false | Remove it and record the trigger instead |
| Design from memory | Versions, limits, or prices have no source | Check current official documentation and cite it |
| Stories that cannot be traced | A "must" story has no operation or entity | Add the missing piece, or raise the gap with the user |
| Authorization in the interface only | The spec hides buttons but has no server rule | State the server-side or database rule for each operation |
| Several decisions in one ADR | An ADR title contains "and" | Split into one file per decision |
| Existing stack replaced silently | The design differs from the repository with no ADR | Write the ADR, or keep what exists |
| Product decisions changed here | The design drops or alters a PRD requirement | Stop and run `/every:amend`; the PRD changes only with user approval |

## Hand-off

Stage 4 (Implementation Planning) needs:

- The approved architecture documents and ADRs.
- The data model and API specification, as the source for task acceptance checks.
- The testing approach from `tdd.md`.
- The infrastructure table, so setup tasks appear in the first sprint.

Stage 5 uses the screen map and any front-end ADRs. Continue with [04-implementation-planning.md](https://github.com/kienserapio/everysprint/blob/main/stages/04-implementation-planning.md).
