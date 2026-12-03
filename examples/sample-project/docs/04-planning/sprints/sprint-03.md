---
title: Sprint 03: search, performance, accessibility, launch readiness
stage: 4
status: approved
owner: planner
last_synced: 3fa7b15
---

# Sprint 03: search, performance, accessibility, launch readiness

Purpose: the plan for sprint 3, written so that each task can be handed to one agent with no other context.

## Goal

Make the five pages findable, fast, accessible, and measured, without changing their content.

## Visible result

The site looks the same as at the end of sprint 2. Search engines and assistants can read the bakery's details, every page meets its speed budget, and visits and three key taps are counted.

## Inputs

| Document | Why it is needed |
|---|---|
| [PRD](../../02-requirements/prd.md) | FR-11; QR-2, QR-3, QR-4, QR-6 |
| [Technical design](../../03-architecture/tdd.md) | Layout head, data files, testing approach |
| [Infrastructure plan](../../03-architecture/infrastructure.md) | Analytics row |
| [Design system](../../05-design/design-system.md) | Accessibility rules |

## Tasks

| ID | Task | Requirement | Depends on | Parallel with | Size |
|---|---|---|---|---|---|
| S03-T1 | Page titles, descriptions, canonical addresses, sharing tags | QR-6 | Sprint 2 | S03-T2 | Small |
| S03-T2 | Structured data, sitemap, robots file | QR-6 | Sprint 2 | S03-T1 | Medium |
| S03-T3 | Performance pass | QR-3 | S03-T1, S03-T2 | S03-T4 | Medium |
| S03-T4 | Accessibility pass | QR-2 | Sprint 2 | S03-T3 | Medium |
| S03-T5 | Not-found page | FR-11 | Sprint 2 | Any | Small |
| S03-T6 | Analytics and three click events | QR-4 | S03-T3 | None | Small |

### S03-T1: Page titles, descriptions, canonical addresses, sharing tags

**What to build:** A unique title and description for each page, a canonical address, and the tags that control how a shared link looks.

**Files expected to change:** `src/layouts/Base.astro`, the five page files, `tests/`.

**Acceptance checks**

- [x] Each of the five pages has a unique title under 60 characters that includes "Larkspur Bakery"
- [x] Each page has a unique description between 110 and 160 characters, written in plain language
- [x] Each page has a canonical address built from `site.json`
- [x] A test fails if any page lacks a title, a description, a canonical address, or exactly one `h1`

### S03-T2: Structured data, sitemap, robots file

**What to build:** Structured data describing the bakery, generated from the same data files as the visible pages; a sitemap; a robots file that allows all crawlers and points to the sitemap.

**Files expected to change:** `src/components/StructuredData.astro`, project configuration, `public/robots.txt`, `tests/`.

**Acceptance checks**

- [x] The home page contains structured data of type `Bakery` with name, address, telephone, address of the site, and opening hours
- [x] A test compares the structured data with `hours.json` and `contact.json` and fails on any difference
- [x] The sitemap lists exactly the five pages
- [x] The robots file allows all crawlers and names the sitemap
- [x] The structured data passes a public validator with no errors

**Notes:** QR-5: the structured data must not be typed by hand.

### S03-T3: Performance pass

**What to build:** Whatever is needed to meet the budget below on every page. Likely work: preload the two fonts used in the first screen, set fallback font metrics, check image sizes, remove unused CSS.

**Files expected to change:** `src/layouts/Base.astro`, `src/styles/`, `src/components/PhotoFigure.astro`.

**Acceptance checks**

Measured in a lab test on the preview address, emulating a mid-range phone on a slow mobile connection, median of three runs.

- [x] Main content appears within 2.0 seconds on every page
- [x] Layout shift score is 0.05 or lower on every page
- [x] Total transfer for the home page is under 300 kilobytes
- [x] Script transfer is under 5 kilobytes on every page
- [x] No request goes to a third-party domain before the analytics task is added

**Notes:** The 2.0-second figure is this project's own budget (QR-3), not an external standard.

### S03-T4: Accessibility pass

**What to build:** Fixes for anything an automated checker and a manual keyboard and screen reader pass turn up on the five pages.

**Files expected to change:** components and pages as needed.

**Acceptance checks**

- [x] An automated accessibility checker reports no violations on any of the five pages
- [x] Every interactive element is reachable by keyboard in a logical order and shows the focus ring
- [x] Headings on every page start at `h1` and do not skip a level
- [x] At 200 percent zoom and 1280 pixels wide, no content is cut off or overlaps
- [x] With reduced motion set, no transition runs longer than an instant
- [x] A screen reader announces the menu page's categories, items, prices, and tags in order

**Recommended skills (load if installed):** web-design-guidelines.

### S03-T5: Not-found page

**What to build:** A not-found page with a short message, the five page links, and the phone number.

**Files expected to change:** `src/pages/404.astro`.

**Acceptance checks**

- [x] An unknown address on the preview returns the not-found page with the correct status
- [x] The page links to all five pages
- [x] The page is not listed in the sitemap

### S03-T6: Analytics and three click events

**What to build:** The cookieless analytics snippet, output in production builds only, and events for taps on the phone number, the inquiry email link, and the directions link.

**Files expected to change:** `src/components/Analytics.astro`, `src/components/ButtonLink.astro`, `src/components/ContactBlock.astro`.

**Acceptance checks**

- [x] With `PUBLIC_ANALYTICS_SITE` unset, the built pages contain no analytics snippet
- [x] With it set, a page view and each of the three events arrive in the analytics dashboard
- [x] No cookie is set and nothing is written to browser storage
- [x] The performance budget from S03-T3 still holds with the snippet present

**Notes:** D-11. Event names: `phone_click`, `email_click`, `directions_click`.

## Sprint acceptance

- [x] Every task's acceptance checks pass
- [x] The site builds and runs
- [x] Layout still holds at 360, 768, and 1280 pixels wide on all pages
- [x] No visible change to page content since sprint 2, other than the not-found page
- [x] Technical documents match the code

All boxes were checked by the independent verifier on 2026-10-29. See the [QA report](../../07-verification/sprint-03-qa.md).

## Out of scope

- Claiming or editing the business listing: stage 9
- Any new content or page: not planned

## Risks

| Risk | Sign | Response |
|---|---|---|
| The analytics snippet breaks the performance budget | Script transfer over 5 kilobytes | Load it deferred; if still over, raise the budget only with a decision |
| Structured data drifts from the page | Hours differ between the two | The comparison test in S03-T2 |
