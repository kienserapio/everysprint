---
title: UX specification
stage: 5
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# UX specification

Purpose: what each screen is for, what is on it, and how people move between screens, before any interface is built.

<!-- This document describes structure and behavior. Look and feel belongs in design-system.md. Each screen exists for one primary action; if you cannot name it, the screen is not ready. -->

## Design principles for this product

<!-- Three to five short principles drawn from the personas and the design interview. Each should settle an argument. -->

1. <principle>: <what it means in practice>

## Site map

<!-- Every screen or route and how they nest. -->

```text
<root>
  <screen>
    <child screen>
  <screen>
```

| Screen | Route | Primary action | Who uses it |
|---|---|---|---|
| <screen> | <route> | <the one thing it exists for> | <persona> |

## Navigation

<!-- Global navigation, secondary navigation, and how each behaves on small and large screens. -->

| Element | Contents | Small screens | Large screens |
|---|---|---|---|
| <header \| tab bar \| sidebar \| footer> | <items in order> | <behavior> | <behavior> |

## User flows

### <Flow name>

<!-- Story: US-n. The steps the user takes and what the system shows at each one, including the failure path. -->

1. <user action> -> <what the system shows>
2. <user action> -> <what the system shows>
3. On failure: <what the user sees and can do next>

## Screens

### <Screen name>

| Property | Value |
|---|---|
| Route | <route> |
| Primary action | <action> |
| Entry points | <where users arrive from> |
| Stories | <US-n> |

**Content, in order**

1. <section>: <what it contains and why it is in this position>
2. <section>: <contents>

**States**

| State | When | What is shown |
|---|---|---|
| Loading | <condition> | <skeleton, spinner, or nothing> |
| Empty | <condition> | <message and next action> |
| Error | <condition> | <message and recovery> |
| Success | <condition> | <confirmation> |

**Responsive behavior**

| Width | Layout |
|---|---|
| 360 | <layout> |
| 768 | <layout> |
| 1280 | <layout> |

<!-- Copy the screen section for each screen. -->

## Content rules

<!-- Voice, tone, and wording rules: how buttons are labeled, how errors are phrased, capitalization, date and number formats. -->

| Topic | Rule | Example |
|---|---|---|
| <button labels> | <rule> | <example> |

## Forms and input

<!-- For each form: fields, validation, when errors appear, what happens on submit. Delete if there are no forms. -->

| Form | Field | Type | Required | Validation | Error message |
|---|---|---|---|---|---|
| <form> | <field> | <type> | <yes \| no> | <rule> | <message> |

## Accessibility requirements

<!-- Requirements specific to these screens: heading order, landmarks, focus order, alternative text, announcements. General rules live in design-system.md. -->

| Screen | Requirement |
|---|---|
| <screen> | <requirement> |

## Open questions

| Question | Owner | Decision |
|---|---|---|
| <question> | <who> | <O-n> |
