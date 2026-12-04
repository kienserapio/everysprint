# Motion

Standards for when an interface should move and how. They apply to any visual style. The project's own durations and easing curves are tokens in its design system; this file sets the ranges they must fall in.

The guidance here restates widely taught motion-design conventions in this kit's own words. Sources are credited under "Further reading".

## The purpose of motion

Motion in a product interface has three legitimate jobs:

- **Explain a change.** Show where something came from, where it went, or what it turned into.
- **Acknowledge an action.** Confirm that a press, drag, or submission was received.
- **Direct attention.** Point to the one thing that changed.

Motion that does none of these is decoration. Decoration is allowed only in rare moments, and never on something used often.

## 1. Decide whether to animate

Decide by how often the user performs the action. The more often it happens, the less it should move.

| How often it is seen or used | Decision | Examples |
|---|---|---|
| 100 or more times a day | No animation | Typing, list navigation, switching between items in a dense tool, command palette results |
| Tens of times a day | Reduce: shorter, or remove | Tab switches, hover feedback, opening a frequently used menu |
| Occasionally | Standard motion | Dialogs, drawers, toasts, expanding a section |
| Rarely | Delight is allowed | Onboarding, first success, a completed milestone |

**Never animate keyboard-initiated actions.** A user who presses a shortcut wants the result at once. Animation there reads as lag.

Frequency comes from the personas in `docs/02-requirements/personas.md`. Each animated element and its frequency is recorded in `docs/05-design/motion-plan.md`.

Questions to ask before adding any animation:

1. What does this motion explain, acknowledge, or point to?
2. How often will the main persona see it?
3. Would the interface be worse without it?

If the answer to question 3 is "no", leave it out.

## 2. Duration

Interface motion is short. As a general rule it stays under 300 milliseconds. Larger surfaces that travel further may take longer.

| Element | Typical duration |
|---|---|
| Press feedback | About 100 to 160 ms |
| Tooltips and small popovers | About 125 to 200 ms |
| Dropdowns and selects | About 150 to 250 ms |
| Modals and drawers | About 200 to 500 ms |
| Stagger between items in a group | 30 to 80 ms per item |

Rules:

- **Smaller and closer means faster.** A tooltip is quicker than a full-height drawer.
- **Leaving is no slower than entering**, and is often faster. The user has already moved on.
- **Stagger is capped.** The total delay for a staggered group stays short; do not make the last item wait for a long list.
- **Durations are tokens.** A project defines a small set (for example fast, standard, slow) and uses only those.
- **Nothing blocks input.** The user can act before an animation ends.

## 3. Easing

Easing is the shape of the speed over time. The choice depends on what the element is doing.

| Situation | Easing | Why |
|---|---|---|
| Entering or leaving the screen | Ease-out | It starts fast, so the response feels immediate, then settles |
| Moving or resizing while staying on screen | Ease-in-out | It accelerates and decelerates like a physical object |
| Constant motion: progress, spinners, marquees | Linear | A steady rate has no start or end to shape |
| Hover and color changes | A gentle ease or ease-out | The change should be soft and quick |

**Avoid ease-in on interface elements.** It starts slowly, which delays the visible response to the user's action and makes the interface feel sluggish.

The default easing keywords are weak. A project usually defines its own stronger curves as tokens, so the effect is visible at short durations. The curve values belong to the project's design system.

## 4. Physicality

Motion is believable when it behaves like something in the real world.

- **Enter from slightly smaller, not from nothing.** An element that grows from zero size reads as artificial. Begin an entrance a little below full size (roughly 90 to 97 percent) while fading in. This convention is taught in Emil Kowalski's animation material; see Further reading.
- **Origin matters.** A popover, dropdown, or tooltip grows from the control that opened it. A modal has no trigger position that matters, so it grows from the center.
- **Press feedback.** A pressable element responds the moment it is pressed, typically with a slight scale down, and returns on release.
- **Exits mirror entrances.** An element leaves toward where it came from.
- **Direction carries meaning.** Moving forward in a flow and moving back use opposite directions, consistently.
- **Shared elements stay connected.** When one element becomes another, such as a card opening into a detail view, it transforms; it does not vanish and reappear.
- **Objects keep their weight.** Larger surfaces move a little more slowly than small ones.

## 5. Springs

A spring animation is driven by physical parameters, not a fixed duration and curve. It suits anything that follows the user's hand.

