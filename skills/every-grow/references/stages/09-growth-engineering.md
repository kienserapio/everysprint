# Stage 9: Growth Engineering

Growth Engineering helps the shipped product get found, measured, and improved. The agent records baseline metrics first, then works through search (SEO), AI answers (AEO), app stores (ASO), conversion, launch, content, and retention in a fixed order, changing one thing at a time and recording the result.

## Purpose

- Know where the product stands before changing anything, so every change can be judged.
- Make the product findable where its users already look: search engines, AI assistants, app stores.
- Improve the steps that lead to the success measures in the PRD, by experiment and not by opinion.

The foundations (metadata, structured data, sitemap, analytics events) were built in stage 6. This stage audits and grows them; it does not bolt them on.

## When to run

Run this stage when:

- Stage 8 has passed its gate and the product is in production.
- A growth cycle repeats: the stage is a loop, run again after each measured period.

Entry conditions:

- Product analytics is receiving production events.
- The user can grant access to search consoles, store consoles, and the analytics tool, or can export data from them.

Skip the stage for an internal system or a system built for one organization, unless adoption metrics are wanted. Record the skip in `docs/DECISIONS.md`.

Lite mode writes less:

- Two files: `docs/09-growth/baseline-metrics.md` and `docs/09-growth/growth-plan.md`.
- Audit findings go into the growth plan; `seo-audit.md` and `aeo-audit.md` are not created.
- The gate is unchanged: the baseline is recorded before any change.

## Inputs

| Input | Where it comes from | Required |
|---|---|---|
| Success measures | `docs/02-requirements/prd.md` | Yes |
| Users, competitors, distribution signals | `docs/01-discovery/` | If present |
| Analytics event list | `docs/06-development/sprint-logs/` | Yes |
| Production URL or store listing | `docs/08-operations/deploy.md` | Yes |
| Release and rollback steps | `docs/08-operations/` | Yes |
| Analytics, search console, and store console data | The user grants access or exports | Yes, for the baseline |

## Roles

| Role | Kit subagent | Responsibility |
|---|---|---|
| Lead | `growth-engineer` | Records the baseline, runs the audits, writes the plan, runs experiments |
| Support | `researcher` | Search term, competitor, and source research |
| Build | `sprint-executor` | Implements approved changes through stages 4, 6, and 7 |
| Approver | The user | Approves the plan, public content, and anything published in their name |

Changes to the product go through the normal path: planned as tasks, built in stage 6, verified in stage 7. Growth work does not bypass verification.

## Recommended skills

