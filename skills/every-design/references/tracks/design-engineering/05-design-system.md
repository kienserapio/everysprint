# Step 5: Design system

Write down every visual decision once, as named tokens and rules, so that the interface is built from a system and not from one-off choices.

## Purpose

A design system is the single source of truth for how the interface looks and moves. Builders read values from it; they never invent them.

This step produces `docs/05-design/design-system.md` and a first motion plan. Use the source order below to choose the project's starting values.

## Runs in

[Stage 5: Design Engineering](../../stages/05-design-engineering.md), after [step 4](04-visual-reference.md).

## Inputs

- The reference board in `docs/05-design/references/`, including the "never" list.
- The chosen direction in `docs/DECISIONS.md`.
- `docs/05-design/ux-spec.md` and `docs/02-requirements/personas.md`.
- The project's existing design system or design file, or the user's personal design system, if either exists.
- [principles.md](principles.md) and [motion.md](motion.md).

## Recommended skills

Load if installed, except `learn-taste`, which only the user starts. The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| ui-ux-pro-max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Catalogs of palettes, type pairings, and patterns to choose from |
| apple-design | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Foundations for depth, typography, and motion |
| emil-design-eng | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Guidance for motion tokens and component polish |
| learn-taste | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Proposes rules from the user's repeated corrections; the user starts it and approves each rule |

A skill may suggest options. It never overrides the source order below.

## Source order

Read the project files, decision log, and current prompt. Use the first applicable source and record it in `docs/DECISIONS.md`.

1. **Project design material or an explicit visual direction.** Use existing tokens, themes, components, brand guidance, supplied design files, or references the user selected as the direction. Treat visual choices in the prompt as design input even if there is no formal design system. Confirm gaps with the user before filling them. Untouched starter styles or a component library's defaults alone do not establish a project design direction.
2. **A personal design system supplied or requested for this project.** Read it and adapt the parts the project needs.
3. **No design direction supplied.** Start from the bundled [house design system](house-design-system.md). A prompt that describes only the product, features, or screens qualifies. Present the starting point in the interview and follow a different direction if the user chooses one.

Run the interview and approval gate with any source. An incomplete design source calls for resolving gaps with the user. The fallback applies only when the project and user leave the visual direction open.

## What a design system must define

Every category is required. A missing category is a gate failure.

| Category | Must define |
|---|---|
| Color roles | Named roles, not raw values in components: page background, raised surface, primary text, secondary text, border, primary action and its text, focus ring, and status roles (success, warning, error, information). Each role has a value per theme. |
| Type scale | Typeface or typefaces with fallbacks; a fixed set of sizes, each with a line height and weight; which role each size serves (display, headings, body, small); reading width. |
| Spacing scale | One scale built from a single base unit; rules for padding inside containers, gaps between related items, gaps between groups, and gaps between sections. |
| Radius | A small set of radius tokens and which elements use each; the rule for nested corners. |
| Depth and elevation | A small set of levels and how each is shown (border, shadow, or surface change); which elements sit on which level. |
| Motion tokens | Named durations and easing curves; which token each kind of element uses. See [motion.md](motion.md). |
| Layout | Container widths, grid, and the three checked widths: 360, 768, 1280. |
| Iconography | One icon set, its sizes, and when an icon is allowed. |
| Component states | How each of the nine states looks. See [principles.md](principles.md). |
| Content rules | Voice, casing, button wording, and error wording. |

## Procedure

1. **Apply the source order.** Stop and extract if source 1 or 2 exists. Otherwise continue with the interview.

2. **Run the interview.** One question at a time. Log answers in `docs/DECISIONS.md`.

3. **Define color roles.** Derive values from the reference board. Name each by role, never by hue, so a role can change value without renaming.

4. **Check contrast now.** Compute the contrast ratio for every text-on-surface pair and every interface part against its background. Record the results in a table. Fix any pair that fails before continuing. Thresholds are under "Contrast checks".

5. **Define the type scale.** Choose a small number of sizes. Give each a line height, a weight, and a role. Fewer sizes is better.

6. **Define the spacing scale.** Choose one base unit and list the allowed steps. State that no value outside the scale is permitted.

7. **Define radius and elevation.** Keep each to a handful of tokens. State the nested-corner rule: an inner radius equals the outer radius minus the gap between the two shapes.

8. **Define motion tokens and draft the motion plan.** Name durations and easings within the ranges in [motion.md](motion.md). In `motion-plan.md`, list each element that may animate, its frequency of use, and the token it uses.

