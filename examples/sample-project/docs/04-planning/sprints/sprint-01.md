---
title: Sprint 01: foundation, Home, and Visit
stage: 4
status: approved
owner: planner
last_synced: c42d08a
---

# Sprint 01: foundation, Home, and Visit

Purpose: the plan for sprint 1, written so that each task can be handed to one agent with no other context.

## Goal

Stand up the site's foundation and deliver the two pages that answer "is it open, and where is it".

## Visible result

On a preview address, a visitor on a phone sees today's hours on the home page, the full week on the Visit page, and can tap to call or get directions.

## Inputs

| Document | Why it is needed |
|---|---|
| [PRD](../../02-requirements/prd.md) | FR-1 to FR-4; QR-1, QR-2, QR-4, QR-5, QR-7 |
| [Technical design](../../03-architecture/tdd.md) | Repository structure, module table, data file shapes |
| [Design system](../../05-design/design-system.md) | All tokens; header, footer, button, hours table |
| [UX specification](../../05-design/ux-spec.md) | Home and Visit screens; navigation |

## Tasks

| ID | Task | Requirement | Depends on | Parallel with | Size |
|---|---|---|---|---|---|
| S01-T1 | Scaffold, tokens, fonts, base layout | FR-4, QR-4 | Nothing | None | Medium |
| S01-T2 | Shared data files and validation tests | FR-1 to FR-4, QR-5 | S01-T1 | S01-T5 | Small |
| S01-T3 | Home page | FR-1 | S01-T2 | S01-T4 | Medium |
| S01-T4 | Visit page | FR-2, FR-3, QR-7 | S01-T2 | S01-T3 | Medium |
| S01-T5 | Continuous integration and preview deploys | None | S01-T1 | S01-T2 | Small |

### S01-T1: Scaffold, tokens, fonts, base layout

**What to build:** The project skeleton, the design tokens as CSS custom properties, the two self-hosted font families, and the base layout with header, navigation, main area, and footer.

**Files expected to change:** project configuration, `src/styles/`, `src/layouts/`, `src/components/Header.astro`, `src/components/Footer.astro`, `public/fonts/`.

**Acceptance checks**

- [x] Every token in the design system exists in `tokens.css` with the same name and value
- [x] Fonts load from the site's own address; the page requests nothing from another domain
- [x] The header shows the five navigation links; on widths under 768 pixels they sit in a menu that opens and closes without scripts
- [x] A "Skip to content" link is the first focusable element and moves focus to the main area
- [x] The footer shows the phone number as a tappable link on every page
- [x] `npm run check`, `npm run lint`, and `npm run build` pass

**Recommended skills (load if installed):** emil-design-eng, better-ui.

### S01-T2: Shared data files and validation tests

**What to build:** `hours.json`, `contact.json`, and `site.json` with the owner's real values, the `HoursTable` and `ContactBlock` components that read them, and tests that validate the files.

**Files expected to change:** `src/data/`, `src/components/HoursTable.astro`, `src/components/ContactBlock.astro`, `tests/`.

**Acceptance checks**

- [x] Hours, address, phone, and email each appear in exactly one data file and nowhere else in `src/`
- [x] Tests fail when a day is missing, a time is malformed, or a closing time is before its opening time
- [x] Planned closures with a past date are not rendered
- [x] `npm test` passes

**Recommended skills (load if installed):** tdd.

### S01-T3: Home page

**What to build:** The home page as described in the UX specification: the bakery's name and one-line description, today's hours, the address, two buttons ("See the menu", "Get directions"), and a short introduction.

**Files expected to change:** `src/pages/index.astro`, `src/components/TodayLine.astro`, `src/components/ButtonLink.astro`.

**Acceptance checks**

- [x] At 360 by 640 pixels, today's hours and the address are visible without scrolling
- [x] On a day the bakery is closed, the line reads "Closed today" and says when it next opens
- [x] The two buttons meet the 44-pixel minimum target size and show a visible focus ring
- [x] With scripts turned off, the line reads "See this week's hours" and links to the Visit page

**Recommended skills (load if installed):** emil-design-eng, better-ui.

**Notes:** D-2. The "See the menu" button links to a page that arrives in sprint 2; until then it points to a placeholder that says the menu is coming.

### S01-T4: Visit page

**What to build:** The Visit page: the week's hours with today marked, planned closures, the address with a directions link, the phone number, and a short "Getting here" section.

**Files expected to change:** `src/pages/visit.astro`, `src/scripts/today.js`.

**Acceptance checks**

- [x] The hours table shows seven days in order, Monday first, with "Closed" for Monday
- [x] The row for the visitor's current day, worked out in the bakery's time zone, is marked with a "Today" text label and `aria-current="date"`, not by color alone
- [x] With scripts turned off, all seven days are shown and no row is marked
- [x] "Get directions" opens the device's maps application with the bakery's address
- [x] The hours table is a real table with a caption and header cells

**Recommended skills (load if installed):** tdd.

**Notes:** The second check was reworded on 2026-10-16 after blocker B-1 (D-17). The original text read "Today's row is marked", which did not say whose "today".

### S01-T5: Continuous integration and preview deploys

**What to build:** A pipeline that runs the four commands on every pull request, and a connection to the static host so that each pull request gets a preview address.

**Files expected to change:** pipeline configuration; host configuration file.

**Acceptance checks**

- [x] A pull request with a failing test cannot be merged
- [x] A pull request receives a preview address within a few minutes of being opened
- [x] No secret is needed by the pipeline

## Sprint acceptance

- [x] Every task's acceptance checks pass
- [x] The site builds and runs
- [x] A visitor can go from the home page to tapping "Get directions" in two taps
- [x] Layout holds at 360, 768, and 1280 pixels wide
- [x] No WCAG 2.2 AA failures on Home and Visit
- [x] Technical documents match the code

All boxes were checked by the independent verifier on 2026-10-16. See the [QA report](../../07-verification/sprint-01-qa.md).

## Out of scope

- The Menu, Our story, and Custom orders pages: sprint 2
- Photographs: sprint 2
- Page descriptions, structured data, analytics: sprint 3

## Risks

| Risk | Sign | Response |
|---|---|---|
| Fonts cause a visible shift when they load | Text jumps on first load | Set fallback font metrics to match; preload the two files used in the first screen |
| The five navigation links do not fit at 360 pixels | Links wrap or overflow | Already planned: a menu below 768 pixels |
