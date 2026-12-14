# Stress checks

How to prove an interface holds up when the data, the connection, the timing, or the input is not ideal. Used in step 8 to find and fix, and in step 9 to find and report.

## The design system wins

These checks test behavior. They never choose a look.

When a skill or prompt on this page suggests a color, size, duration, easing curve, or font feature that differs from the design system, use the design system. The source order is in [README.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/README.md#design-system-source-order).

If a check can only pass with a new value, write the proposal down and ask the user. Do not add the value.

## Scope

Test the screens and flows the sprint changed, plus any shared component it touched. Run the checks on the whole product only when the task is a product-wide polish pass.

## The four checks

| Check | Question it answers | Skill that helps |
|---|---|---|
| Worst-case data | Does the layout survive real names, long words, zero items, and missing fields? | break-ui |
| Stable layout | Does anything move that the user did not move? | fix-layout-shift |
| Interruptible motion | Can every transition be reversed halfway? | interrupt-ui |
| Keyboard only | Can every task be finished without a pointer? | none; use the prompt below |

### Worst-case data

- Feed each data-driven component long and one-letter names, unbroken strings, non-Latin text, zero, one, and many items, and missing fields.
- Use values a real person could enter, on reserved domains such as `example.com`.
- Keep the fixture in development builds only. It never ships to production.

### Stable layout

- Load each screen in scope with the cache off and the connection slowed, at 360, 768, and 1280 pixels wide.
- Then use it: save, filter, expand, and trigger an error. Watch for controls that move when a slow response arrives.
- Record what moves, then look for the element that changed size, not the one that was pushed.
- Reserve the final size before the content arrives. Delaying or hiding the content is not a fix.
- For numbers that change, reserve the width of the longest value, or use fixed-width digits if the typeface and the design system allow them.

### Interruptible motion

- Trigger each transition, then trigger its opposite before it ends.
- It must continue from where it is. It must not jump, restart, ignore the input, or block the page.

### Keyboard only

- Put the pointer away and complete each flow in scope from start to finish, including its overlays and error states.
- Use an isolated environment or mocked effects for anything that sends, pays, invites, or deletes. Test data sent through a live service can still cause a real effect. Never trigger one to prove a check.
- If an action cannot be tested safely, stop before it and record it as not checked.
- Focus is always visible, follows a logical order, is never trapped, and returns to the trigger when an overlay closes.

## Recommended skills

Load if installed, except `learn-taste`, which only the user starts. The checks above are complete without them. All five come from [emilkowalski/skills](https://github.com/emilkowalski/skills) (MIT, checked on 2026-12-14).

| Skill | Step | What it adds |
|---|---|---|
| mobile-native | [7](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/07-interface-development.md) | Fixes for how a web interface behaves on a phone |
| break-ui | [8](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/08-refinement.md), [9](09-design-verification.md) | A catalog of worst-case values and a way to switch to them |
| fix-layout-shift | [8](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/08-refinement.md), [9](09-design-verification.md) | A script that records each shift and the element behind it |
| interrupt-ui | [8](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/08-refinement.md), [9](09-design-verification.md) | A method for testing each animation halfway |
| learn-taste | [5](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/05-design-system.md) | Turns repeated corrections into proposed design rules |

`learn-taste` is started by the user, not by an agent. Its proposals enter the design system only after the user approves them.

In step 9 the reviewer uses these skills to report. Any part of a skill that edits code is skipped.

## Prompts

Written for this track, from ideas collected at [aiforui.dev/prompts](https://aiforui.dev/prompts) (checked on 2026-12-14). The scope and safety rules above apply to all of them.

| Prompt | Step | Text |
|---|---|---|
| Make it verifiable | 7 | Before building, list how this change will be proven: the route, the action, and the visible result for each check. |
| Skeletons match the interface | 7, 8 | Measure the loaded interface in each state at 360, 768, and 1280. Size every skeleton from those measurements and report the remaining difference. |
| Keyboard fix | 8 | Complete the flows in scope without a pointer, with every real effect mocked. Note where focus goes missing or cannot leave, then correct the markup with native controls and labels. |
| Keyboard review | 9 | Complete the flows in scope without a pointer, with every real effect mocked. Change nothing. For each problem, give the steps to reproduce it, the evidence, and a suggested remedy. |
| Polish pass | 8 | Use each screen in scope at 360, 768, and 1280, with touch and a slow connection. Fix what is broken with existing tokens, with a screenshot before and after. |
| Cut the extra words | 8 | Remove text that repeats what the screen already shows. Keep labels, errors, and text that assistive technology needs. |
| Hidden states | 7, 8 | Find components that track one process with several flags. List the real states and the impossible ones, then propose one explicit state. |
| Smaller first load | 8 | Measure the production build. Defer what the first screen does not need, reserve its space, and compare before and after. |
| Faster fonts | 8 | Measure the font files. Load only the characters and weights in use, keep accented names working, and show that the text looks the same. |

Step 9 uses only the prompts marked 9. The others ask for changes.

Avoid prompts that ask for a fixed share of the interface to be deleted, or for a new visual scale. They produce large changes that nobody can review, and they bypass the design system.

## Evidence

Record for each check: the screen, the width, what was done, what was seen, and a screenshot or recording. State which checks were not run and why.