9. **Describe the nine states.** State how default, hover, focus, pressed, disabled, loading, empty, error, and success are shown, using tokens only.

10. **Write the document.** Use the structure below. Express tokens as code the stack can consume, such as CSS custom properties.

11. **Preview on key screens.** Apply the tokens to two or three key screens from the UX spec, as a quick prototype or mockup, at 360 and 1280. Compare with the reference board.

12. **Get approval.** Show the document and the previews. The user approves, or asks for changes. Record the approval in `docs/DECISIONS.md`.

## Interview questions

Asked only when no existing system applies.

1. Light theme, dark theme, or both? Which is designed first?
2. Does the product have a brand color or logo that the system must include?
3. Looking at the reference board, which reference is closest for color? For typography? For density?
4. Should the interface feel compact or spacious for the main persona?
5. Are corners sharp, slightly rounded, or strongly rounded? Point to a reference.
6. How is depth shown: borders, shadows, or changes of surface? Point to a reference.
7. Is there a typeface you already own or prefer? Are there licensing limits?
8. How much motion is welcome: minimal, standard, or expressive in rare moments?
9. Is there anything on the "never" list that needs to be added now?

## Document structure

`docs/05-design/design-system.md` uses these headings in this order.

```markdown
---
last_synced: <commit>
---
# Design system

## Source            <which source in the order was used, with links>
## Principles        <three to six rules that settle disagreements>
## Color roles       <table: role, token, value per theme, use>
## Contrast results  <table: foreground, background, ratio, threshold, pass or fail>
## Typography        <typefaces, scale table, reading width>
## Spacing           <base unit, scale, usage rules>
## Radius            <tokens and where each applies>
## Elevation         <levels and how each is shown>
## Motion            <duration and easing tokens; link to motion-plan.md>
## Layout            <container, grid, checked widths>
## Iconography       <one set, sizes, usage rule>
## States            <how each of the nine states is shown>
## Content           <voice, casing, buttons, errors>
## Never             <carried over from the reference board>
```

Tokens are written as named values. The values shown here are placeholders:

```css
:root {
  --color-surface: <value>;
  --color-text: <value>;
  --space-1: <value>;
  --radius-control: <value>;
  --duration-fast: <value>;
  --ease-enter: <value>;
}
```

## Contrast checks

These are the WCAG 2.2 level AA thresholds. Source: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), success criteria 1.4.3 and 1.4.11.

| Pair | Minimum ratio |
|---|---|
| Body text on its background | 4.5:1 |
| Large text (at least 24px, or at least 18.66px bold) on its background | 3:1 |
| Interface parts and meaningful graphics against adjacent colors (borders of inputs, icons, focus ring) | 3:1 |

Check every theme. Check text on every surface it can appear on, including hover and disabled surfaces where the text must still be read. Placeholder text and secondary text are text and must pass.

## Outputs

| File path in project | Contents |
|---|---|
| `docs/05-design/design-system.md` | All token categories, the contrast results table, state rules, content rules, and the "never" list |
| `docs/05-design/motion-plan.md` | Elements that may animate, frequency of use, duration and easing token for each |
| `docs/DECISIONS.md` | Source used, interview answers, and the user's approval |

## Gate checklist

- [ ] The source order was applied and the source is recorded.
- [ ] Every category in "What a design system must define" is present.
- [ ] Colors are named by role, and every role has a value per theme.
- [ ] Every text and interface-part pair passes its WCAG 2.2 AA contrast threshold, with results recorded.
- [ ] Spacing uses one scale; no value outside it appears.
- [ ] Motion tokens fall within the ranges in [motion.md](motion.md).
- [ ] The system was previewed on key screens.
- [ ] The user approved the design system and the key screens.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| A look was invented while one existed | The source section names source 3 but a design file was supplied | Restart from the source order |
| Colors named by hue | Token names contain color words | Rename by role |
| Contrast checked by eye | No ratio values in the results table | Compute each ratio and record it |
| Secondary text fails contrast | The ratio is under 4.5:1 at body size | Change the value, or restrict the role to large text |
| Too many tokens | Several sizes or radii differ by one or two pixels | Merge until each token has a distinct use |
| Raw values in the document body | Rules quote numbers that are not tokens | Add a token or use an existing one |
| Approval skipped | No approval entry in `docs/DECISIONS.md` | Present the document and previews, and wait |
