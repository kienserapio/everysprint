---
title: Decision log
stage: all
status: approved
owner: maintainer
last_synced: 9d20c7e
---

# Decision log

Purpose: the single record of what was decided, by whom, and what it affects. Agents read this before asking a question.

> **Append-only.** Decided rows are never edited or deleted. To change a decision, add a new row that names the row it supersedes.

"Owner" is the bakery's owner, who is the user of the kit. "Maintainer" is the developer who runs the agents and looks after the site.

## Open

| ID | Question | Options considered | Owner | Needed by |
|---|---|---|---|---|
| O-1 | Should the site take holiday pre-orders through a form next year? | Keep email and phone; add a form with a spam control and a retention rule | Owner | Before September 2027 |
| O-2 | Should the menu show which items usually sell out before noon? | Leave as is; add a "goes fast" tag | Owner | Next menu review |

## Decided

### Requirements interview, 2026-10-06

| ID | Date | Question | Decision | Decided by | Affects | Supersedes |
|---|---|---|---|---|---|---|
| D-1 | 2026-10-06 | Who is the site for, and what are they doing right before they open it? | First, people nearby deciding whether to come in today, usually on a phone. Second, people planning a celebration who want a custom cake. | Owner | PRD; UX specification | |
| D-2 | 2026-10-06 | What is the one thing it must do well on day one? | Show today's opening hours, the address, and the menu within one tap of the home page. Hours questions are the most common phone call. | Owner | PRD FR-1 to FR-3; sprint 1 | |
| D-3 | 2026-10-06 | What is explicitly not in the first version? | Online ordering, payments, accounts, a blog, a newsletter, and delivery. The counter and the phone already handle orders. | Owner | PRD non-goals | |
| D-4 | 2026-10-06 | How will we know it worked? | Custom-order inquiries rise from 3 to 6 a week, and phone calls asking about hours or location fall from 11 to 5 a week, both by 2026-12-31. The owner keeps the tally. | Owner | PRD success measures; growth plan | |
| D-5 | 2026-10-06 | What is the deadline, and what is it tied to? | Live by 2026-11-06, one week before holiday pre-orders open on 2026-11-13. | Owner | Roadmap | |
| D-6 | 2026-10-06 | What data does the site hold? | None. No forms, no accounts, no cookies. Inquiries go by email link or phone, so nothing is stored by the site. | Owner | PRD; technical design; infrastructure | |
| D-7 | 2026-10-06 | Are the scope, non-goals, and success measures in the PRD approved? | Yes, as written. | Owner | Stage 2 gate | |

### Architecture interview, 2026-10-07

| ID | Date | Question | Decision | Decided by | Affects | Supersedes |
|---|---|---|---|---|---|---|
| D-8 | 2026-10-07 | What kind of system is this? | A static site generated at build time. No server code and no database, because nothing on the site changes per visitor and nothing is stored (D-6). | Owner, on the maintainer's recommendation | Technical design; infrastructure | |
| D-9 | 2026-10-07 | Who updates content after launch, and how technical are they? | The maintainer edits data files on request, within two working days. The owner sends changes by email and is not expected to edit files. Hours, contact details, and the menu each live in one data file to make this quick. | Owner | Technical design; deploy runbook | |
| D-10 | 2026-10-07 | Where does it deploy, and who pays? | A static host with preview deploys for every pull request, on a plan with no monthly fee. The bakery owns the hosting account and the domain and pays the yearly domain renewal. | Owner | Infrastructure; deploy runbook | |
| D-11 | 2026-10-07 | What happens if the site is down for an hour, and what is monitored? | An hour is acceptable; the shop still runs. No on-call. An uptime check emails the maintainer and the owner. Page analytics without cookies is on from launch. No error-tracking service, because the site runs one small script. | Owner | Infrastructure; deploy runbook | |
| D-12 | 2026-10-07 | Is the architecture approved? | Yes: static site, data files, static host, as described in the technical design. | Owner | Stage 3 gate | |

### Design interview, 2026-10-09

| ID | Date | Question | Decision | Decided by | Affects | Supersedes |
|---|---|---|---|---|---|---|
| D-13 | 2026-10-09 | Existing brand or a new look, and what should it feel like? | A new look built from the shop itself: cream walls, terracotta tiles, a hand-painted sign. Warm, calm, and simple. No sound. Motion only as feedback on things people press. | Owner | Design system | |
| D-14 | 2026-10-09 | Which device first? | Phones. Design at 360 pixels wide first, then 768 and 1280. | Owner | Design system; UX specification; QA reports | |
| D-15 | 2026-10-09 | What content and images exist? | The bakery supplies 12 photographs and the story text. No stock or generated images. No embedded map; the Visit page shows the address as text with a directions link. | Owner | UX specification; sprint 2 | |
| D-16 | 2026-10-12 | Are the design system and the Home and Menu screens approved? | Yes. One change requested and made before approval: body text one step larger on phones. | Owner | Stage 5 gate | |

### Later decisions

| ID | Date | Question | Decision | Decided by | Affects | Supersedes |
|---|---|---|---|---|---|---|
| D-17 | 2026-10-15 | How is "today" worked out for the hours highlight? | In the visitor's browser, using the bakery's time zone, so the highlight is right on any day and from any location. Without scripts the full week shows with no highlight. Found by QA blocker B-1 in sprint 1. | Maintainer | Technical design; sprint 1 | |
| D-18 | 2026-11-18 | Where does growth effort go first? | Local search: make the business listing match the site exactly, and answer custom-order questions in plain text. No paid advertising this year. | Owner | Growth plan | |
