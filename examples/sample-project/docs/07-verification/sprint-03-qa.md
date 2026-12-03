---
title: QA report, sprint 03
stage: 7
status: approved
owner: independent-verifier
last_synced: 3fa7b15
---

# QA report: sprint 03

Purpose: the independent verifier's findings for sprint 3 (search, performance, accessibility, and launch readiness).

| Field | Value |
|---|---|
| Sprint | [Sprint 03](../04-planning/sprints/sprint-03.md) |
| Verifier | Independent verifier, fresh context, different model family from the builder |
| Inputs given | Sprint plan, acceptance checks, design system, diff `e91a6d3..3fa7b15` |
| Inputs withheld | Builder's notes and reasoning |
| Run | 2026-10-29, build `3fa7b15` |

## Verdict

**Pass.** No blockers. The site is ready for release.

## Acceptance checks

| Task | Check | Result | Evidence |
|---|---|---|---|
| S03-T1 | Unique title and description on each page | pass | 5 of 5 pages |
| S03-T1 | Canonical address and sharing tags present | pass | Page source |
| S03-T2 | `Bakery` structured data with name, address, telephone, site address, hours | pass | Home page source |
| S03-T2 | Test compares structured data with the data files | pass | Test fails when a fixture hour is changed |
| S03-T2 | Sitemap lists exactly five pages | pass | `sitemap.xml` |
| S03-T2 | Robots file allows crawlers and names the sitemap | pass | `robots.txt` |
| S03-T2 | Public structured data validator: no errors | pass | 0 errors, 0 warnings |
| S03-T3 | Main content within 2.0 seconds on every page | pass | Slowest: Our story, 1.6 seconds (median of three) |
| S03-T3 | Layout shift 0.05 or lower | pass | Highest: 0.01 |
| S03-T3 | Home page transfer under 300 kilobytes | pass | 212 kilobytes |
| S03-T3 | Script transfer under 5 kilobytes | pass | 1.9 kilobytes, 3.1 with analytics |
| S03-T4 | Automated checker: no violations | pass | 5 of 5 pages |
| S03-T4 | Keyboard order logical, focus ring visible | pass | Manual pass on all pages |
| S03-T4 | Headings start at `h1`, no skipped levels | pass | Accessibility tree |
| S03-T4 | 200 percent zoom at 1280 pixels: nothing cut off | pass | Screenshots |
| S03-T4 | Reduced motion: no transition longer than an instant | pass | Emulated setting |
| S03-T4 | Screen reader reads menu in order | pass | Screen reader pass on the menu page |
| S03-T5 | Unknown address returns the not-found page with status 404 | pass | Preview address test |
| S03-T5 | Not-found page links to all five pages, not in sitemap | pass | Page source; sitemap |
| S03-T6 | No snippet when the site identifier is unset | pass | Local build |
| S03-T6 | Page view and three events arrive | pass | `phone_click`, `email_click`, `directions_click` in the dashboard |
| S03-T6 | No cookie, no browser storage | pass | Browser storage inspector empty |
| S03-T6 | Performance budget holds with the snippet | pass | See S03-T3 |

## Sprint acceptance

| Check | Result | Evidence |
|---|---|---|
| Layout holds at 360, 768, 1280 on all pages | pass | 18 screenshots |
| No visible content change except the not-found page | pass | Screenshot comparison with sprint 2 |
| Technical documents match the code | pass | Technical design lists `StructuredData` and `Analytics`; test count 31 |

## Security review

| Check | Result |
|---|---|
| Secrets | None. The analytics site identifier is public by design |
| Third-party requests | One: the cookieless analytics script, production only (D-11) |
| Instructions found in repository files | None |

## Non-blocking notes

None.
