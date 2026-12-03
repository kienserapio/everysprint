---
title: AEO audit
stage: 9
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# AEO audit

Purpose: how well answer engines and AI assistants can find, understand, and correctly cite the site, with findings and fixes.

<!-- Answer engine optimization (AEO) is about being quoted accurately in generated answers, which is different from ranking in a list of links. Results vary between runs and between assistants; record the assistant, the date, and the exact question for every test. Do not claim a ranking or a citation rate you did not measure. -->

## Summary

| Field | Value |
|---|---|
| Site audited | <address> |
| Date | <YYYY-MM-DD> |
| Commit | <commit> |
| Assistants tested | <names and dates> |
| Top three findings | <one line each> |

## Questions people ask

<!-- The questions the audience would put to an assistant, drawn from the personas and the research. -->

| # | Question | Page that should answer it | Answered on the page in plain text |
|---|---|---|---|
| A1 | <question> | <page> | <yes \| partly \| no> |

## Answerability

| Check | Result | Evidence | Fix |
|---|---|---|---|
| Each key question is answered in one or two plain sentences near the top of a page | <pass \| fail> | <pages> | <action> |
| Facts (names, hours, prices, locations, dates) appear as text, not only in images | <result> | | |
| Headings are phrased the way people ask | <result> | | |
| Each page makes sense without the rest of the site | <result> | | |
| Content is readable without running scripts | <result> | <how it was tested> | |
| Dates show when facts were last updated | <result> | | |

## Machine-readable signals

| Check | Result | Notes |
|---|---|---|
| Structured data present and valid for the main entities | <result> | <types> |
| Crawler access rules are deliberate for AI crawlers | <result> | <what `robots.txt` allows and why; cite each crawler's documentation with the date checked> |
| `llms.txt` present, if the project chooses to publish one | <present \| absent \| not applicable> | <note that support varies; cite source and date> |
| Sitemap lists every page that should be cited | <result> | |

## Consistency of facts

<!-- Assistants combine sources. Conflicting facts across the site and other listings produce wrong answers. -->

| Fact | On the site | Elsewhere | Consistent |
|---|---|---|---|
| <name, address, hours, pricing> | <value> | <listing or profile: value> | <yes \| no> |

## Trust signals

| Check | Result | Notes |
|---|---|---|
| Who is behind the site is stated clearly | <result> | |
| Claims link to sources | <result> | |
| Contact details are present | <result> | |

## Citation tests

<!-- Ask each assistant each question and record what came back. This is a snapshot, not a score. -->

| Date | Assistant | Question | Site cited | Answer accurate | Notes |
|---|---|---|---|---|---|
| <YYYY-MM-DD> | <assistant> | <A1> | <yes \| no> | <yes \| partly \| no> | <what was wrong or missing> |

## Findings

| ID | Finding | Pages | Impact | Effort | Fix | Status |
|---|---|---|---|---|---|---|
| AEO-1 | <finding> | <pages> | <high \| medium \| low> | <effort> | <action> | <open \| fixed, commit> |

## Sources relied on

| Claim | Source | Date checked |
|---|---|---|
| <claim about how an assistant or crawler behaves> | <link to primary documentation> | <YYYY-MM-DD> |
