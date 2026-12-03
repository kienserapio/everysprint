---
title: Baseline metrics
stage: 9
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Baseline metrics

Purpose: the measurements taken before any growth change, so that later results can be compared with something real.

<!-- The stage 9 gate requires this document to be complete before the first growth change ships. Record how each value was measured; a number without a method cannot be compared later. Do not adjust a baseline after the fact; add a new measurement instead. -->

## Measurement window

| Field | Value |
|---|---|
| Window | <start date> to <end date> |
| Commit in production | <commit> |
| Recorded on | <YYYY-MM-DD> |
| Recorded by | <role> |
| Unusual events in the window | <holiday, launch announcement, outage, or "none"> |

## Product metrics

| Metric | Definition | Value | Source | Notes |
|---|---|---|---|---|
| <primary metric from the PRD> | <exactly what is counted> | <value> | <tool or manual count> | <caveats> |

## Traffic

| Metric | Value | Source |
|---|---|---|
| Visitors | <value> | <tool> |
| Page views | <value> | <tool> |
| Top pages | <list with counts> | <tool> |
| Sources | <direct, search, referral, social: counts> | <tool> |
| Devices | <mobile, desktop: share> | <tool> |

## Search

| Metric | Value | Source |
|---|---|---|
| Pages indexed | <value> | <tool> |
| Impressions | <value> | <tool> |
| Clicks | <value> | <tool> |
| Top queries | <list> | <tool> |

## Answer engines

<!-- Copy the snapshot from aeo-audit.md, or write "not measured" with the reason. -->

| Date | Assistant | Questions tested | Site cited | Accurate |
|---|---|---|---|---|
| <YYYY-MM-DD> | <assistant> | <n> | <n of n> | <n of n> |

## Performance

| Page | Measure | Value | Source |
|---|---|---|---|
| <page> | <measure> | <value> | <field \| lab, tool> |

## Funnel

| Step | Count | Rate from previous step |
|---|---|---|
| <step> | <value> | <percent> |

## Tracking verification

| Event or metric | Test performed | Result | Date |
|---|---|---|---|
| <event> | <how a test event was sent> | <received \| not received> | <YYYY-MM-DD> |

## Not measured

| Metric | Reason | Plan |
|---|---|---|
| <metric> | <no tool, too little data, not applicable> | <how and when it will be measured> |

## Later measurements

<!-- Append, never overwrite. -->

| Date | Metric | Value | Change from baseline | Related experiment |
|---|---|---|---|---|
| <YYYY-MM-DD> | <metric> | <value> | <difference> | <G-n> |
