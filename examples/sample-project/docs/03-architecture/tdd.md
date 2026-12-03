---
title: Technical design document
stage: 3
status: approved
owner: architect
last_synced: 9d20c7e
---

# Technical design document

Purpose: how the Larkspur Bakery site is organized and written, in enough detail that any agent can add or change a page without asking where things go.

This document follows the code. It was last confirmed against commit `9d20c7e`. Requirements are in the [PRD](../02-requirements/prd.md); decisions are in the [decision log](../DECISIONS.md).

## Architecture summary

The site is a set of static pages generated at build time (D-8). There is no server code, no database, and no API.

```mermaid
flowchart LR
  data[Data files: hours, contact, menu, site] --> build[Static build]
  pages[Page templates and components] --> build
  photos[Photographs] --> build
  build --> dist[HTML, CSS, images, one script]
  dist --> host[Static host]
  host --> visitor[Visitor's browser]
  visitor -. page views and three click events .-> analytics[Cookieless analytics]
```

| Choice | Reason | Decision |
|---|---|---|
| Static pages built with Astro | Nothing changes per visitor; pages ship as HTML with almost no script, which serves QR-3 and QR-7 | D-8 |
| Content in JSON data files | Hours, contact details, and the menu each have one source, which serves QR-5 and makes updates quick | D-9 |
| Plain CSS with custom properties for tokens | Nine components do not justify a styling library; tokens map one-to-one to the design system | D-8 |
| One small browser script | Only "which day is it for the visitor" cannot be known at build time | D-17 |
| Static host with preview deploys | No monthly cost; every pull request can be reviewed at its own address | D-10 |

**Security and access.** The site is public and read-only. It has no inputs, no accounts, and no secrets. The host serves it over HTTPS. Write access is limited to the repository and the hosting account, both owned by the bakery.

**Failure modes.** If the host is down, the site is unavailable; the uptime check emails the maintainer and the owner (D-11). If the script fails or is blocked, the hours still show in full without the "today" mark. If analytics is blocked, nothing visible changes.

**At ten times the traffic.** Nothing changes. Static files are served from the host's content delivery network. The first limit reached would be the hosting plan's monthly transfer allowance; see [infrastructure.md](infrastructure.md).

## Repository structure

```text
larkspur-bakery/
  src/
    data/           hours.json, contact.json, menu.json, site.json
    layouts/        Base.astro: head, header, main, footer
    components/     shared interface components
    pages/          one file per page; file path is the route
    styles/         tokens.css, base.css
    scripts/        today.js
    assets/photos/  12 source photographs
  public/           fonts, favicon, robots.txt
  tests/            data, time logic, and link tests
  docs/             project documents
  dist/             build output (not committed)
```

## Modules and interfaces

| Module | Location | Public interface | May depend on | Must not depend on |
|---|---|---|---|---|
| Data | `src/data/*.json` | Four JSON files with the shapes below | Nothing | Anything |
| Layout | `src/layouts/Base.astro` | Properties: `title`, `description`, `path` | Components, data, styles | Pages |
| Header | `src/components/Header.astro` | No properties; marks the current page from the route | Data (`site.json`) | Pages |
| Footer | `src/components/Footer.astro` | No properties; shows address, phone, and the week's hours | `ContactBlock`, `HoursTable` | Pages |
| HoursTable | `src/components/HoursTable.astro` | `variant`: `full` or `compact` | Data (`hours.json`) | Other components |
| TodayLine | `src/components/TodayLine.astro` | No properties; renders a fallback line that the script replaces | Data (`hours.json`) | Other components |
| ContactBlock | `src/components/ContactBlock.astro` | `show`: any of `address`, `phone`, `email`, `directions` | Data (`contact.json`) | Other components |
| ButtonLink | `src/components/ButtonLink.astro` | `href`, `variant`: `primary` or `secondary`, `event` (optional analytics name) | Styles | Data |
| MenuSection, MenuItem | `src/components/Menu*.astro` | `category` object; `item` object | Data (`menu.json`), `Tag` | Other components |
| Tag | `src/components/Tag.astro` | `kind`: `vegetarian`, `vegan`, `no-gluten`, `seasonal` | Styles | Data |
| PhotoFigure | `src/components/PhotoFigure.astro` | `photo` (key), `caption` (optional), `priority` (boolean) | Photograph list in `site.json` | Other components |
| StructuredData | `src/components/StructuredData.astro` | No properties; outputs `Bakery` structured data | Data (`hours.json`, `contact.json`, `site.json`) | Other components |
| Analytics | `src/components/Analytics.astro` | No properties; outputs the analytics snippet in production builds only | Environment variable | Data |
| Today script | `src/scripts/today.js` | `todayIndex(date, timeZone)`; `applyToday(root)` | `hours.json` values written into the page as data attributes | Any library |

Rule: components read data files directly. Pages never contain hours, addresses, phone numbers, prices, or email addresses as literal text.

## Data access patterns

There is no data store. Content lives in four JSON files that are imported at build time. Tests validate their shape, so a malformed edit fails continuous integration before it can be published.

### `hours.json`