- **Use springs for gestures**: dragging, swiping, pulling a sheet, and anything released with velocity.
- **Carry the velocity.** When the user lets go, the element continues at the speed it was moving. A fixed-duration tween cannot do this.
- **Keep bounce subtle.** A small overshoot adds life. A large one looks playful and slows the user; keep it for rare moments, if at all.
- **No bounce for plain interface changes.** A menu that opens from a click does not need to overshoot.
- **Springs are interruptible by nature**, which makes them a good default for anything that can be reversed mid-way.

## 6. Interruptibility

The user can change their mind at any moment, and the interface must keep up.

- A transition can be reversed mid-way and continues from its current position and speed. It does not jump to the end or restart from the beginning.
- Input is never ignored because an animation is still running.
- Rapid repeated actions, such as toggling quickly, stay smooth.
- Prefer techniques that retarget in flight (transitions, springs) over fixed keyframe sequences for anything the user can trigger repeatedly.

## 7. Performance

Dropped frames undo the benefit of any animation.

- **Animate transform and opacity only.** These can be handled by the compositor without recalculating layout or repainting.
- **Do not animate layout properties** such as width, height, top, left, margin, or padding. Use a transform to get the same visual result.
- **Be careful with blur and large shadows** on moving elements; they are costly to repaint.
- **Test on a modest device**, not only on a fast development machine.
- **Keep off-screen work paused.** Looping animations stop when not visible.
- If an animation cannot run smoothly on the target devices, simplify or remove it.

## 8. Reduced motion

Some users are made unwell by movement, and the system lets them say so. Respect it.

- **Gentler, not zero.** With reduced motion on, keep opacity fades and color changes, which help the user follow what changed. Remove movement, scaling, parallax, and bounce.
- Automatic and looping motion stops.
- State changes still communicate. The result must be as clear as with motion on.
- On the web, the setting is read with the `prefers-reduced-motion` media feature; see the [MDN reference](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion). Native platforms expose an equivalent setting.

```css
@media (prefers-reduced-motion: reduce) {
  .panel {
    /* keep the fade, drop the movement */
    transition: opacity var(--duration-fast) var(--ease-enter);
    transform: none;
  }
}
```

The token names above are placeholders for the project's own.

## 9. Hover only where hover exists

Touch screens have no hover. A hover style applied on touch sticks after a tap and misleads.

- Apply hover effects only on devices with a hovering, precise pointer.
- Never make hover the only way to reveal information or an action.
- Focus gets the same affordance as hover, so keyboard users see it too.

```css
@media (hover: hover) and (pointer: fine) {
  .row:hover {
    background: var(--color-surface-hover);
  }
}
```

## 10. Motion tokens and the motion plan

The design system defines the tokens. The motion plan says where each is used.

| Token group | Typical members |
|---|---|
| Durations | A small set, such as fast, standard, slow, within the ranges in section 2 |
| Easings | Enter and exit (ease-out), move (ease-in-out), linear |
| Springs | One or two presets for gestures, with subtle bounce |
| Distances and scales | Entrance offset, entrance start scale, press scale |

`docs/05-design/motion-plan.md` holds one row per animated element:

```markdown
| Element | Trigger | Frequency | Animates | Duration token | Easing token | Reduced motion |
|---|---|---|---|---|---|---|
| Dialog | Click | Occasional | Opacity, scale from near full size | standard | enter | Fade only |
| List row selection | Click or key | 100+ a day | Nothing | none | none | Same |
```

## Checklist

- [ ] Every animation explains a change, acknowledges an action, or directs attention.
- [ ] Nothing used 100 or more times a day animates.
- [ ] No keyboard-initiated action animates.
- [ ] Durations fall within the ranges in section 2 and use tokens.
- [ ] Entering and leaving elements ease out; nothing on the interface eases in.
- [ ] Nothing scales from zero; popovers open from their trigger.
- [ ] Gestures use springs and carry velocity.
- [ ] Every transition can be interrupted and reversed.
- [ ] Only transform and opacity animate.
- [ ] Reduced motion keeps fades and drops movement.
- [ ] Hover effects apply only where hover exists.
- [ ] The motion plan lists every animation in the code.

## Further reading

- [Emil Kowalski's writing on interface animation](https://emilkowal.ski/): the source of much of the practical guidance on frequency, duration, and easing restated here.
- [Designing Fluid Interfaces, Apple WWDC 2018](https://developer.apple.com/videos/play/wwdc2018/803/): interruptible, velocity-aware, gesture-driven motion.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): the accessibility requirements that motion must meet.

## Related files

- [interaction-feel.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/interaction-feel.md): feedback, sound, and haptics.
- [principles.md](principles.md): states, indicators, and accessibility.
- [08-refinement.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/08-refinement.md) and [09-design-verification.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/09-design-verification.md): where these standards are applied and checked.
