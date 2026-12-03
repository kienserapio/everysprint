---
title: Product requirements document
stage: 2
status: approved
owner: prd-writer
last_synced: 1c0e4a2
---

# Product requirements document

Purpose: what the Larkspur Bakery website must do, for whom, and how success is measured, so that every later stage builds the same thing.

This document holds product decisions only. How the site is built is in the [technical design](../03-architecture/tdd.md). Decision IDs refer to the [decision log](../DECISIONS.md); findings refer to the [research brief](../01-discovery/research-brief.md).

## Summary

Larkspur Bakery needs a small website that answers the questions people ask before they visit: is it open today, where is it, what does it sell, and how do I order a cake.

The first release is five pages. It gives correct hours and the address within one tap of the home page, publishes the menu as readable text, and explains how to request a custom cake so that inquiries arrive with the details needed to quote.

The site takes no orders and collects no information.

## Problem and users

### Problem

The bakery has no website, and the hours shown on its map listing are wrong. About eleven phone calls a week ask only about hours or location, and the newest published menu is seven months old.

Custom cake requests arrive without a date or a serving count seven times out of ten, and three in ten ask for less notice than the bakery needs.

### Users

| User | What they are doing right before they use this | What they use today |
|---|---|---|
| Nearby visitor | Deciding whether to walk over now or tomorrow, usually on a phone | The map listing, or a phone call |
| Celebration planner | Planning a birthday or gathering one to three weeks ahead, comparing bakeries | A direct message or a phone call |

### Personas

**Nearby visitor (primary).** Lives or works within a 15-minute walk. Wants one fact, quickly: open or not, and until when. Often outdoors, on a phone, one-handed. Includes older regulars who prefer large text and a phone number they can tap. Leaves if the answer takes more than a few seconds to find.

**Celebration planner (secondary).** Orders a custom cake a few times a year. Wants to know what is possible, how much notice is needed, a rough price, and what to send. Usually browsing in the evening, on a phone or a laptop. Leaves if the process looks like effort before any information is given.

### Other people who touch it

The owner sends content changes. The maintainer makes them (D-9). Neither needs an administration screen.

## Goals and success measures

| Goal | Measure | Baseline | Target | By when | How it is measured |
|---|---|---|---|---|---|
| Fewer calls that only ask about hours or location | Calls a week | 11 (two-week tally, September 2026) | 5 or fewer | 2026-12-31 | Owner's counter tally, same method as the baseline |
| More custom-order inquiries | Inquiries a week, by email and phone | 3 | 6 | 2026-12-31 | Owner's counter tally plus inquiry emails received |
| Inquiries arrive complete | Share that include the date and serving count | 3 in 10 | 7 in 10 | 2026-12-31 | Owner reviews inquiry emails monthly |
| Hours are easy to find | People who can state today's closing time within 10 seconds of opening the home page on a phone | Not applicable | 5 of 5 | Before launch | Five people in the shop, timed by the owner |

Approved by the owner (D-4, D-7).

## Non-goals

| Non-goal | Reason | Revisit when |
|---|---|---|
| Online ordering and payments | The counter and phone handle orders; taking money online adds cost and risk | The owner asks for it |
| Accounts or saved details | Nothing on the site is personal to a visitor | Never, for this site |
| A contact or order form | The site should collect no data (D-6); email and phone are enough for three inquiries a week | Open decision O-1, before September 2027 |
| A blog or newsletter | No one has time to write one | The owner asks for it |
| Live stock ("is the sourdough sold out?") | Changes hourly; cannot be kept accurate | Never, for a static site |
| Delivery information | The bakery does not deliver | The bakery starts delivering |
| An embedded map | Adds third-party scripts and weight for little gain (D-15) | Never, unless visitors ask |

Approved by the owner (D-3, D-7).

## Requirements

### Functional requirements

| ID | Requirement | Priority | Story |
|---|---|---|---|
| FR-1 | A visitor can see today's opening hours on the home page without scrolling on a phone | must | US-1 |
| FR-2 | A visitor can see the full week's hours, with today marked, and any upcoming closures | must | US-1 |
| FR-3 | A visitor can see the address and get directions in their own maps application with one tap | must | US-2 |
| FR-4 | A visitor can call the bakery with one tap from any page | must | US-2 |
| FR-5 | A visitor can read the full menu as text, grouped by category, with prices | must | US-3 |
| FR-6 | A visitor can see which menu items are vegetarian, vegan, or made without gluten ingredients, and a plain allergen notice | must | US-3 |
| FR-7 | A visitor can see which menu items are seasonal | should | US-3 |
| FR-8 | A visitor can learn how custom orders work: what can be made, the notice needed, starting prices, and what to include in a request | must | US-4 |
| FR-9 | A visitor can start a custom-order email that already lists the details to fill in | must | US-5 |
| FR-10 | A visitor can read the bakery's story and see photographs of the shop and its baking | should | US-6 |
| FR-11 | A visitor who follows a broken link sees a helpful page with the way back to the main pages | should | None |

### Quality requirements

