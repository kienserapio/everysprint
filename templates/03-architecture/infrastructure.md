---
title: Infrastructure plan
stage: 3
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Infrastructure plan

Purpose: what runs where, why each piece exists, what it costs, and what must be true before the project goes to production.

<!-- This is a technical document: it follows what is deployed. Fill in the "This project" column, then delete every row whose trigger is false. -->

## Rule

Infrastructure is added when its trigger is true, not by default. Two layers are the exception and are on from the first deploy of any application: error tracking and product analytics.

A static site with no application code may record "not needed" for error tracking, with the reason.

## Layers

The "Starting point" column describes a kind of service, not a vendor. Name the chosen vendor in "This project" and record the reason in an ADR when the choice is significant.

| Layer | Starting point | Add when | This project |
|---|---|---|---|
| Hosting (web) | Managed web host with deploys from the repository | Always. A container or virtual server instead when there are long-running processes or a fixed-cost requirement | <choice or "not needed"> |
| Hosting (background worker) | None | A job must run longer than a request, or on a schedule | <choice> |
| Mobile delivery | Store build pipeline with internal test tracks | Any mobile app | <choice> |
| Database | Managed relational database | The product stores data | <choice> |
| Migrations | Versioned migration files in the repository | There is a database | <choice> |
| Environments | Local, staging, production; separate data in each | Always. A static site may use preview deploys as staging | <choice> |
| Authentication | Managed or library-based authentication | There are accounts | <choice> |
| Authorization | Row-level rules or a policy layer | More than one role or tenant | <choice> |
| File storage | Object storage | Users upload files | <choice> |
| Content delivery and images | The host's default | Heavy media or a global audience | <choice> |
| Cache | None | The same expensive read repeats, or a page is measurably slow | <choice> |
| Rate limiting | Limiter backed by a shared store | Any public form, authentication endpoint, or AI endpoint | <choice> |
| Queue and background jobs | None | Email batches, webhooks, long tasks, or retries | <choice> |
| Scheduled jobs | None | Recurring work | <choice> |
| Realtime | None | Live updates are part of the product | <choice> |
| Search | The database's full-text search | Search is a core feature | <choice> |
| Email | Transactional email service | The application sends mail | <choice> |
| Payments | Payment processor; store billing on mobile | Money changes hands | <choice> |
| Error tracking | Error-tracking service | Always, for anything that runs application code | <choice> |
| Product analytics | Analytics service | Always | <choice> |
| Logs | The host's logs | Always. A log service when there is more than one service | <choice> |
| Uptime check | External check that alerts a person | Anything in production | <choice> |
| Continuous integration | Typecheck, lint, and tests on every pull request | Always | <choice> |
| Preview deploys | One per pull request | Always on web | <choice> |
| Backups | Daily, with one tested restore | Anything in production that stores data | <choice> |
| Secrets | Host environment settings; `.env` locally | Always. Never in chat or in the repository | <choice> |
| AI layer | See `docs/ai/ai-spec.md` | The product calls a model | <choice> |

## Scale and cost

Fill in at stage 3. Revisit at stage 8.

| Question | Answer |
|---|---|
| Expected users in month 1 and month 6 | <numbers> |
| Peak requests per minute | <number and how it was estimated> |
| Largest table in a year (rows) | <number, or "no database"> |
| Data that must never be lost | <data, or "none"> |
| Acceptable downtime | <duration, and what happens to the business during it> |
| Monthly budget | <amount and who pays> |
| First thing that breaks under load | <component or limit> |
| What is done about it, and when | <action and trigger> |

## Cost breakdown

<!-- Prices change. Record the source and the date for each. -->

| Service | Plan | Monthly cost | Limit that triggers an upgrade | Source (date checked) |
|---|---|---|---|---|
| <service> | <plan> | <amount> | <limit> | <link> (<YYYY-MM-DD>) |

## Environments

| Environment | Purpose | Location | Data | Deploys from |
|---|---|---|---|---|
| Local | Development | Developer machine | Seed data | Working tree |
| Staging | Verification before release | <address> | <separate data> | <branch or pull request> |
| Production | Live | <address> | Live data | <branch or tag> |

## Operations checklist

Complete at stage 8. Every box is checked or struck through with a reason.

- [ ] Staging and production are separate, with separate data
- [ ] All secrets are in the host's environment settings, and none are in the repository
- [ ] Continuous integration passes on the main branch
- [ ] Error tracking receives a test error
- [ ] Analytics receives a test event
- [ ] The uptime check alerts a real person
- [ ] A backup has been restored once
- [ ] Rollback steps are written in `docs/08-operations/rollback.md` and have been tried
- [ ] Rate limits are on every public endpoint
- [ ] Domain, DNS, and TLS are documented in `docs/08-operations/deploy.md`
