---
title: Motion plan
stage: 5
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Motion plan

Purpose: what moves in the interface, why it moves, and which tokens it uses, so motion is deliberate and consistent.

<!-- Every animation needs a reason from the list below. If it has none, remove it. Durations and easings come from the motion tokens in design-system.md. -->

## Approach

<!-- Two or three sentences: how much motion this product wants (decision reference), and what motion is for here. -->

## Reasons to animate

| Reason | Meaning |
|---|---|
| Feedback | Confirms that an action was received |
| Continuity | Shows where something came from or went |
| Orientation | Shows how screens or layers relate |
| Attention | Points at one thing that changed |
| Character | Expresses the brand, used sparingly |

## Motion inventory

| Element | Trigger | What changes | Duration token | Easing token | Reason | Reduced motion |
|---|---|---|---|---|---|---|
| <element> | <hover \| press \| enter \| exit \| scroll \| load> | <opacity, position, scale> | `<token>` | `<token>` | <reason> | <instant \| fade only \| unchanged> |

## Rules

<!-- Product-wide rules. Examples of the kind of rule to write: which properties may be animated, whether animations can be interrupted, how frequent actions are treated, limits on distance and scale. -->

1. <rule>
2. <rule>

## Page and layer transitions

| Transition | From | To | Behavior |
|---|---|---|---|
| <navigation \| dialog \| drawer \| menu> | <state> | <state> | <description with tokens> |

## Gestures

<!-- Drag, swipe, pull, pinch: what they do, thresholds, and what happens on release. Delete if there are none. -->

| Gesture | Element | Result | Threshold | Cancel behavior |
|---|---|---|---|---|
| <gesture> | <element> | <result> | <value> | <behavior> |

## Sound and haptics

<!-- Delete if there are none. -->

| Event | Feedback | Can be turned off |
|---|---|---|
| <event> | <sound or haptic> | <yes \| no> |

## Reduced motion

<!-- What happens when the user asks for less motion. State it per category, not per element. -->

| Category | With reduced motion |
|---|---|
| Feedback | <behavior> |
| Transitions between screens | <behavior> |
| Decorative motion | <removed> |

## Performance

| Rule | Check |
|---|---|
| <for example: animations stay smooth on the slowest target device> | <how it is measured> |

## Not animated

<!-- Things deliberately left still, and why. -->

- <element>: <reason>
