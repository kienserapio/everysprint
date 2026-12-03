---
title: SEO audit
stage: 9
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# SEO audit

Purpose: how well search engines can find, read, and rank the site, with findings ordered by impact and a fix for each.

<!-- Record the date and tool for every measurement. Search engine guidance changes; cite the source and the date checked for any rule you rely on. -->

## Summary

| Field | Value |
|---|---|
| Site audited | <address> |
| Date | <YYYY-MM-DD> |
| Commit | <commit> |
| Tools | <tools and versions> |
| Pages audited | <n of n> |
| Top three findings | <one line each> |

## Crawling and indexing

| Check | Result | Evidence | Fix |
|---|---|---|---|
| `robots.txt` present and correct | <pass \| fail> | <contents summary> | <action> |
| XML sitemap present, complete, and referenced | <result> | | |
| Canonical address on every page | <result> | | |
| No important page blocked or set to noindex | <result> | | |
| Redirects: one hop, permanent where intended | <result> | | |
| Error pages return the correct status | <result> | | |

## On-page

| Page | Title | Description | One H1 | Heading order | Alternative text | Internal links | Result |
|---|---|---|---|---|---|---|---|
| <page> | <length, unique: yes \| no> | <length, unique> | <yes \| no> | <ok \| issue> | <ok \| n missing> | <n> | <pass \| fail> |

## Structured data

| Page | Type | Valid | Tool | Notes |
|---|---|---|---|---|
| <page> | <schema type> | <yes \| no> | <validator, date> | <errors or warnings> |

## Performance

<!-- Field data where available; lab data otherwise. State which. -->

| Page | Measure | Value | Threshold | Source | Result |
|---|---|---|---|---|---|
| <page> | <loading, interactivity, visual stability measures> | <value> | <threshold, with source and date checked> | <field \| lab, tool> | <pass \| fail> |

## Mobile and accessibility

| Check | Result | Evidence |
|---|---|---|
| Usable at 360 pixels wide without horizontal scrolling | <result> | |
| Text readable without zooming | <result> | |
| Tap targets large enough and spaced | <result> | |

## Content and keywords

| Page | Target query | Search intent | Covered | Gap |
|---|---|---|---|---|
| <page> | <query> | <informational \| navigational \| transactional \| local> | <yes \| partly \| no> | <what is missing> |

## Local presence

<!-- For businesses with a physical location. Delete otherwise. -->

| Check | Result | Notes |
|---|---|---|
| Name, address, and phone are identical everywhere they appear | <result> | |
| Business listing claimed and complete | <result> | |
| Hours match the site | <result> | |

## Links

| Check | Result | Notes |
|---|---|---|
| No broken internal links | <result> | <tool, count> |
| No broken outbound links | <result> | |
| Notable inbound links | <count or "unknown"> | <source> |

## Findings

| ID | Finding | Pages | Impact | Effort | Fix | Status |
|---|---|---|---|---|---|---|
| SEO-1 | <finding> | <pages> | <high \| medium \| low> | <effort> | <action> | <open \| fixed, commit> |

## Rules relied on

| Rule | Source | Date checked |
|---|---|---|
| <rule> | <link to primary documentation> | <YYYY-MM-DD> |
