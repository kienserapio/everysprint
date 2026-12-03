---
title: Growth plan
stage: 9
status: approved
owner: growth-engineer
last_synced: 9d20c7e
---

# Growth plan

Purpose: the baseline, the audits, and the planned experiments for the Larkspur Bakery site. In lite mode this file also holds the SEO audit, the AEO audit, and the baseline metrics.

Focus for this year: local search, and plain answers to custom-order questions. No paid advertising (D-18).

## Success measures from the PRD

| Measure | Before the site | Target by 2026-12-31 | Source |
|---|---|---|---|
| Custom-order inquiries per week | 3 | 6 | Owner's tally (D-4) |
| Phone calls asking about hours or location per week | 11 | 5 | Owner's tally (D-4) |

## Baseline

Window: 2026-11-04 to 2026-11-17 (two weeks after launch). Recorded before any growth change.

| Metric | Value | Source |
|---|---|---|
| Visits | 1,184 (about 85 a day) | Analytics |
| Share of visits on phones | 78 percent | Analytics |
| Top entry pages | Home 61 percent, Menu 19 percent, Visit 12 percent | Analytics |
| Visits from search | 46 percent | Analytics, referrer |
| Visits from the map listing | 31 percent | Analytics, referrer |
| `directions_click` | 142 | Analytics |
| `phone_click` | 57 | Analytics |
| `email_click` | 19 | Analytics |
| Custom-order inquiries per week | 5 (average of two weeks) | Owner's tally |
| Hours or location calls per week | 7 (average of two weeks) | Owner's tally |

Both PRD measures are moving toward target. Two weeks is too short to credit the site alone; the holiday season also affects both.

## SEO audit

Run on 2026-11-18 against the production site.

| Check | Result | Action |
|---|---|---|
| Pages indexed | 5 of 5 | None |
| Unique titles and descriptions | 5 of 5 | None |
| Structured data | `Bakery` type valid; matches page text | None |
| Sitemap and robots file | Present and correct | None |
| Speed on a phone (lab) | Main content within 1.6 seconds on every page | None |
| Business listing matches the site | **No**: listing shows Monday hours; the bakery is closed Mondays | Owner to correct the listing (experiment G-1) |
| Searches with impressions | "bakery alder hollow", "custom cakes alder hollow", "sourdough near me" | Track monthly |

## AEO audit

How the bakery appears when people ask AI assistants. Run on 2026-11-18 by asking four assistants the same five questions.

| Question | Typical result | Gap |
|---|---|---|
| "Is Larkspur Bakery open on Monday?" | Two of four answered "yes", from the old listing | Fixed by correcting the listing (G-1) |
| "Where can I get a custom cake in Alder Hollow?" | One of four named the bakery | The site states notice and starting prices, but not in a question-and-answer form |
| "Does Larkspur Bakery have vegan options?" | Three of four answered correctly from the menu page | None |
| "How much notice for a custom cake?" | One of four found "five days" | Same as above |
| "What time does Larkspur Bakery open on Saturday?" | Four of four correct | None |

## Experiments

One at a time, each with a hypothesis, a measure, and a stop date.

| ID | Change | Hypothesis | Measure | Start | Stop | Status |
|---|---|---|---|---|---|---|
| G-1 | Correct the business listing so it matches the site exactly | Wrong Monday hours cause calls and wasted trips | Hours calls per week; assistant answers to the Monday question | 2026-11-19 | 2026-12-03 | Running |
| G-2 | Add a short "Questions about custom cakes" section with four plain questions and answers | Plain answers are found and quoted by search and assistants | `email_click` per week; assistants naming the bakery for custom cakes | 2026-12-04 | 2026-12-31 | Planned |

G-2 adds text to the Custom orders page. It does not change the requirements' intent, but it is new content, so it will go through `/every:amend` and the owner's approval before it is built.

## Review rhythm

- Weekly: the owner's two tallies and the three click events.
- Monthly: search impressions, the AEO questions, and the listing.
- On 2026-12-31: compare both PRD measures with their targets and decide the next focus.
