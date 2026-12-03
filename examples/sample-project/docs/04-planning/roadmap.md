---
title: Roadmap
stage: 4
status: approved
owner: planner
last_synced: 3fa7b15
---

# Roadmap

Purpose: the sprints in order, what the owner can see at the end of each, and how the requirements map onto them.

## Summary

Three sprints, each about a week. The order follows the owner's priority (D-2): hours and address first, then the menu and custom orders, then the work that makes the site findable and ready to launch.

Sprint 1 needs only content the owner already has to hand. Sprint 2 waits on the menu text and photographs. Sprint 3 changes no page content.

## Sprints

| Sprint | Goal | Visible result | Depends on | Plan |
|---|---|---|---|---|
| 01 | Foundation, Home, and Visit | A preview site where a visitor can see today's hours, the week's hours, the address, and tap to call or get directions | Design system approved | [sprint-01.md](sprints/sprint-01.md) |
| 02 | Menu, Our story, and Custom orders | All five pages exist with real content and photographs | Sprint 1; menu, story, and photographs from the owner | [sprint-02.md](sprints/sprint-02.md) |
| 03 | Search, performance, accessibility, launch readiness | The same five pages, findable, fast, accessible, and measured | Sprint 2 | [sprint-03.md](sprints/sprint-03.md) |

## Milestones

| Milestone | Reached when | Target date | Actual |
|---|---|---|---|
| Owner can check hours on a preview address | Sprint 1 verified | 2026-10-16 | 2026-10-16 |
| All content in place for owner review | Sprint 2 verified | 2026-10-23 | 2026-10-22 |
| Ready to launch | Sprint 3 verified | 2026-10-30 | 2026-10-29 |
| Live | Stage 8 gate passed | 2026-11-06 (D-5) | 2026-11-03 |

## Requirement traceability

| Requirement | Story | Sprint | Tasks |
|---|---|---|---|
| FR-1 Today's hours on the home page | US-1 | 01 | S01-T2, S01-T3 |
| FR-2 Week's hours, today marked, closures | US-1 | 01 | S01-T2, S01-T4 |
| FR-3 Address and directions | US-2 | 01 | S01-T2, S01-T4 |
| FR-4 Tap to call from any page | US-2 | 01 | S01-T1, S01-T2 |
| FR-5 Menu as text with prices | US-3 | 02 | S02-T1, S02-T2 |
| FR-6 Dietary labels and allergen notice | US-3 | 02 | S02-T1, S02-T2 |
| FR-7 Seasonal labels | US-3 | 02 | S02-T2 |
| FR-8 How custom orders work | US-4 | 02 | S02-T4 |
| FR-9 Prefilled inquiry email | US-5 | 02 | S02-T4 |
| FR-10 Story and photographs | US-6 | 02 | S02-T3, S02-T5 |
| FR-11 Helpful not-found page | None | 03 | S03-T5 |
| QR-1 Phones first | All | 01 to 03 | Sprint acceptance in every sprint |
| QR-2 WCAG 2.2 AA | All | 01 to 03 | Sprint acceptance in every sprint; S03-T4 |
| QR-3 Fast on a phone | All | 03 | S03-T3 |
| QR-4 Privacy | All | 01, 03 | S01-T1, S03-T6 |
| QR-5 One source for hours and contact | US-1, US-2 | 01 | S01-T2 |
| QR-6 Readable by search engines and assistants | All | 03 | S03-T1, S03-T2 |
| QR-7 Works without scripts | US-1 | 01 | S01-T4 |

## Parallel work

| Can run together | Reason | Must not overlap with |
|---|---|---|
| S01-T3 and S01-T4 | Separate page files | S01-T1 and S01-T2, which both build on |
| S02-T2, S02-T3, S02-T4 | Separate page files | S02-T5, which touches all three |
| S03-T1 and S03-T2 | Layout head and a new component | S03-T3, which measures the result |

Each building agent works on its own branch.

## Risks to the schedule

| Risk | Affects | Mitigation | Outcome |
|---|---|---|---|
| Menu text or photographs arrive late | Sprint 2 | Start with placeholder data of the right shape; photographs are the last task | Menu arrived 2026-10-16, photographs 2026-10-19; no delay |
| A verification failure late in a sprint | Any sprint | One day of slack at the end of each sprint | Used in sprint 1 for blocker B-1 |
| Domain transfer takes longer than expected | Launch | Start the DNS change during sprint 3 | DNS was ready on 2026-10-30 |

## Out of scope for this roadmap

Everything listed under non-goals in the [PRD](../02-requirements/prd.md), and the growth work that starts after launch (see the [growth plan](../09-growth/growth-plan.md)).

## Change history

| Date | Change | Decision |
|---|---|---|
| 2026-10-08 | Roadmap approved with three sprints | None |
| 2026-10-16 | Sprint 1 closed one day into its slack after blocker B-1 | D-17 |
