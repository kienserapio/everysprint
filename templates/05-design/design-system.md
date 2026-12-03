---
title: Design system
stage: 5
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Design system

Purpose: the tokens, components, and rules that every screen is built from, so the interface stays consistent no matter which agent builds it.

<!-- This document describes intent. It changes only with the user's approval. It prescribes no look of its own: every value below is a placeholder to be decided in the design interview. Name tokens by role (what they are for), not by appearance, so the values can change without renaming. -->

## Direction

<!-- Two or three sentences on the intended feel, the references it draws on (see references/), and what it deliberately avoids. -->

| Question | Answer | Decision |
|---|---|---|
| Existing brand or new look | <answer> | <D-n> |
| Feel | <for example: calm, dense, playful, formal> | <D-n> |
| Primary device | <answer> | <D-n> |
| Themes | <light \| dark \| both> | <D-n> |

## Color roles

<!-- Define colors by role. Add or remove roles to fit the product. Give a value per theme. -->

| Token | Role | Light value | Dark value |
|---|---|---|---|
| `<color-background>` | Page background | <value> | <value> |
| `<color-surface>` | Raised or grouped areas | <value> | <value> |
| `<color-text>` | Primary text | <value> | <value> |
| `<color-text-muted>` | Secondary text | <value> | <value> |
| `<color-border>` | Dividers and outlines | <value> | <value> |
| `<color-accent>` | Primary actions and links | <value> | <value> |
| `<color-on-accent>` | Text on the accent color | <value> | <value> |
| `<color-focus>` | Focus indicator | <value> | <value> |
| `<color-success>` | Positive status | <value> | <value> |
| `<color-warning>` | Caution status | <value> | <value> |
| `<color-danger>` | Errors and destructive actions | <value> | <value> |

### Contrast

<!-- List every foreground and background pair in use, with its measured ratio. WCAG 2.2 AA requires at least 4.5:1 for normal text, 3:1 for large text, and 3:1 for interface components and focus indicators. -->

| Foreground | Background | Ratio | Required | Result |
|---|---|---|---|---|
| `<token>` | `<token>` | <n.nn>:1 | <4.5:1 \| 3:1> | <pass \| fail> |

## Type scale

| Token | Use | Family | Size | Line height | Weight | Letter spacing |
|---|---|---|---|---|---|---|
| `<text-display>` | <largest headings> | <family> | <value> | <value> | <value> | <value> |
| `<text-heading>` | <section headings> | <family> | <value> | <value> | <value> | <value> |
| `<text-body>` | <body copy> | <family> | <value> | <value> | <value> | <value> |
| `<text-small>` | <captions, labels> | <family> | <value> | <value> | <value> | <value> |

<!-- State where fonts are loaded from, the fallback stack, and the minimum body size. -->

## Spacing scale

<!-- One scale used for all padding, margins, and gaps. State the base unit. -->

| Token | Value | Typical use |
|---|---|---|
| `<space-1>` | <value> | <tight gaps inside a control> |
| `<space-2>` | <value> | <use> |
| `<space-3>` | <value> | <use> |
| `<space-4>` | <value> | <use> |
| `<space-5>` | <value> | <section spacing> |

### Layout

| Property | Value |
|---|---|
| Breakpoints | <values> |
| Content maximum width | <value> |
| Grid | <columns and gutter per breakpoint> |
| Page margins | <value per breakpoint> |

## Radius

| Token | Value | Use |
|---|---|---|
| `<radius-small>` | <value> | <controls> |
| `<radius-medium>` | <value> | <cards> |
| `<radius-full>` | <value> | <pills, avatars> |

<!-- Rule for nested corners: state how an inner radius relates to its container's radius and padding. -->

## Depth

<!-- How layers are separated: shadows, borders, background shifts, or blur. State which method is used where. -->

| Token | Value | Use |
|---|---|---|
| `<depth-0>` | <value> | <flat surfaces> |
| `<depth-1>` | <value> | <cards> |
| `<depth-2>` | <value> | <menus, dialogs> |

## Motion tokens

<!-- Durations and easings only. What moves, and why, lives in motion-plan.md. -->

| Token | Value | Use |
|---|---|---|
| `<duration-fast>` | <value> | <small state changes> |
| `<duration-base>` | <value> | <most transitions> |
| `<duration-slow>` | <value> | <large surfaces> |
| `<ease-out>` | <value> | <elements entering> |
| `<ease-in-out>` | <value> | <elements moving on screen> |

Reduced motion: <what happens to each kind of motion when the user asks for less>.

## Iconography and imagery

| Topic | Rule |
|---|---|
| Icon set | <source, style, sizes, stroke> |
| Images | <aspect ratios, treatment, formats> |
| Illustration | <style, or "none"> |

## Components

<!-- One row per component in use. Full detail and usage live in component-inventory.md. -->

| Component | Variants | Sizes | Tokens used |
|---|---|---|---|
| <button> | <primary, secondary, ...> | <sizes> | <tokens> |

### <Component name>

<!-- Anatomy, when to use it, when not to, and anything that is not obvious from the table. Copy for each component that needs explanation. -->

## States

<!-- Every interactive component defines every state that applies. A missing state is a defect. -->

| State | Visual treatment | Applies to |
|---|---|---|
| Default | <treatment> | All |
| Hover | <treatment> | Pointer devices |
| Focus-visible | <treatment> | All interactive elements |
| Active or pressed | <treatment> | <components> |
| Disabled | <treatment> | <components> |
| Loading | <treatment> | <components> |
| Empty | <treatment> | <lists, tables, pages> |
| Error | <treatment> | <inputs, pages> |
| Selected | <treatment> | <components> |

## Accessibility

Target: WCAG 2.2 level AA.

| Requirement | Rule for this product |
|---|---|
| Contrast | Every pair in the contrast table passes |
| Focus | <how focus is shown; never removed> |
| Target size | <minimum size for interactive targets> |
| Keyboard | <every action reachable; logical order; no traps> |
| Text | <minimum size; reflow at 200 percent zoom> |
| Motion | <reduced-motion behavior> |
| Semantics | <headings, landmarks, labels, alternative text> |
| Color | Meaning is never carried by color alone |

## Content style

<!-- Capitalization, punctuation, numbers, dates, and tone. Short. -->

## Implementation

| Topic | Location |
|---|---|
| Token source file | <path> |
| Component directory | <path> |
| How to add a token | <ask the user; update this document first> |

## Change history

| Date | Change | Approved by | Decision |
|---|---|---|---|
| <YYYY-MM-DD> | <what changed> | <user> | <D-n> |
