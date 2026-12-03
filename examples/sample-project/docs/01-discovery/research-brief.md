---
title: Research brief
stage: 1
status: approved
owner: researcher
last_synced: 1c0e4a2
---

# Research brief

Purpose: what is known about the problem, the users, and comparable sites before any requirement is written, with a source for every claim.

## Summary

Larkspur Bakery has no website. People find it through a social media profile and a map listing, and both show hours that are out of date.

The owner answers about eleven phone calls a week that ask only when the shop is open or where it is. Custom cake requests arrive by direct message and often lack the details needed to quote.

The most important finding: the information people want is small and stable (hours, address, menu, how to order a cake), and no place the bakery controls currently states it correctly.

## Research questions

| # | Question | Why it matters | Answered |
|---|---|---|---|
| Q1 | What do people try to find out before visiting? | Sets the content and its order | Yes |
| Q2 | Where do they look today, and what goes wrong? | Shows the problem to remove | Yes |
| Q3 | How do custom cake requests arrive, and what is missing from them? | Shapes the Custom orders page | Yes |
| Q4 | What do comparable bakery sites do well and badly? | Avoids repeating known mistakes | Partly |
| Q5 | Are there accessibility or data rules that constrain the build? | Sets quality requirements | Yes |

## Method

Desk research and first-hand records, carried out on 2026-10-05.

- One interview with the owner, 40 minutes, in the shop (I1).
- A two-week tally of phone calls kept by the owner at the counter, 2026-09-21 to 2026-10-04 (R1).
- A review of the last 30 direct messages on the bakery's social profile, read with the owner; no message text was copied (R2).
- A review of the bakery's own map listing and social profile (R3).
- A walk-through of four small-bakery websites on a phone. They are described by pattern, not by name (T1 to T4).

Limits: one location, one season, a small sample. The call tally depends on the owner remembering to mark each call.

## Findings

### Problem

| Finding | Evidence | Source | Confidence |
|---|---|---|---|
| Hours and location questions are the most common phone call | 22 of 41 calls in two weeks, about 11 a week | R1 | Medium |
| The hours shown online are wrong | The map listing shows Monday as open; the shop has been closed on Mondays since June 2026. The social profile lists no hours | R3, I1 | High |
| People arrive to find the shop closed | The owner reports "a few every Monday" from the bakery next door's staff; not counted | I1 | Low |
| The menu is not published anywhere current | The newest menu photograph on the social profile is from March 2026 and shows 6 items no longer sold | R3, I1 | High |

### Users

| Finding | Evidence | Source | Confidence |
|---|---|---|---|
| Most visitors are local and decide on the day | The owner estimates four in five customers live or work within a 15-minute walk | I1 | Low |
| The questions before visiting are few | Calls in the tally asked about: hours (14), location or parking (8), whether an item is in stock (7), custom cakes (9), other (3) | R1 | Medium |
| Stock questions cannot be answered by a static page | Items sell out at different times each day | I1 | High |

### Custom orders

| Finding | Evidence | Source | Confidence |
|---|---|---|---|
| Custom cake requests average three a week | 6 requests in the two-week tally: 9 calls about cakes, of which 4 became requests, plus 2 by direct message | R1, R2 | Medium |
| Requests usually lack key details | Of the last 10 cake requests by message, 7 needed a follow-up to learn the date, the number of servings, or both | R2 | Medium |
| Lead time surprises people | The bakery needs five days' notice; 3 of the last 10 requests asked for a cake within two days | R2, I1 | Medium |

### Comparable sites

Four small-bakery sites were walked through on a phone at 360 pixels wide. Patterns only; the sites are not named.

| Site | What worked | What did not |
|---|---|---|
| T1 | Hours and address in the first screen | Menu was a single photograph of a chalkboard; unreadable when zoomed, invisible to search |
| T2 | Menu as text with prices and dietary notes | Hours appeared only in the footer, in small low-contrast text |
| T3 | Clear custom-order steps with a lead time | A long form with 14 required fields; a full-screen pop-up on arrival |
| T4 | Strong photographs | A large autoplaying video; the page took several seconds to become usable on a phone connection |

What to take from them: put hours and address first, publish the menu as text, state the custom-order lead time before anything else, and keep the pages light.

### Technical and regulatory constraints

| Constraint | Effect on the project | Source |
|---|---|---|
| The owner wants the site usable by everyone, including older regulars | Target WCAG 2.2 level AA | I1, S1 |
| Search engines and assistants read business details from structured data | Publish the bakery's name, address, hours, and phone as structured data using the `Bakery` type | S2 |
| If the site collects nothing, there is nothing to store, secure, or delete | Prefer no forms and no cookies | I1 |

## Opportunities

These are inputs to stage 2, not commitments.

| Opportunity | Based on | Risk if wrong |
|---|---|---|
| A page that states today's hours and the address correctly, fast, on a phone | Problem findings 1 and 2 | Low: the information is needed either way |
| The menu as text, kept current from one file | Problem finding 4; T1 and T2 | Medium: it goes stale if updates are slow |
| A Custom orders page that states lead time and the details to include | Custom-order findings 2 and 3; T3 | Low |
| Hours, address, and phone published once and reused everywhere on the site | Problem finding 2 | Low |

## Unknowns

| Unknown | Why it matters | How to resolve | Owner |
|---|---|---|---|
| How many people arrive on a closed day | Would size the cost of wrong hours | Not worth measuring; fix the hours instead | None |
| Whether customers would use an order form | Decides if a form is ever worth building | Ask in the shop for a month after launch | Owner |
| How many people find the bakery through search today | Needed as a growth baseline | Measure for two weeks after launch, before any growth change | Maintainer |
| Whether the call tally is complete | The success measure depends on it | Keep the same tally method after launch so the comparison is like for like | Owner |

## Sources

| ID | Source | Type | Date | Reliability |
|---|---|---|---|---|
| I1 | Interview with the bakery owner | First-hand interview | 2026-10-05 | Primary |
| R1 | Counter tally of phone calls, 2026-09-21 to 2026-10-04 | Owner's record | 2026-10-05 | Primary, self-reported |
| R2 | Last 30 direct messages on the bakery's social profile, reviewed with the owner | Owner's record | 2026-10-05 | Primary |
| R3 | The bakery's map listing and social profile as they appeared | Observation | 2026-10-05 | Primary |
| T1 to T4 | Walk-through of four small-bakery websites on a phone | Observation | 2026-10-05 | Anecdotal |
| S1 | [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), W3C Recommendation | Standard | 2026-10-05 | Primary |
| S2 | [schema.org `Bakery` type](https://schema.org/Bakery) | Vocabulary reference | 2026-10-05 | Primary |

## Recommendation for stage 2

Proceed with a narrow scope: a small site whose first job is correct hours, address, and menu, and whose second job is better custom-order inquiries. Leave ordering and forms out until there is evidence they are wanted.