| ID | Requirement | Measure |
|---|---|---|
| QR-1 | The site works on phones first | Every page is usable at 360 pixels wide with no sideways scrolling |
| QR-2 | The site is usable by people with disabilities | Meets WCAG 2.2 level AA |
| QR-3 | Pages feel instant on a phone connection | The main content of every page appears within 2 seconds on a mid-range phone on a slow mobile connection, in a lab test |
| QR-4 | The site respects privacy | Sets no cookies; collects no personal data; loads no third-party advertising or social scripts |
| QR-5 | Hours, address, and phone are never inconsistent | Each appears identically everywhere on the site |
| QR-6 | Search engines and assistants can read the essentials | Name, address, hours, and phone are present as page text and as structured data |
| QR-7 | The essentials work without scripts | Hours, address, menu, and contact details are readable with scripts turned off |

### Content requirements

| Content | Supplied by | Needed by |
|---|---|---|
| Opening hours and planned closures through January 2027 | Owner | Sprint 1 |
| Address, phone number, email address | Owner | Sprint 1 |
| Menu: items, short descriptions, prices, dietary notes | Owner | Sprint 2 |
| Story text, about 250 words | Owner | Sprint 2 |
| 12 photographs with a note on what each shows | Owner | Sprint 2 |
| Custom-order details: notice needed, starting prices, sizes | Owner | Sprint 2 |

## User stories

### US-1: Check whether the bakery is open

**As a** nearby visitor, **I want** to see today's hours immediately, **so that** I can decide whether to come now.

1. Given I open the home page on a phone, when it loads, then I see today's opening and closing time, or "Closed today", without scrolling.
2. Given today is a day the bakery is closed, when I look at the hours, then I see that it is closed and when it next opens.
3. Given I open the Visit page, when I look at the week's hours, then today's row is marked in a way that does not rely on color alone.
4. Given my browser has scripts turned off, when I open the Visit page, then I still see the full week's hours.

### US-2: Find or call the bakery

**As a** nearby visitor, **I want** the address and phone number to be tappable, **so that** I can get directions or call without copying anything.

1. Given I am on the Visit page, when I tap "Get directions", then my maps application opens with the bakery's address.
2. Given I am on any page on a phone, when I tap the phone number, then my phone offers to call it.
3. Given I am on a device that cannot make calls, when I look at the phone number, then I can read and select it as text.

### US-3: Read the menu

**As a** nearby visitor, **I want** to read what the bakery sells and what it costs, **so that** I know what to expect before I go.

1. Given I open the Menu page, when it loads, then items are grouped under category headings with a price for each.
2. Given an item is vegetarian, vegan, or made without gluten ingredients, when I read it, then a text label says so.
3. Given I have an allergy, when I read the page, then I see a plain notice that everything is made in one kitchen that handles wheat, milk, eggs, and nuts, and that I should ask at the counter.
4. Given an item is seasonal, when I read it, then it is labeled "Seasonal".

### US-4: Understand custom orders

**As a** celebration planner, **I want** to know what is possible and how much notice is needed, **so that** I can tell whether this bakery fits my date and budget.

1. Given I open the Custom orders page, when it loads, then the notice needed (five days) is stated in the first screen.
2. Given I want a rough cost, when I read the page, then I see starting prices by size.
3. Given my date is less than five days away, when I read the page, then I am told to call, because the bakery can sometimes help.

### US-5: Send a complete inquiry

**As a** celebration planner, **I want** to know exactly what to send, **so that** I get a quote without a back-and-forth.

1. Given I tap "Email your request", when my email application opens, then the message is addressed to the bakery and lists the details to fill in: date needed, number of servings, flavor, any message on the cake, and allergies.
2. Given I have no email application set up, when I look at the page, then the email address and phone number are shown as text I can copy.

### US-6: Get a feel for the place

**As a** visitor of either kind, **I want** to read who runs the bakery and see what it looks like, **so that** I can decide whether it is my kind of place.

1. Given I open the Our story page, when it loads, then I see the story text and photographs of the shop.
2. Given I use a screen reader, when I reach a photograph, then I hear a description of what it shows.

## Scope by release

| Release | Included | Target date |
|---|---|---|
| First release | FR-1 to FR-11; QR-1 to QR-7 | Live by 2026-11-06 (D-5) |
| Later | Nothing scheduled. See open decisions O-1 and O-2 | Not scheduled |

## Constraints

| Constraint | Detail | Source |
|---|---|---|
| Deadline | Live by 2026-11-06, one week before holiday pre-orders open | D-5 |
| Budget | No monthly running cost beyond the yearly domain renewal | D-10 |
| Privacy | No personal data collected; no cookies | D-6 |
| Upkeep | Content changes are made by the maintainer within two working days of a request | D-9 |
| Images | Bakery photographs only | D-15 |

## Risks and open questions

| Risk or question | Impact | Likelihood | Mitigation or owner |
|---|---|---|---|
| Hours or menu go out of date after launch | High | Medium | One data file each; a two-working-day update promise (D-9); a monthly reminder to the owner |
| Photographs or menu text arrive late | Medium | Medium | Sprint 1 needs neither; sprint 2 can start with the menu alone |
| The call tally is kept inconsistently | Medium | Medium | Same tally sheet and method before and after launch |
| Email links do not work for people without an email application | Low | Medium | Address and phone shown as text beside the link (US-5) |
| Whether a form is wanted next year | Low | Unknown | Open decision O-1 |

## Approval

| Item | Approved by | Date | Decision |
|---|---|---|---|
| Scope | Owner | 2026-10-06 | D-7 |
| Non-goals | Owner | 2026-10-06 | D-7 |
| Success measures | Owner | 2026-10-06 | D-7 |
