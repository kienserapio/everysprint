# Step 9: Design verification

An independent reviewer checks the built interface against the UX spec, the design system, and the track's quality bars, and writes a report. It does not fix anything.

## Purpose

The agent that built a screen is the worst judge of it. It knows what was intended and reads that intention into the result.

This step gives the interface to a separate reviewer with fresh context. The reviewer sees only the documents and the running product, and reports what it finds with evidence.

## Runs in

[Stage 7: Independent Verification and Validation](../../stages/07-independent-verification-and-validation.md), once per sprint that changed the interface.

## Who performs it

The design-verifier subagent, or any separate agent session with fresh context.

- It has not seen the build conversation.
- It reads the project documents and uses the running product.
- It reports findings and never edits code or design documents.
- Fixes go back to stage 6. The reviewer then checks again.

If the tool in use cannot start a separate agent, open a new session with no history and give it only this file and the inputs below.

## Inputs

- The running application, or a preview build.
- `docs/05-design/ux-spec.md`, `design-system.md`, `component-inventory.md`, `motion-plan.md`, and `references/`.
- `docs/02-requirements/personas.md`.
- `docs/04-planning/sprints/sprint-NN.md`: the scope of this sprint.
- `docs/07-verification/screenshots/` from step 7.
- [principles.md](principles.md), [motion.md](motion.md), [interaction-feel.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/interaction-feel.md), [stress-checks.md](stress-checks.md).

The sprint log is deliberately not an input, except for its list of recorded deviations.

## Recommended skills

