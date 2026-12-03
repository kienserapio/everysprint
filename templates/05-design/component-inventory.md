---
title: Component inventory
stage: 5
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Component inventory

Purpose: every component the product uses, where it comes from, and where it appears, so nothing is built twice.

<!-- Check this list before building a component. Add a row before adding a component. -->

## Summary

| Source | Count |
|---|---|
| From a library, used as is | <n> |
| From a library, customized | <n> |
| Built for this project | <n> |

## Libraries

<!-- Record the source and the date checked for any library claim that can change. -->

| Library | Used for | Version | Documentation (date checked) |
|---|---|---|---|
| <library> | <purpose> | <version> | <link> (<YYYY-MM-DD>) |

## Components

| Component | Source | Variants | States covered | Used on | Location | Status |
|---|---|---|---|---|---|---|
| <name> | <library \| customized \| custom> | <variants> | <all \| list of missing states> | <screens> | <path> | <planned \| built \| verified> |

## Component details

### <Component name>

| Property | Value |
|---|---|
| Purpose | <what it is for> |
| Use when | <situation> |
| Do not use when | <situation, and what to use instead> |
| Properties | <inputs it accepts> |
| Accessibility | <role, label, keyboard behavior> |
| Tokens | <tokens it uses> |

<!-- Copy for each custom or customized component. -->

## Patterns

<!-- Combinations of components that recur: page header, form layout, list with empty state. -->

| Pattern | Made of | Used on |
|---|---|---|
| <pattern> | <components> | <screens> |

## Gaps

| Needed | For | Decision |
|---|---|---|
| <component not yet available> | <screen or story> | <build \| adopt from library \| avoid> |
