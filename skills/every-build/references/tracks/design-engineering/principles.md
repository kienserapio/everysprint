# Design principles

The rules every interface built with this track must meet. They are independent of any look: they apply whatever the project's colors, typefaces, and style are.

Steps 5 to 9 of the [track](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/README.md) refer to this file. [Step 9](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/09-design-verification.md) checks against it.

## How to use this file

- Each section states rules, then a short checklist.
- A rule is met with the project's own tokens. This file gives no color or typeface values.
- Where a rule comes from WCAG 2.2, the success criterion number is given. Source: [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## 1. Hierarchy

A screen answers one question: what should the user do or learn here?

- **One primary action per screen.** It is the most prominent control. Every other action is visibly secondary or tertiary.
- **Order follows importance.** What the user came for is first. The UX spec sets the order; the build keeps it.
- **Emphasis is scarce.** Use size, weight, and position to rank content. If everything is emphasized, nothing is.
- **Group by proximity.** Related items sit close together; unrelated items are separated by space before borders are considered.
- **Destructive actions are never primary by default.** They are labeled clearly and confirmed.

Checklist:

- [ ] Squint at the screen: one element stands out, and it is the primary action or the key content.
- [ ] There are at most three levels of emphasis among actions.
- [ ] Content order matches the UX spec.

## 2. Spacing

Spacing is the main tool for grouping and rhythm. It works only when it is consistent.

- **A single scale.** All spacing comes from one scale built on a base unit, defined in the design system. A common approach is a small base unit with steps that grow as they get larger.
- **No one-off values.** If a gap is not on the scale, it is wrong. A missing step is proposed as a token, not typed into a component.
- **Padding in every container.** Cards, panels, dialogs, table cells, and buttons all have inner padding. Text never touches an edge.
- **Related closer than unrelated.** The gap inside a group is smaller than the gap between groups, which is smaller than the gap between sections.
- **Same job, same gap.** Similar items in a list or grid have identical spacing.

Checklist:

- [ ] Every spacing value in the code maps to a spacing token.
- [ ] Every container has padding.
- [ ] Gaps grow in the order: within group, between groups, between sections.

## 3. Minimal words

Text is part of the interface, and every word costs attention.

- **No label that repeats the interface.** If a tab, icon, or heading already says it, the text does not say it again.
- **Bullets or single sentences.** Interface text is not paragraphs. Long explanations belong in documentation, linked from where they are needed.
- **No filler subheadings.** A subheading that restates its heading, or promises value in general terms, is removed.
- **Lead with the point.** The first words carry the meaning, because many users read only those.
- **One idea per block.** Two ideas are two blocks.

Checklist:

- [ ] Remove each line in turn: if nothing is lost, it stays removed.
- [ ] No heading and subheading say the same thing.
- [ ] No block of interface text runs past three lines.

## 4. Layout

- **Align to a grid.** The design system defines the grid and container widths. Elements start and end on it. Edges that look as if they should line up do line up.
- **No cut-off text.** Text wraps or truncates on purpose, with the full value available. It never overflows its container or hides behind another element.
- **No layout shift.** Space is reserved for images, data, and late-loading content, so nothing moves under the user's pointer. Images and media have set dimensions.
- **Reading width is limited.** Long text is held to a comfortable line length, set in the design system.
- **Consistent overlays.** The same kind of task uses the same kind of overlay throughout: for example, confirmations always in a centered dialog.
- **Nested corners nest.** An inner radius equals the outer radius minus the gap between the shapes.

Checklist:

- [ ] Test with the longest realistic content and the shortest.
- [ ] Reload on a slow connection: nothing jumps.
- [ ] Left edges of stacked blocks align.

## 5. The nine component states

Every interactive component defines all nine. If a state does not apply, the component inventory says why.

| State | What it must communicate |
|---|---|
| Default | What the element is and that it can be used |
| Hover | That the pointer is over something interactive (only on devices with hover) |
| Focus | Where the keyboard is; always visible |
| Pressed | That the press was received, at once |
| Disabled | That the element is unavailable, and ideally why |
| Loading | That work is in progress, without the layout moving |
| Empty | What belongs here and how to add the first item |
| Error | What went wrong and what to do next |
| Success | That the action worked, and what changed |

- States are distinct from one another. Focus is never the same as hover.
- States use tokens. No state introduces a new color or duration.
- Disabled text may be exempt from contrast rules, but must still be legible enough to be recognized.

## 6. Responsiveness

- **Designed at three widths: 360, 768, and 1280 pixels.** Each screen is checked at all three. Start with the width the main persona uses.
- **Layouts adapt; they do not shrink.** Columns stack, navigation collapses, tables switch to a form that fits. Content is not scaled down to fit.
- **Touch targets are at least 44 by 44 pixels.** This is the track's bar. It is stricter than the WCAG 2.2 AA minimum of 24 by 24 CSS pixels in criterion 2.5.8; see [Understanding Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
- **Targets have space between them.** Adjacent small targets cause mis-taps.
- **No horizontal page scroll.** Content reflows down to 320 pixels wide (criterion 1.4.10).
- **Input method varies.** Do not assume a pointer, hover, or a hardware keyboard.

Checklist:

- [ ] Screenshots exist at 360, 768, and 1280.
- [ ] Every control can be tapped with a thumb.
- [ ] Nothing depends on hover to be discovered.

## 7. Accessibility: WCAG 2.2 AA

Level AA is the minimum for every project. The gate fails on any item below.

| Rule | Requirement | Criterion |
|---|---|---|
| Text contrast | At least 4.5:1 against its background | 1.4.3 |
| Large text contrast | At least 3:1; large means at least 24px, or at least 18.66px bold | 1.4.3 |
| Interface parts | Borders of inputs, icons that carry meaning, state indicators, and focus rings have at least 3:1 against adjacent colors | 1.4.11 |
| Visible focus | Every interactive element shows a clear focus indicator, and it is not hidden behind other content | 2.4.7, 2.4.11 |
| Keyboard | Everything works by keyboard, in a logical order, with no trap | 2.1.1, 2.1.2, 2.4.3 |
| Labels | Every input has a real, programmatic label; a placeholder is not a label | 1.3.1, 3.3.2, 4.1.2 |
| Text alternatives | Meaningful images have a text alternative; decorative ones are hidden from assistive technology | 1.1.1 |
| Not by color alone | Status, errors, links, and chart series are also told apart by text, shape, or position | 1.4.1 |
| Errors | Errors are identified in text and suggest a fix | 3.3.1, 3.3.3 |
| Resize and reflow | Text can be zoomed to 200 percent; content reflows at 320 pixels wide | 1.4.4, 1.4.10 |
| Dragging | Any drag action has a single-pointer alternative | 2.5.7 |
| Moving content | Anything that moves on its own for more than five seconds can be paused, stopped, or hidden | 2.2.2 |

**Reduced motion.** The track requires that the user's reduced motion setting is respected. This goes beyond level AA: the closest criterion, 2.3.3, is level AAA. The rule is "gentler, not zero"; see [motion.md](motion.md).

Practical notes:

- Use native elements first: a real button, a real link, a real input. They bring keyboard and screen reader behavior with them.
- Manage focus in overlays: move it in on open, keep it inside, return it on close.
- Announce changes that happen away from the focus, such as a toast or a validation summary.
- Test by hand with a keyboard and at least one screen reader. Automated tools catch only some failures.

## 8. Indicators

The user always knows what state things are in, where they are, and how far along they are.

- **Status is a dot plus a word.** A colored dot alone fails the "not by color alone" rule. The word carries the meaning; the dot helps scanning.
- **Progress is always visible** in multi-step flows, as a bar or a step count ("Step 2 of 4").
- **Location is always visible.** The current page, tab, or section is marked in the navigation.
- **Skeletons for content.** When content is loading, show a skeleton that matches the final layout, so nothing shifts when it arrives.
- **Spinners for short actions.** A spinner suits a brief action on a single control, such as saving. It is not used for a whole page.
- **Empty states guide.** An empty state says what belongs there and offers the first action. It is not a blank area or only an illustration.
- **Feedback sits near the action.** A confirmation appears where the user is looking.

| Situation | Indicator |
|---|---|
| Page or list loading | Skeleton of the final layout |
| Button action in progress | Spinner or progress inside the button; the button keeps its size |
| Long task with known length | Progress bar with a value |
| Background task | Status dot plus word, updated when it changes |
| Nothing to show yet | Empty state with the first action |

## 9. Visualization

Choose the form by what the reader needs to see.

| What is being shown | Form |
|---|---|
| A comparison across items and attributes | Table |
| A flow, process, or relationship | Diagram |
| Change over time | Chart |
| A single key number | The number, large, with a label |

- **A visual replaces text.** If a chart is added, the paragraph that said the same thing is removed. A visual is never decoration.
- **Label directly.** Put labels on or next to the data where possible, so the reader does not look back and forth to a legend.
- **Series are told apart by more than color**: use labels, patterns, or position as well.
- **Charts have a text alternative**: a summary sentence or an accessible data table.
- **Tables align.** Numbers align right with consistent precision; text aligns left; headers match their columns.

## 10. Content rules

- **Buttons are verbs** that name the result: "Save changes", "Send invite". Avoid "OK" and "Submit" where a specific verb exists.
- **Errors say what happened and what to do next.** No codes without explanation, and no blame.
- **Numbers are shown as numbers**, with units, and formatted for the user's locale.
- **One term per thing.** If it is called a "project" on one screen, it is a "project" everywhere.
- **Casing is consistent.** The design system picks one convention for headings, buttons, and labels.
- **Emphasis by weight and size.** Avoid emphasis by color alone or by decoration.
- **Confirmations are specific.** "Invoice sent to 3 people" tells more than "Success".
- **No placeholder text ships.** Sample text and sample data are removed before verification.
- **Links say where they go.** "View invoice" works out of context; "click here" does not.

Checklist:

- [ ] Every button label is a verb phrase.
- [ ] Every error message has a next step.
- [ ] A term search finds one name per concept.

## Related files

- [motion.md](motion.md): when and how things move.
- [interaction-feel.md](interaction-feel.md): feedback, sound, haptics, restraint.
- [libraries.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/libraries.md): components and libraries by need.
- [05-design-system.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/05-design-system.md): where the project's tokens are defined.