Load if installed. The checklists below are complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| web-design-guidelines | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | A broad interface guideline review of UI code |
| review-animations | [emilkowalski/skills](https://github.com/emilkowalski/skills) | A strict review of motion code |
| break-ui | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Worst-case data for checklists 3 and 4 |
| fix-layout-shift | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Measured layout shifts for checklist 4 |
| interrupt-ui | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Interruption tests for checklist 6 |
| audit-website | [squirrelscan/skills](https://github.com/squirrelscan/skills) | An automated site audit for websites |

Some of these skills also fix what they find. The reviewer uses them to report only.

## Procedure

1. **Read the documents first.** Read the UX spec, the design system, the inventory, and the motion plan before opening the product.
2. **List the screens in scope.** Take them from the sprint file.
3. **Walk every primary task.** Complete each persona's primary task in the product, as that persona, at 360 and at 1280. Note every hesitation and dead end.
4. **Run each checklist below** on every screen in scope. Record a result per item: pass, fail, or not applicable.
5. **Capture evidence.** Every failure has a screenshot or a short reproduction, with the width and the state.
6. **Assign severity.** Use the table under "Severity".
7. **Write the report.** Use the report format. State what was not checked and why.
8. **Hand back.** Blockers return to stage 6. After fixes, rerun the failed items and update the report.

## Checklist 1: usability heuristics

Based on Jakob Nielsen's ten usability heuristics; see the [Nielsen Norman Group article](https://www.nngroup.com/articles/ten-usability-heuristics/).

- [ ] **Visibility of status.** The interface shows what is happening: loading, saving, progress, and where the user is.
- [ ] **Match with the real world.** Words and order follow the user's language, not the system's.
- [ ] **User control.** Actions can be cancelled or undone; there is always a way back.
- [ ] **Consistency.** The same thing looks and behaves the same way everywhere, and follows platform conventions.
- [ ] **Error prevention.** Risky actions ask for confirmation; inputs are constrained before submission.
- [ ] **Recognition over recall.** Options are visible; the user is not asked to remember information from another screen.
- [ ] **Efficiency.** Frequent tasks are short; shortcuts exist where the persona would use them.
- [ ] **Minimal design.** Nothing on the screen competes with what the user came for.
- [ ] **Error recovery.** Error messages say what happened and what to do next, in plain words.
- [ ] **Help.** Where help is needed, it is found in context.

## Checklist 2: tokens, hierarchy, spacing, alignment

- [ ] Every color, type size, spacing, radius, shadow, duration, and easing value comes from a token.
- [ ] No library default color or typeface is visible.
- [ ] Each screen has one primary action, and it is the most prominent element.
- [ ] Content order matches the hierarchy in the UX spec.
- [ ] All spacing is on the scale; similar items have equal gaps.
- [ ] Every container has padding; no text touches an edge.
- [ ] Elements align to the grid; edges that should line up do.
- [ ] Radius is consistent, and nested corners follow the rule.
- [ ] One icon set is in use.
- [ ] Nothing on the "never" list appears.

## Checklist 3: states

For every interactive component in scope:

- [ ] Default, hover, focus, pressed, and disabled are present and distinct.
- [ ] Loading is shown, with a skeleton for content and a spinner only for short actions.
- [ ] Empty says what belongs there and offers the first action.
- [ ] Error says what happened and what to do next.
- [ ] Success confirms the result.

## Checklist 4: responsive

Checked at 360, 768, and 1280 pixels wide.

- [ ] No horizontal scrolling of the page at any width.
- [ ] No text is cut off or overlaps other content.
- [ ] The layout holds with worst-case data: long names, unbroken strings, missing fields, zero and many items.
- [ ] Touch targets are at least 44 by 44 pixels.
- [ ] Nothing shifts position when content loads or a slow response arrives after an action, tested on a slow connection with the cache off.
- [ ] Overlays, tables, and navigation adapt as the UX spec's width notes describe.

## Checklist 5: WCAG 2.2 AA

Source: [WCAG 2.2](https://www.w3.org/TR/WCAG22/). The detailed rules are in [principles.md](principles.md).

- [ ] Text contrast is at least 4.5:1; large text at least 3:1.
- [ ] Interface parts and meaningful graphics have at least 3:1 contrast.
- [ ] A focus indicator is visible on every interactive element and is not hidden by other content.
- [ ] Everything can be reached and operated by keyboard, in a logical order, with no trap.
- [ ] Every input has a real label; meaningful images have a text alternative.
- [ ] Nothing is conveyed by color alone.
- [ ] Reduced motion is respected.
- [ ] Content reflows at 320 pixels wide and survives 200 percent text zoom.
- [ ] Dragging actions have a single-pointer alternative.
- [ ] Headings, landmarks, and names are exposed to assistive technology.

Automated checkers find only part of these. Keyboard and screen reader checks are done by hand.

## Checklist 6: motion

Against [motion.md](motion.md) and `docs/05-design/motion-plan.md`.

- [ ] Nothing used 100 or more times a day animates; keyboard-initiated actions do not animate.
- [ ] Durations are within the ranges for their element type.
- [ ] Entering and leaving elements ease out; no interface element uses ease-in.
- [ ] Nothing scales from zero; popovers open from their trigger.
- [ ] Transitions can be interrupted and reversed.
- [ ] Only transform and opacity animate.
- [ ] Hover effects apply only where hover exists.
- [ ] Every animation in the code is listed in the motion plan.

## Severity

| Level | Meaning | Effect on the gate |
|---|---|---|
| Blocker | A task cannot be finished, a WCAG 2.2 AA failure, a missing error or loading state, a broken layout at a checked width | Must be fixed before the sprint closes |
| Major | Breaks a design system rule or a heuristic in a way users will notice | Fixed in this sprint, or accepted by the user in writing |
| Minor | A small inconsistency with no effect on the task | Logged; may be scheduled later |

## Report format

```markdown
# Sprint NN design QA

- **Reviewer:** design-verifier (fresh context)
- **Build reviewed:** <commit or preview URL>
- **Screens in scope:** <list>
- **Result:** <pass | fail>, <n> blockers, <n> major, <n> minor

## Task walkthroughs
| Persona | Primary task | 360 | 1280 | Notes |

## Findings
| ID | Severity | Screen | Checklist item | What was observed | Evidence | Status |

## Checklist results
<one table per checklist: item, pass / fail / not applicable>

## Not checked
<what was skipped and why>
```

## Outputs

| File path in project | Contents |
|---|---|
| `docs/07-verification/sprint-NN-design-qa.md` | The report: walkthroughs, findings with severity and evidence, checklist results, what was not checked |
| `docs/07-verification/screenshots/` | Evidence for each finding |
| `docs/07-verification/README.md` | Index entry and gate result |

## Gate checklist

- [ ] The review was done by a separate agent with fresh context.
- [ ] The reviewer changed no code and no design document.
- [ ] Every persona's primary task was walked at 360 and 1280.
- [ ] All six checklists were run on every screen in scope.
- [ ] Every failure has evidence and a severity.
- [ ] The report states what was not checked.
- [ ] Zero blockers are open.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| The builder reviewed its own work | The reviewer session contains the build history | Rerun with a fresh agent |
| The reviewer fixed issues | Code changes appear in the review session | Revert; report only |
| Findings without evidence | No screenshot or reproduction | Capture it, or withdraw the finding |
| Only the happy path was reviewed | No error or empty states in the results | Trigger each state and check it |
| Accessibility checked by tool only | No keyboard walkthrough recorded | Do the manual checks |
| One width checked | Results exist only for 1280 | Check 360 and 768 |
| Vague findings | "Spacing feels off" | Name the element, the token expected, and the value observed |
| Blockers waved through | The gate is marked passed with open blockers | Reopen; only the user can accept a major, never a blocker |
