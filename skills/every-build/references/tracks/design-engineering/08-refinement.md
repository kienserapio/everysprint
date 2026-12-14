# Step 8: Refinement

Take a working interface and make it specific and responsive: remove what looks generic, add feedback where it helps, then prove it holds up.

## Purpose

An interface that passes step 7 works. It may still look like every other generated interface, or feel flat when used.

This step has three paths. Path A removes the generic, machine-generated look. Path B adds interaction feel. Path C stress-tests the result. Run A, B, or both, then always run C on the screens and flows this sprint changed. When both run, path A goes first, because there is no value in polishing something that will be removed.

## Runs in

[Stage 6: Agentic Development](../../stages/06-agentic-development.md), after [step 7](07-interface-development.md) for the same sprint.

## Inputs

- The working interface from step 7 and its screenshots.
- `docs/05-design/design-system.md` and `docs/05-design/motion-plan.md`.
- `docs/05-design/references/`, including the "never" list.
- `docs/02-requirements/personas.md`, for frequency of use.
- [principles.md](principles.md), [motion.md](motion.md), [interaction-feel.md](interaction-feel.md), [stress-checks.md](stress-checks.md).

## Recommended skills

Load if installed. The procedure below is complete without them.

| Skill | Publisher | Path | What it adds |
|---|---|---|---|
| unslop-ui | [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) | A | Detects and removes generic generated-interface patterns |
| better-ui | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | A | Detail fixes: nested radius, optical alignment, surface depth |
| copywriting | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | A | Replaces filler copy on marketing pages |
| find-animation-opportunities | [emilkowalski/skills](https://github.com/emilkowalski/skills) | B | Finds where motion would help |
| improve-animations | [emilkowalski/skills](https://github.com/emilkowalski/skills) | B | Improves existing motion |
| apple-design | [emilkowalski/skills](https://github.com/emilkowalski/skills) | B | Springs, gestures, and interruptible transitions |
| emil-design-eng | [emilkowalski/skills](https://github.com/emilkowalski/skills) | B | Animation decisions and component polish |
| break-ui | [emilkowalski/skills](https://github.com/emilkowalski/skills) | C | Worst-case data for each component |
| fix-layout-shift | [emilkowalski/skills](https://github.com/emilkowalski/skills) | C | Finds what moves on load and why |
| interrupt-ui | [emilkowalski/skills](https://github.com/emilkowalski/skills) | C | Tests each animation halfway |

The design system wins over any value a skill suggests.

## Choosing a path

| Situation | Path |
|---|---|
| The interface looks like a template, or the user says it looks generated | A |
| The interface looks right but feels flat or unresponsive | B |
| A marketing or first-impression surface | A, then B |
| A dense tool used all day | A; path B limited to press and state feedback |

## Path A: remove the generic generated look

Go through every screen and look for each symptom. Fix each one found.

| Symptom | What it looks like | Fix |
|---|---|---|
| Filler copy | Headlines that could sit on any product; subheadings that restate the heading; vague claims | Replace with a specific statement, or delete |
| Labels that repeat the interface | A heading "Settings" above a tab already named "Settings" | Remove the repeat |
| Uneven spacing | Gaps that differ between similar items; values outside the scale | Snap every gap to the spacing scale |
| Default shadows | The same heavy shadow on every card, taken from a library | Use the elevation tokens; remove depth that carries no meaning |
| Decorative icons | An icon in front of every label or heading that adds no information | Keep only icons that carry meaning |
| Generic gradients | A background or text gradient that is not in the design system | Remove it, or replace with a color role |
| Inconsistent radius | Different corner sizes on similar elements; inner corners that do not nest | Use the radius tokens and the nested-corner rule |
| Everything in a card | Borders and boxes around content that needs none | Remove containers; group with spacing |
| Equal emphasis | Several buttons of the same weight; no clear primary action | Restore one primary action per screen |
| Centered everything | Long text and forms centered by default | Align to the grid as the references do |
| Emoji as icons | Emoji used as interface icons or bullets | Replace with the project icon set, or remove |
| Library defaults | Colors or type that belong to a component library | Theme to tokens |
| Unneeded badges and pills | Tags and "new" markers with no function | Remove |

Procedure for path A:

1. Open each screen at 1280, then 360. Note every symptom with its location.
2. Read every line of visible text aloud. Delete or rewrite any line that carries no information.
3. Check every spacing, radius, and shadow value against the tokens.
4. Check every screen against the "never" list.
5. Fix, then retake the screenshots.

## Path B: add interaction feel

The test for path B: every action feels acknowledged, continuous, physical, and complete. The full definitions are in [interaction-feel.md](interaction-feel.md).

Procedure for path B:

1. **List the actions.** For each screen, list what the user can do. Mark each with its frequency of use from the personas.

2. **Apply the frequency rule.** Anything used 100 or more times a day gets no animation. Tens of times a day: reduce. Occasional: standard. Rare: delight is allowed. Keyboard-initiated actions never animate. See [motion.md](motion.md).

3. **Add hover and press feedback.** Every pressable element answers a press at once. Hover feedback is added only on devices that have hover.

4. **Add success and error feedback.** A committed action is confirmed where the user is looking. An error says what happened and what to do next.

5. **Review entrances and exits.** Elements that appear and disappear do so from a sensible origin, with the tokens in the motion plan. Remove any entrance that delays the user.

6. **Consider sound and haptics.** Only on meaningful moments: success, error, commit, snap. Quiet by default, with a user control, and never the only feedback.

7. **Make motion interruptible.** A transition can be reversed mid-way and starts from its current position.

8. **Apply restraint.** Remove any effect that draws attention to itself and not to the result. If in doubt, remove it.

9. **Check reduced motion and performance.** Reduced motion keeps fades and drops movement. Motion animates transform and opacity only.

10. **Update the motion plan.** Every animation added or removed is reflected in `docs/05-design/motion-plan.md`.

## Path C: stress-test the result

The checks, their skills, and ready prompts are in [stress-checks.md](stress-checks.md).

Path C covers the screens and flows in the sprint, and any shared component it touched. It is not a gate on unrelated screens.

Procedure for path C:

1. **Worst-case data.** Feed each data-driven component in scope realistic extremes at 360, 768, and 1280.
2. **Stable layout.** Load each screen in scope slowly with the cache off, then use it while responses are slow. Fix the cause of anything that moves.
3. **Interruptible motion.** Reverse each transition in scope halfway.
4. **Keyboard only.** Finish each flow in scope without a pointer. Use an isolated environment or mocked effects for anything that sends, pays, invites, or deletes, and record what cannot be tested safely as not checked.
5. **Record the evidence.** Note each failure and its fix in the sprint log.

## Outputs

| File path in project | Contents |
|---|---|
| Source code | The refined interface |
| `docs/05-design/motion-plan.md` | Updated rows: element, frequency, token, and reduced-motion behavior |
| `docs/07-verification/screenshots/` | Retaken screenshots at 360, 768, and 1280 |
| `docs/06-development/sprint-logs/sprint-NN.md` | Which path ran, symptoms found and fixed, animations added and removed |

New token values are never invented here. If refinement needs one, propose it and ask the user.

## Gate checklist

- [ ] The path or paths run are recorded in the sprint log.
- [ ] Path A: no symptom from the table remains on any screen.
- [ ] Path A: every visible line of text carries information.
- [ ] Path B: every action is acknowledged, continuous, physical, and complete.
- [ ] Nothing animates that is used 100 or more times a day.
- [ ] No keyboard-initiated action animates.
- [ ] Sound and haptics, if present, are off or quiet by default, have a user control, and are never the only feedback.
- [ ] Reduced motion is respected, and motion uses transform and opacity only.
- [ ] Path C, for the screens and flows in scope: worst-case data breaks no layout at 360, 768, or 1280.
- [ ] Path C, in scope: nothing moves on load or after a slow response unless the user expects it.
- [ ] Path C, in scope: every transition reverses from its current position.
- [ ] Path C, in scope: every flow can be finished by keyboard alone.
- [ ] The motion plan matches the code.
- [ ] Typecheck, lint, and tests still pass.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Refinement added decoration | New gradients, icons, or effects appeared | Remove; path A only removes |
| Frequent actions animate | A list row, tab switch, or command used all day has a transition | Remove the animation |
| Motion without purpose | An effect cannot be tied to an action or a change of state | Remove it |
| Path B before path A | Polished elements later deleted | Run A first |
| A skill overrode the design system | A duration, size, or font feature changed with no approval | Restore the token; propose the change |
| Tested with tidy data only | Every name and list in the screenshots is short | Run path C with worst-case data |
| New values outside the tokens | Durations or shadows not in the design system | Use a token or propose one |
| Sound as the only signal | Muting hides that an action succeeded | Add visible feedback |
| The motion plan is stale | The code has animations the plan does not list | Update the plan |
| Hover effects on touch devices | Stuck hover styles after a tap | Limit hover styles to devices with hover |
