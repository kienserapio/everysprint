---
title: Sprint 02: Menu, Our story, and Custom orders
stage: 4
status: approved
owner: planner
last_synced: e91a6d3
---

# Sprint 02: Menu, Our story, and Custom orders

Purpose: the plan for sprint 2, written so that each task can be handed to one agent with no other context.

## Goal

Deliver the three remaining pages with the owner's real content and photographs.

## Visible result

All five pages exist. A visitor can read the menu as text, read the bakery's story, and start a custom-order email that lists what to include.

## Inputs

| Document | Why it is needed |
|---|---|
| [PRD](../../02-requirements/prd.md) | FR-5 to FR-10; US-3 to US-6 |
| [Technical design](../../03-architecture/tdd.md) | `menu.json` and `site.json` shapes; image rules |
| [Design system](../../05-design/design-system.md) | Menu item, tag, photo figure, notice |
| [UX specification](../../05-design/ux-spec.md) | Menu, Our story, and Custom orders screens |

Content received from the owner: menu (2026-10-16), story text and photographs (2026-10-19).

## Tasks

| ID | Task | Requirement | Depends on | Parallel with | Size |
|---|---|---|---|---|---|
| S02-T1 | Menu data and validation tests | FR-5, FR-6 | Sprint 1 | None | Small |
| S02-T2 | Menu page | FR-5, FR-6, FR-7 | S02-T1 | S02-T3, S02-T4 | Medium |
| S02-T3 | Our story page | FR-10 | Sprint 1 | S02-T2, S02-T4 | Small |
| S02-T4 | Custom orders page | FR-8, FR-9 | Sprint 1 | S02-T2, S02-T3 | Medium |
| S02-T5 | Photographs: responsive sizes and alternative text | FR-10, QR-2 | S02-T2, S02-T3, S02-T4 | None | Medium |

### S02-T1: Menu data and validation tests

**What to build:** `menu.json` with the owner's 27 items in five categories, and tests that validate it.

**Files expected to change:** `src/data/menu.json`, `tests/`.

**Acceptance checks**

- [x] Five categories in the owner's order: Bread, Pastries, Cakes and slices, Savory, Drinks
- [x] Tests fail on a missing price, a price of zero or less, an unknown tag, or a description over 90 characters
- [x] The `updated` date is present and valid
- [x] `npm test` passes

**Recommended skills (load if installed):** tdd.

### S02-T2: Menu page

**What to build:** The Menu page: category headings, items with name, description, price, and tags, links that jump to each category, the allergen notice, and the "Menu last updated" date.

**Files expected to change:** `src/pages/menu.astro`, `src/components/MenuSection.astro`, `src/components/MenuItem.astro`, `src/components/Tag.astro`.

**Acceptance checks**

- [x] Every item in `menu.json` appears once, under its category, with its price
- [x] Dietary and seasonal tags are text labels, readable by a screen reader, and do not rely on color alone
- [x] The allergen notice appears before the first category
- [x] Category links move focus to the category heading
- [x] At 360 pixels, an item's name and price stay on one line and the description wraps beneath
- [x] Prices use tabular figures and align on the right

**Recommended skills (load if installed):** emil-design-eng, better-ui.

**Notes:** The home page's "See the menu" button now points to this page; remove the sprint 1 placeholder.

### S02-T3: Our story page

**What to build:** The Our story page: the owner's text, three photographs placed between paragraphs, and a closing link to the Visit page.

**Files expected to change:** `src/pages/story.astro`.

**Acceptance checks**

- [x] The text matches the owner's copy exactly
- [x] Line length stays between 45 and 75 characters at 768 and 1280 pixels
- [x] The page ends with a "Come and visit" button linking to the Visit page

**Notes:** The owner's text does not name any individual, at the owner's request.

### S02-T4: Custom orders page

**What to build:** The Custom orders page: the notice needed, what can be made, starting prices by size, the list of details to include, and the "Email your request" and "Call us" buttons.

**Files expected to change:** `src/pages/custom-orders.astro`, `src/data/site.json`.

**Acceptance checks**

- [x] "Five days' notice" is visible in the first screen at 360 by 640 pixels
- [x] The notice period and starting prices come from `site.json`, not from page text
- [x] "Email your request" opens an email addressed to the bakery with a subject and a body that lists: date needed, number of servings, flavor, message on the cake, allergies
- [x] The email address and phone number are also shown as selectable text
- [x] A line tells visitors with less than five days' notice to call

**Notes:** D-6: no form. The email link is the only inquiry mechanism besides the phone.

### S02-T5: Photographs: responsive sizes and alternative text

**What to build:** The `PhotoFigure` component, the 12 photographs processed into responsive sizes, and their alternative text in `site.json`. Place photographs on Home (1), Menu (4), Our story (3), Visit (2), and Custom orders (2).

**Files expected to change:** `src/components/PhotoFigure.astro`, `src/assets/photos/`, `src/data/site.json`, all five page files.

**Acceptance checks**

- [x] All 12 photographs have alternative text that describes what is shown, written with the owner's notes
- [x] Every image has explicit width and height, so nothing shifts when it loads
- [x] Only the first photograph on each page loads eagerly; the rest load lazily
- [x] No photograph is served wider than twice its displayed width
- [x] A test fails if a photograph has empty alternative text

**Recommended skills (load if installed):** better-ui.

## Sprint acceptance

- [x] Every task's acceptance checks pass
- [x] The site builds and runs
- [x] A visitor can go from the home page to an open, prefilled inquiry email in two taps
- [x] Layout holds at 360, 768, and 1280 pixels wide on all five pages
- [x] No WCAG 2.2 AA failures on the three new pages
- [x] Technical documents match the code

All boxes were checked by the independent verifier on 2026-10-22. See the [QA report](../../07-verification/sprint-02-qa.md).

## Out of scope

- Page descriptions, structured data, sitemap: sprint 3
- Performance tuning beyond the image rules above: sprint 3
- A "goes fast" tag on menu items: open decision O-2

## Risks

| Risk | Sign | Response |
|---|---|---|
| Photographs are very large files | Slow build; heavy pages | Resize at build time; cap the source width |
| Menu prices change before launch | Owner sends an update | One edit to `menu.json`; no page change needed |
