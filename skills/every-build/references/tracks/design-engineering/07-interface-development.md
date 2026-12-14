# Step 7: Interface development

Build the interface from the design system and the inventory, in layers, one section at a time, with evidence at three widths.

## Purpose

Interfaces go wrong when everything is built at once: structure, styling, animation, and polish land in one pass and nothing is checked on the way.

This step builds each section in a fixed order of layers and checks it before the next section starts. The output is a working interface that matches the references and uses only tokens.

## Runs in

[Stage 6: Agentic Development](../../stages/06-agentic-development.md), inside each sprint that contains interface tasks.

## Inputs

- The current sprint file in `docs/04-planning/sprints/`.
- `docs/05-design/ux-spec.md`: screen entries, hierarchy, states, width notes.
- `docs/05-design/design-system.md`: tokens and state rules.
- `docs/05-design/component-inventory.md`: which component serves each need.
- `docs/05-design/motion-plan.md`.
- `docs/05-design/references/`, including the "never" list.
- [principles.md](principles.md), [motion.md](motion.md), [interaction-feel.md](interaction-feel.md).

## Recommended skills

Load if installed. The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| shadcn | [shadcn/ui](https://github.com/shadcn-ui/ui) | Correct use and composition of shadcn/ui components |
| emil-design-eng | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Component polish and animation decisions |
| better-ui | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | Detail work: nested radius, optical alignment, hit areas |
| apple-design | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Gesture, spring, and depth foundations |
| mobile-native | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Phone behavior for web interfaces: taps, viewport height, safe areas |
| vercel-react-best-practices | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | React and Next.js performance patterns |
| vercel-react-native-skills | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | React Native and Expo patterns |

## The five layers

Each section is built in this order. A layer is finished before the next begins.

| Layer | What is built | Done when |
|---|---|---|
| 1. Structure | Semantic markup, content in hierarchy order, layout on the grid, spacing from the scale, real content | The section reads correctly with no interaction and no motion, at all three widths |
| 2. Interaction | Every control works: pointer, touch, and keyboard; focus order; forms validate; data loads and saves | Every flow step for this section can be completed by keyboard alone |
| 3. Feel | Transitions and press response from the motion plan, using motion tokens only | Movement follows [motion.md](motion.md) and nothing outside the plan animates |
| 4. Feedback | All nine states; status, progress, and location indicators; confirmations and errors | Every action produces a visible answer |
| 5. Restraint | Remove what does not serve the task: extra words, decorative icons, redundant borders, motion on frequent actions | Nothing can be removed without losing meaning |

Layers 1 and 2 decide whether the section works. Never start layer 3 while layer 2 is incomplete.

## Procedure

1. **Set up tokens first.** Before any screen, put the design system's tokens into the codebase as the single source: CSS custom properties, a theme file, or the platform equivalent. Theme every library in the inventory so no default color or typeface remains.

2. **Split the screen into sections.** A section is a part that can be judged alone: a header, a form, a table, a card grid. List the sections for the task in the sprint log.

3. **Build one section at a time.** Take the first section through layers 1 to 5. Do not start a second section in parallel within the same screen.

4. **Use the inventory.** Take each component from the source named in the inventory. If a need is missing, stop, add the row, and note it in the sprint log. Never add an unlisted library silently.

5. **Use tokens only.** No raw color, size, spacing, radius, shadow, duration, or easing value appears in component code. If a value is missing, propose a token; do not hard-code it.

6. **Use real content.** Use realistic text and data, including the longest plausible values. Placeholder text hides overflow and wrapping problems.

7. **Build every state.** For each component in the section, build default, hover, focus, pressed, disabled, loading, empty, error, and success. Provide a way to view each state, such as a story, a test route, or a state toggle.

8. **Take screenshots at 360, 768, and 1280.** Capture the section at each width after layer 1 and again after layer 5. Save them under `docs/07-verification/screenshots/` with names that include sprint, screen, section, and width.

9. **Compare.** Put each screenshot next to its reference and the UX spec entry. Check hierarchy, spacing, alignment, and the "never" list. Fix differences before moving on.

10. **Check by keyboard and with reduced motion.** Tab through the section. Confirm a visible focus indicator and a logical order. Turn on the system's reduced motion setting and confirm the section still communicates.

11. **Record deviations.** If the build must differ from the UX spec or the design system, do not change those documents. Record the deviation and the reason in the sprint log and ask the user.

12. **Assemble the screen.** When all sections pass, review the whole screen at the three widths for one primary action, consistent spacing between sections, and no layout shift on load.

## Screenshot naming

```text
docs/07-verification/screenshots/
  sprint-02-orders-table-360.png
  sprint-02-orders-table-768.png
  sprint-02-orders-table-1280.png
  sprint-02-orders-table-empty-360.png
```

## Outputs

| File path in project | Contents |
|---|---|
| Source code | The working interface, built from tokens and inventory components, with all states |
| `docs/07-verification/screenshots/` | Screenshots of each section at 360, 768, and 1280, including key states |
| `docs/06-development/sprint-logs/sprint-NN.md` | Sections built, deviations and reasons, inventory rows added, tokens proposed |
| `docs/05-design/component-inventory.md` | New rows for any need discovered during the build |

The design system is not edited in this step. Proposed tokens go to the user for approval.

## Gate checklist

- [ ] Tokens exist in code as a single source, and every library is themed to them.
- [ ] Each section was built in layer order, one section at a time.
- [ ] No raw color, size, spacing, radius, shadow, or motion value appears in component code.
- [ ] Every component shows all nine states, or the inventory says why one does not apply.
- [ ] Screenshots exist at 360, 768, and 1280 for every section.
- [ ] Each section matches its reference and its UX spec entry, and breaks nothing on the "never" list.
- [ ] Every flow can be completed by keyboard, with a visible focus indicator.
- [ ] No text is cut off, and nothing shifts when content loads.
- [ ] Each screen has one primary action.
- [ ] Typecheck, lint, and tests pass, and the app runs.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| The whole screen built in one pass | No per-section screenshots | Rebuild the record section by section and check each |
| Animation added before interaction works | Motion exists while keyboard flow fails | Finish layer 2 first |
| Hard-coded values | A search of component code finds raw color or pixel values | Replace with tokens |
| Only the default state built | No loading, empty, or error view exists | Complete procedure step 7 |
| Checked at one width | Screenshots exist only at 1280 | Capture and fix 360 and 768 |
| Library defaults visible | A component's colors or type differ from the system | Theme the library |
| Unlisted library added | A dependency is absent from the inventory | Add the row, or remove the dependency |
| Design documents edited to match the code | The design system changed without an approval entry | Revert and ask the user |
| Placeholder content | Overflow appears with real data | Use realistic, long values |
