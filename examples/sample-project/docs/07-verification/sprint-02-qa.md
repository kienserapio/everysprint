---
title: QA report, sprint 02
stage: 7
status: approved
owner: independent-verifier
last_synced: e91a6d3
---

# QA report: sprint 02

Purpose: the independent verifier's findings for sprint 2 (Menu, Our story, and Custom orders).

| Field | Value |
|---|---|
| Sprint | [Sprint 02](../04-planning/sprints/sprint-02.md) |
| Verifier | Independent verifier, fresh context, different model family from the builder |
| Inputs given | Sprint plan, acceptance checks, design system, UX specification, diff `c42d08a..e91a6d3` |
| Inputs withheld | Builder's notes and reasoning |
| Run | 2026-10-22, build `e91a6d3` |

## Verdict

**Pass.** No blockers. One non-blocking note.

## Acceptance checks

| Task | Check | Result | Evidence |
|---|---|---|---|
| S02-T1 | Menu items come from `menu.json` only | pass | No prices found in page files |
| S02-T1 | Tests reject a missing price or an unknown tag | pass | Two broken fixtures each fail; `npm test` 24 passed |
| S02-T2 | Categories in the owner's order with headings | pass | Screenshot `menu-360.png` |
| S02-T2 | Each tag shown as text, not color alone | pass | "Vegan" and "Contains nuts" labels present |
| S02-T2 | Menu readable with scripts off | pass | Scripts off |
| S02-T3 | Story text matches the owner's supplied text | pass | Compared word for word |
| S02-T3 | Two photographs with captions | pass | Screenshot `story-1280.png` |
| S02-T4 | Notice period stated in the first screen | pass | "We need five days' notice" visible at 360 by 640 |
| S02-T4 | "Email your request" opens a pre-filled email | pass | Five headings present in the message body |
| S02-T4 | Email address and phone printed below the button | pass | Visible as text |
| S02-T5 | 12 of 12 photographs have alternative text | pass | Accessibility tree |
| S02-T5 | Three widths served; width and height set | pass | Layout shift 0.00 on the story page |

## Sprint acceptance

| Check | Result | Evidence |
|---|---|---|
| Layout holds at 360, 768, 1280 on the three new pages | pass | Nine screenshots |
| No WCAG 2.2 AA failures on the three new pages | pass | Automated checker: 0 violations; keyboard pass |
| Technical documents match the code | pass | Technical design lists `menu.json`, `MenuSection`, `MenuItem`, `PhotoFigure` |

## Design review

| Check | Result | Notes |
|---|---|---|
| Token use | pass | No raw values |
| Hierarchy | pass | One primary action per page, as in the UX specification |
| States | pass | Menu item with and without tags; photograph loading with reserved space |
| Contrast | pass | Sage tag text 5.85:1 on cream |

## Security review

| Check | Result |
|---|---|
| Secrets | None |
| New dependencies | None |
| Email link | Uses `mailto:` only; no data leaves the site |

## Non-blocking notes

1. **N-3.** The menu page is long on phones (eight categories). A jump list of categories at the top would help. Recorded for the owner; not in the PRD.