| Field | Type | Notes |
|---|---|---|
| `week` | Array of 7 objects, Monday first | Each has `day` (name), and either `open` and `close` as `"HH:MM"` in 24-hour time, or `closed: true` |
| `closures` | Array of objects | Each has `date` (`YYYY-MM-DD`) and `reason`; past dates are dropped at build time |
| `note` | String, optional | Shown under the hours table, for example a holiday notice |

### `contact.json`

| Field | Type | Notes |
|---|---|---|
| `name` | String | "Larkspur Bakery" |
| `street`, `locality`, `region`, `postalCode` | Strings | The fictional address used in this example |
| `phoneDisplay`, `phoneHref` | Strings | The readable number and its `tel:` form |
| `email` | String | An address at `example.com` |
| `directionsQuery` | String | The address as a single line, used to build the directions link |

### `menu.json`

| Field | Type | Notes |
|---|---|---|
| `updated` | `YYYY-MM-DD` | Shown on the Menu page as "Menu last updated" |
| `categories` | Array of objects | Each has `id`, `name`, and `items` |
| `categories[].items[]` | Object | `name`, `description` (up to 90 characters), `price` (number), `tags` (array of the four tag kinds), `unit` (optional, for example "each" or "slice") |

### `site.json`

| Field | Type | Notes |
|---|---|---|
| `url` | String | `https://www.example.com` |
| `timeZone` | String | The bakery's IANA time zone name |
| `nav` | Array | Label and path for each of the five pages, in order |
| `photos` | Object keyed by name | Each has `file`, `alt`, `width`, `height` |
| `customOrders` | Object | `noticeDays` (5), `sizes` (array of `servings` and `fromPrice`) |

## State management

| State | Source of truth | Lifetime | Notes |
|---|---|---|---|
| Content | JSON data files | Until the next build | Changing a file and merging it publishes the change |
| Current page | The route | Per page view | The header sets `aria-current="page"` at build time |
| Today's weekday | The visitor's clock, read in the bakery's time zone | Per page view | Computed by `today.js` on load (D-17). Not computed at build time, because the build day is not the visit day |
| Mobile menu open or closed | A native `details` element | Per page view | Works without scripts |

## Error handling

| Error class | Handled where | User sees | Logged |
|---|---|---|---|
| Malformed data file | Tests and build | Nothing; the change cannot be published | Continuous integration output |
| Unknown address | Host serves `404.html` | The not-found page with links to all five pages | Host logs |
| Script fails or is blocked | No handling needed | The full week's hours with no "today" mark; the home page shows "See this week's hours" | No |
| Photograph fails to load | Browser | The alternative text, in a box of the correct size | No |

## Testing approach

| Level | What it covers | Tool | Runs when |
|---|---|---|---|
| Data validation | Shape and values of the four data files: seven days, valid times, close after open, prices above zero, known tags, every photograph has alternative text | Node's built-in test runner | Every pull request |
| Time logic | `todayIndex` across time zones, midnight, and a closed day | Node's built-in test runner | Every pull request |
| Build output | Every internal link in `dist/` resolves; every page has one `h1`, a title, a description, and a canonical address; structured data parses and matches the data files | Node's built-in test runner, after `npm run build` | Every pull request |
| Manual | Layout at three widths, keyboard, screen reader pass, contrast | Independent verifier | Every sprint |

Test count at `9d20c7e`: 31.

Not tested automatically: visual appearance. The independent verifier checks it with screenshots.

## Conventions

| Topic | Rule |
|---|---|
| Naming | Components in `PascalCase.astro`; data, styles, and scripts in lowercase with hyphens; routes are folder names in lowercase with hyphens |
| Formatting and linting | Prettier and ESLint with the project's configuration files; `npm run lint` checks both |
| Styles | Tokens are defined once in `tokens.css`. Component styles are scoped to the component and use tokens only |
| Markup | One `h1` per page; headings do not skip levels; landmarks are `header`, `nav`, `main`, `footer` |
| Images | Always through `PhotoFigure`, which sets width, height, responsive sizes, and lazy loading. Only the first photograph on a page sets `priority` |
| Commits | Short imperative subject; the task ID in the body, for example `S02-T2` |
| Branches | Trunk is `main`. Branches are `sprint-NN/task-id-short-name`. Squash merge after the pipeline passes |
| Dependencies | No new runtime dependency without a decision. Build-time dependencies are reported in the task's progress row |

### Lessons learned

| Rule | Reason | From |
|---|---|---|
| Anything that depends on the current date or time is computed in the browser, never in a template | A page built on Wednesday marked Wednesday as "today" for everyone until the next build | Sprint 1, blocker B-1 |
| Time logic is a pure function with its own tests | It could not be tested while it lived inside a template | Sprint 1, blocker B-1 |

## Build and run commands

```bash
npm install        # install dependencies
npm run dev        # run locally with reload
npm run check      # typecheck templates and scripts
npm run lint       # ESLint and Prettier check
npm test           # data, time logic, and build output tests
npm run build      # production build into dist/
npm run preview    # serve dist/ locally
```

## Environment variables

| Variable | Purpose | Required in | Secret |
|---|---|---|---|
| `PUBLIC_ANALYTICS_SITE` | The site identifier for the analytics snippet. When unset, no snippet is output | Production only | No |

There are no secrets in this project.

## Known deviations

None at `9d20c7e`.
