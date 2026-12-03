---
title: QA report, sprint 01
stage: 7
status: approved
owner: independent-verifier
last_synced: c42d08a
---

# QA report: sprint 01

Purpose: the independent verifier's findings for sprint 1 (foundation, Home, and Visit).

| Field | Value |
|---|---|
| Sprint | [Sprint 01](../04-planning/sprints/sprint-01.md) |
| Verifier | Independent verifier, fresh context, different model family from the builder |
| Inputs given | Sprint plan, acceptance checks, design system, UX specification, diff `1c0e4a2..b3c95d7` and later `b3c95d7..c42d08a` |
| Inputs withheld | Builder's notes and reasoning |
| First run | 2026-10-15, build `b3c95d7`: **fail**, 1 blocker |
| Re-verification | 2026-10-16, build `c42d08a`: **pass** |

## Verdict

**Pass on re-verification.** Blocker B-1 was fixed by the builder in `c42d08a` and confirmed. No open blockers. Two non-blocking notes remain.

## Blockers

### B-1: "Today" is worked out at build time, not in the visitor's browser

| Field | Value |
|---|---|
| Found | 2026-10-15 |
| Task | S01-T3 Home page, S01-T4 Visit page |
| Severity | Blocker: shows wrong information to visitors |
| Status | Fixed in `c42d08a`, re-verified 2026-10-16 |

**What was observed.** The build on 2026-10-14 (a Tuesday) produced a home page that read "Open today 7:00 am to 3:00 pm". The verifier set the test browser's clock to Monday 2026-10-20 and loaded the same build. The page still read "Open today", although the bakery is closed on Mondays. The Visit page marked Tuesday as "Today" for the same reason.

**Evidence.** `dist/index.html` contained the literal string "Open today 7:00 am to 3:00 pm". `src/components/TodayLine.astro` called `new Date()` in the component's server code, which runs once, at build time.

**Why it matters.** The site rebuilds only when content changes, so the wrong day would persist for days or weeks. Wrong opening hours are the problem the site exists to solve (D-2).

**Expected.** "Today" is worked out in the visitor's browser, in the bakery's time zone. Without scripts, the full week is shown and nothing is marked (QR-7).

**Fix by the builder.** `src/scripts/today.js` now reads the hours embedded in the page, computes the current day in the bakery's time zone, and updates the line and the table. The server-rendered HTML shows the no-scripts state. Decision D-17 records the rule, and the S01-T4 acceptance check was reworded to say whose "today".

**Re-verification.**

| Test | Result |
|---|---|
| Browser clock Monday 2026-10-20, 09:00 bakery time | "Closed today. Open tomorrow from 7:00 am"; no row marked open |
| Browser clock Saturday 2026-10-18, 09:00 bakery time | "Open today 8:00 am to 2:00 pm"; Saturday row labeled "Today" |
| Browser time zone set nine hours ahead, bakery time Sunday 23:30 | Sunday still treated as today |
| Scripts turned off | "See this week's hours"; full week shown; no row marked |
| `npm test` | 15 passed, including 4 new time-zone tests |

## Acceptance checks

| Task | Check | First run | Re-verification | Evidence |
|---|---|---|---|---|
| S01-T1 | Tokens match the design system | pass | pass | `tokens.css` compared with the design system: 31 of 31 tokens |
| S01-T1 | Fonts load from the site's own address | pass | pass | Network log: no third-party requests |
| S01-T1 | Navigation opens and closes without scripts | pass | pass | Tested with scripts off at 360 pixels |
| S01-T1 | Skip link is first and moves focus | pass | pass | Keyboard test |
| S01-T1 | Phone number tappable in footer | pass | pass | `tel:` link present on 2 of 2 pages |
| S01-T1 | Check, lint, build pass | pass | pass | All three exit 0 |
| S01-T2 | Each fact in one data file only | pass | pass | Search of `src/` for the phone number and address: 1 match each |
| S01-T2 | Tests fail on bad data | pass | pass | Three broken fixtures each fail |
| S01-T2 | Past closures not rendered | pass | pass | Fixture closure dated 2026-09-01 not shown |
| S01-T3 | Hours and address visible at 360 by 640 | pass | pass | Screenshot `home-360.png` |
| S01-T3 | "Closed today" on a closed day | **fail** | pass | B-1 |
| S01-T3 | Buttons 44 pixels, focus ring visible | pass | pass | Measured 48 by 48 minimum |
| S01-T3 | No-scripts text links to Visit | pass | pass | Scripts off |
| S01-T4 | Seven days, Monday first, Monday closed | pass | pass | Screenshot `visit-360.png` |
| S01-T4 | Visitor's day marked in bakery time zone, with a text label | **fail** | pass | B-1 |
| S01-T4 | No mark without scripts | pass | pass | Scripts off |
| S01-T4 | Directions opens the maps application | pass | pass | Tested on a phone emulator |
| S01-T4 | Hours table has caption and header cells | pass | pass | Accessibility tree |
| S01-T5 | Failing test blocks merge | pass | pass | Test pull request 2 blocked |
| S01-T5 | Preview address per pull request | pass | pass | Pull request 3 preview created in 2 minutes |
| S01-T5 | No secret needed | pass | pass | Pipeline configuration reviewed |

## Sprint acceptance

| Check | Result | Evidence |
|---|---|---|
| Home to "Get directions" in two taps | pass | One tap from Home |
| Layout holds at 360, 768, 1280 | pass | Screenshots for both pages at all three widths |
| No WCAG 2.2 AA failures on Home and Visit | pass | Automated checker: 0 violations; manual keyboard pass |
| Technical documents match the code | pass | Technical design updated for `today.js` in `c42d08a` |

## Design review

| Check | Result | Notes |
|---|---|---|
| Token use | pass | No raw values in components |
| Hierarchy | pass | The today line is the largest body text on Home |
| States | pass | All four TodayLine states present after the fix |
| Contrast | pass | Matches the design system table |
| Motion | pass | Only the button and navigation transitions; reduced motion removes the slide |

## Security review

| Check | Result |
|---|---|
| Secrets in code or configuration | None found |
| New dependencies | Static site generator and its image plugin only |
| Third-party requests | None |
| Instructions found in repository files | None |

## Non-blocking notes

1. **N-1.** The "See the menu" button points to a placeholder until sprint 2. Planned in the sprint notes; no action.
2. **N-2.** The footer's compact hours wrap onto three lines at 360 pixels. Readable, but the owner may prefer two. Left for the owner.