Recommended skills (load if installed). The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| `seo-audit` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | A search audit routine |
| `ai-seo` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Being cited in AI-generated answers (AEO) |
| `aso` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | App store listing optimization |
| `schema` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Structured data guidance |
| `site-architecture` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Page hierarchy and internal linking |
| `programmatic-seo` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Building many pages from data for real search terms |
| `analytics` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Event plans and conversion tracking |
| `ab-testing` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Experiment design |
| `cro` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Page conversion review |
| `signup` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Sign-up flow review |
| `onboarding` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Onboarding and activation review |
| `launch` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Launch planning |
| `content-strategy` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Topic and content planning |
| `copywriting` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Page copy |
| `audit-website` | [squirrelscan/skills](https://github.com/squirrelscan/skills) | A technical site audit |

## Procedure

Work in this order. Each step depends on the one before it.

| Order | Step | Why it comes here |
|---|---|---|
| 1 | Measure | Nothing can be judged without a baseline |
| 2 | Fix the technical base | Content cannot rank or be cited if pages cannot be crawled or load slowly |
| 3 | Make it findable | Search pages, AI-answer content, store listing |
| 4 | Make it convert | Traffic is wasted on a step that loses people |
| 5 | Launch and share | Send attention to a product that is findable and converts |
| 6 | Keep them | Retention decides whether the growth lasts |

### Step 1: Read first and pick the focus

1. Read `WORKFLOW.md`, this file, the PRD's success measures, the research brief, and the analytics event list.
2. Pick the focus by project type:

   | Project type | Focus | Usually skipped |
   |---|---|---|
   | Website | Search, AI answers, structured data, page conversion | App stores |
   | Mobile app | App stores, onboarding, paywall, store reviews | Site search work, unless there is a marketing site |
   | Web application or AI product | AI answers, launch, onboarding, pricing, search for the marketing pages | App stores, unless there is an app |
   | System for one organization | Adoption metrics only, or nothing | Search, AI answers, stores, launch |

3. State the focus and the reason in one line and confirm it with the user.

### Step 2: Measure and record the baseline

Do this before any change.

1. Check that each success measure in the PRD has an event or a data source. Trigger each event in production and see it arrive.
2. Fix missing or broken events first. This is the one kind of change allowed before the baseline.
3. Collect at least one full week of data, so weekday and weekend patterns are both included. With low traffic, collect longer and say so.
4. Write `docs/09-growth/baseline-metrics.md` with the period, the data sources, and the metrics below. A metric with no data is recorded as `not available`, with the reason. Never estimate one.

   | Group | Metrics to record |
   |---|---|
   | Traffic | Visitors, and their sources |
   | Search | Impressions, clicks, average position, top queries and pages |
   | AI answers | Which test questions produce a mention or citation, in which assistants, pointing to which pages |
   | App stores | Listing impressions, page views, installs, rating, review count |
   | Conversion | Sign-up rate, activation rate, paid conversion |
   | Retention | Day 1, day 7, and day 30 retention |
   | Technical | Page load measurements for key pages, crawl errors, indexed page count |

5. Define each metric: the exact event or report, the formula, and the filter. A number without a definition cannot be compared later.
6. Record the date. The baseline is not edited afterward; later measurements are added as new dated rows.

### Step 3: Fix the technical base (search)

Write `docs/09-growth/seo-audit.md`. Audit the production site, not the local build.

1. Crawlability: the robots file allows public pages; the sitemap lists them and nothing else; no public page is blocked or orphaned.
2. Indexability: canonical URLs are correct; no duplicate pages compete; staging and previews are not indexed.
3. Status: no broken internal links, no redirect chains, correct status codes for missing pages.
4. Metadata: every page has a unique title and description that match its content.
5. Structure: one `h1`, ordered headings, descriptive link text, text alternatives for images.
6. Structured data: JSON-LD is valid, uses fitting [schema.org](https://schema.org/) types, and describes only what is visible on the page.
7. Performance: measure the key pages on a mobile profile; list the largest causes of slow loading.
8. Mobile: pages work at 360 px wide.
9. Internal links: important pages are reachable within a few clicks and are linked from related pages.

For each finding record the page, the problem, the evidence, the severity, and the fix. Order the fixes by expected effect and effort.

### Step 4: Make it findable

Search (SEO):

1. Find the terms real users search for. Use the search console's query data and the distribution signals from discovery. Do not invent search volumes; cite the source of any number.
2. Map each term to one page. Where no page fits, plan one that answers the query fully.
3. Create pages at scale from data only when each page has distinct, useful content. Thin near-duplicates harm the whole site.
4. Write for the reader first. A page that answers the question well is the search strategy.

AI answers (AEO):

1. Write 10 to 20 questions a target user would ask an AI assistant where this product should come up.
2. Ask each question in the assistants the users are likely to use. Record the date, the assistant, whether the product was mentioned, and which sources were cited. Results vary between runs; record what was seen and do not generalize from one run.
3. Write `docs/09-growth/aeo-audit.md` with those results and the gaps.
4. Improve the content so it can be quoted accurately:
   - State what the product is in one plain sentence near the top of the main pages.
   - Answer specific questions directly, under headings phrased as the question.
   - Give facts, figures, and comparisons with dates and sources.
   - Show who wrote the content and when it was updated.
   - Keep names, descriptions, and facts consistent across the site and public profiles.
5. Check that the robots file does not block crawlers the user wants to allow. This is the user's decision; record it in `docs/DECISIONS.md`.

App stores (ASO), for mobile apps:

1. Read each store's current listing guidelines and field limits before writing. Limits change; cite the page and the date checked.
2. Research the terms users search for in the stores, and how competing apps describe themselves.
3. Write the title, the subtitle or short description, the keywords where the store has such a field, and the long description.
4. Plan screenshots that show the main benefit in the first two frames, with a short caption on each.
5. Plan how and when the app asks for a rating: after a successful moment, never during a task.
6. Use the stores' own listing experiments where available, one change at a time.
7. Record the listing text, the reasons, and the results in the growth plan.

### Step 5: Make it convert

1. Draw the funnel from first visit to the success measure, with the baseline rate at each step.
2. Pick the step with the most traffic and the largest loss. Work on that step only.
3. Write one hypothesis: "Changing `<one thing>` for `<which users>` will raise `<which metric>` from `<baseline>` to `<target>`, because `<reason>`."
4. Before starting, fix the primary metric, the minimum sample size, and a stop date. Do not stop early because the numbers look good.
5. Where traffic is too low for a controlled test, say so. Make the change, compare equal periods before and after, and label the result as weaker evidence.
6. Run one test at a time on a given step.
7. Record every experiment in the growth plan, including the ones that failed:

   ```markdown
   ### EXP-03: Shorter sign-up form
   - Hypothesis: Removing the company field will raise sign-up completion from 41% to 48%.
   - Primary metric: sign-up completion rate
   - Sample: 1,200 visitors per variant; stop date 2027-01-15
   - Result: 44% vs 41%; below target; kept
   - Decision and next step: keep; test the password rules next
   ```

8. Interface changes follow the design system and pass stage 7 before release.

### Step 6: Launch and share

1. Choose the channels from where the users already are, using the distribution signals in the research brief. Two or three channels done well beat ten done thinly.
2. Write the launch plan: audience, message, channels, assets, dates, and the metric each channel is judged by.
3. Tag links so sources can be told apart in analytics.
4. Prepare the product for attention first: monitoring alerts on, rate limits checked, the sign-up path tested.
5. Show the process where it suits the user: the first idea, the rough version, the fix. Publish nothing in the user's name without their approval.
6. Record traffic, sign-ups, and activation by channel afterward.

### Step 7: Content

1. Plan topics from the term map and the AI-answer questions: what the page answers, for whom, and which page it supports.
2. Draft, then edit for accuracy and plain language. Every factual claim has a source.
3. Do not publish generated text unreviewed. The user or a named reviewer approves each piece.
4. Keep a content list in the growth plan: title, target question, status, publish date, result.

### Step 8: Retention

1. Read the retention curve: where do users stop coming back?
2. Check onboarding first. Find the action that retained users take early, and help new users reach it sooner.
3. Plan lifecycle messages (welcome, first success, return reminders) only with user consent and an easy way to stop them.
4. For paid products, review the cancel flow, the pricing page, and reasons for leaving. Change one thing at a time, with a hypothesis.
5. Add referral or review prompts only after retention is healthy.

### Step 9: Write the growth plan and gate

1. Write `docs/09-growth/growth-plan.md`:
   1. Focus and reason (from step 1)
   2. Baseline summary (link `baseline-metrics.md`)
   3. Targets: each with a number, a date, and the metric definition
   4. Prioritized work list, in the order of work
   5. Experiment log
   6. Store listing notes (mobile)
   7. Launch plan and content list
   8. Results by period, each with its date
2. Add `last_synced: <commit>` front matter to each document.
3. Write `docs/09-growth/README.md` with the index, status, and gate result. Update `.everysprint/state.json`.
4. Present the baseline and the first three planned changes to the user for approval.
5. After each measured period, add the results and choose the next change. The stage repeats.

## Interview

No interview. The user confirms the focus, grants data access, approves the plan, and approves anything published. Product changes that alter scope go through `/every:amend`.

## Outputs

| File path in project | Contents |
|---|---|
| `docs/09-growth/README.md` | Index of files, status, gate result |
| `docs/09-growth/baseline-metrics.md` | Period, sources, metric definitions, baseline values, later dated measurements |
| `docs/09-growth/seo-audit.md` | Technical and content findings with severity and fixes |
| `docs/09-growth/aeo-audit.md` | Test questions, observed mentions and citations, gaps, content fixes |
| `docs/09-growth/growth-plan.md` | Focus, targets, work list, experiments, store listing, launch, content, results |

Starting points are in [../templates/09-growth/](../templates/09-growth/).

## Gate

- [ ] Baseline metrics were recorded, with dates and definitions, before any growth change was made.
- [ ] Every success measure in the PRD has a working data source, or is marked `not available` with a reason.
- [ ] The focus matches the project type and is confirmed by the user.
- [ ] Every planned change names the metric it is expected to move.
- [ ] Every experiment has one hypothesis, a sample size or comparison period, and a stop date.
- [ ] Factual claims in audits and content carry sources.
- [ ] The user approved the growth plan.

## Design Engineering in this stage

The track adds no new documents here. Growth changes to the interface must still follow it:

- New pages and test variants use the tokens and components in the design system: [../tracks/design-engineering/05-design-system.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/05-design-system.md).
- Every variant passes design verification before release: [../tracks/design-engineering/09-design-verification.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/09-design-verification.md).

Conversion pressure is not a reason to break accessibility or to mislead users. Patterns that trick users are out of bounds; see [../tracks/design-engineering/principles.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/principles.md).

## AI Engineering in this stage

On when the product calls a model. The track adds two things:

- Quality and cost as growth metrics: track evaluation scores, cost per active user, and latency alongside conversion, using [../tracks/ai-engineering/10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md).
- Prompt or model changes made to improve a growth metric are rerun through the evaluation set first: [../tracks/ai-engineering/08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md).

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Changes made before the baseline | The baseline date is later than the first growth commit | Record that the baseline is contaminated; measure a clean period before judging |
| Metrics without definitions | Two reports of the "same" number disagree | Write the event, formula, and filter for each metric |
| Estimated or invented numbers | A search volume or rate has no source | Replace with sourced data or `not available` |
| Several changes at once | A result cannot be attributed to one change | One change per step at a time |
| Tests stopped early | An experiment ended before its stop date or sample size | Rerun to the planned end |
| Audit run on a local build | Findings do not reproduce in production | Audit the production URL |
| Thin pages at scale | Many pages differ only by a swapped word | Merge or remove; publish only pages with distinct content |
| Structured data that misdescribes the page | Markup lists content not visible on the page | Match the markup to the visible content |
| Growth changes that skip verification | A variant shipped with no QA report | Route through stages 6 and 7 |
| Work outside the project type | Store work for a product with no app; search work for an internal tool | Return to the focus table in step 1 |

## Hand-off

Stage 9 is the last stage, and it loops. After each measured period:

- Product changes found here return to stage 4 as planned tasks, then stages 6 and 7.
- Scope changes go to the user through `/every:amend`.
- New evidence about users and competitors is added to `docs/01-discovery/` for the next cycle.

See the full stage list in [README.md](https://github.com/kienserapio/everysprint/blob/main/stages/README.md).
