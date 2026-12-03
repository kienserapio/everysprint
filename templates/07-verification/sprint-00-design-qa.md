---
title: Sprint 00 design QA report
stage: 7
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Sprint 00 design QA report

Purpose: the independent check of the built interface against the design system and the UX specification.

<!-- Copy to docs/07-verification/sprint-NN-design-qa.md. Written by a design verifier that did not build the sprint. It reports and never fixes. Only for sprints that change the interface. -->

## Summary

| Field | Value |
|---|---|
| Sprint plan | `docs/04-planning/sprints/sprint-NN.md` |
| Verifier | <agent or role> |
| Date | <YYYY-MM-DD> |
| Build reviewed | <commit> |
| Screens reviewed | <list> |
| Verdict | <pass \| fail> |
| Open blockers | <n> |

## Token compliance

| Check | Result | Evidence |
|---|---|---|
| Colors come from tokens; no raw values | <pass \| fail> | <search performed, files with violations> |
| Type styles come from the type scale | <result> | |
| Spacing comes from the spacing scale | <result> | |
| Radius and depth come from tokens | <result> | |
| Motion uses duration and easing tokens | <result> | |

## Screens against the UX specification

| Screen | Content and order match | Primary action is clear | States present | Result |
|---|---|---|---|---|
| <screen> | <yes \| no> | <yes \| no> | <all \| missing: list> | <pass \| fail> |

## Component states

| Component | Default | Hover | Focus | Active | Disabled | Loading | Empty | Error |
|---|---|---|---|---|---|---|---|---|
| <component> | <pass \| fail \| n/a> | | | | | | | |

## Responsive review

| Screen | 360 | 768 | 1280 | Issues |
|---|---|---|---|---|
| <screen> | <pass \| fail> | <pass \| fail> | <pass \| fail> | <overflow, overlap, cut-off text, cramped targets> |

Screenshots: `screenshots/sprint-NN/`.

## Visual quality

| Check | Result | Notes |
|---|---|---|
| Alignment and consistent spacing | <result> | |
| Visual hierarchy: one clear focal point per screen | <result> | |
| Text: line length, wrapping, no orphaned words in headings | <result> | |
| Images: correct ratio, no distortion, no layout shift on load | <result> | |
| Nested corner radii are consistent | <result> | |

## Motion

| Check | Result | Notes |
|---|---|---|
| Every animation is in the motion plan | <result> | |
| Animations are smooth on the slowest target device | <result> | |
| Reduced-motion setting is respected | <result> | |

## Accessibility of the design

| Check | Result | Evidence |
|---|---|---|
| Contrast of every text and background pair in use | <result> | <measured ratios> |
| Focus indicator visible on every interactive element | <result> | |
| Target sizes meet the design system minimum | <result> | |
| Meaning is not carried by color alone | <result> | |

## Findings

| ID | Severity | Finding | Screen | Width | Expected | Actual | Screenshot | Status |
|---|---|---|---|---|---|---|---|---|
| DB-1 | <blocker \| note> | <finding> | <screen> | <width> | <per design system or UX spec> | <what was built> | <path> | <open \| fixed and re-verified> |

## Proposed design system changes

<!-- Gaps found in the design system itself. These need the user's approval; the verifier only proposes. -->

| Proposal | Reason |
|---|---|
| <token or rule> | <what it would fix> |

## Verdict

<!-- One paragraph: pass or fail, open blockers, and what must happen next. -->
