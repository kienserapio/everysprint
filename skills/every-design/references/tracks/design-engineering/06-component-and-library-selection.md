# Step 6: Component and library selection

Decide, before building, which component answers each need in the UX spec, where it comes from, and how it is restyled to the project's tokens.

## Purpose

Without an inventory, each screen picks its own components. The result is three kinds of dialog, two toast libraries, and a default look that belongs to a library, not to the project.

This step produces a component inventory: one row per need, with a component, a source, and a restyle note.

## Runs in

[Stage 5: Design Engineering](../../stages/05-design-engineering.md), after [step 5](05-design-system.md) and before the stage 5 gate.

## Inputs

- `docs/05-design/ux-spec.md`: screens, flows, and states.
- `docs/05-design/design-system.md`: tokens and state rules.
- `docs/05-design/motion-plan.md`.
- `docs/03-architecture/tdd.md` and any ADRs that fix the framework and platform.
- [libraries.md](libraries.md): the catalog by need.

## Recommended skills

Load if installed. The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| shadcn | [shadcn/ui](https://github.com/shadcn-ui/ui) | Finding, adding, and composing shadcn/ui components correctly |
| vercel-react-best-practices | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | Performance considerations when choosing React libraries |
| vercel-react-native-skills | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | The same for React Native and Expo projects |

## Rules

1. **Every component has a source.** The source is a named library, a primitive the project already owns, or "custom" with a reason.
2. **Every library is restyled to the tokens.** A library's default colors and typefaces never ship. Its spacing, radius, shadows, and motion are replaced with the project's tokens too.
3. **One component per need.** Two components that do the same job are a defect.
4. **One icon set per project.** If a library installs a second set, its icons are replaced.
5. **Prefer what the project already has.** In an existing codebase, reuse existing components before adding a library.
6. **Prefer accessible primitives.** Keyboard handling, focus management, and screen reader behavior are hard to write. Choose sources that provide them.
7. **Check current documentation.** Install steps, package names, and APIs change. Verify each chosen library against its current docs before it is used.

## Procedure

1. **Extract the needs.** Read every screen entry in the UX spec. List each distinct interface need: button, text input, select, dialog, side sheet, toast, table, tabs, date picker, chart, and so on. Include the needs implied by states, such as skeletons and empty states.

2. **Audit what exists.** In an existing codebase, list the components already present and which needs they cover. Note any that ship default styling.

3. **Map each need to a component.** Use [libraries.md](libraries.md) as a starting catalog. Choose the simplest component that covers the need and its states.

4. **Choose the source.** Apply this order: a component the project already owns; the base component library chosen for the project; a specialist library for that need; custom. Confirm the source supports the project's framework and platform.

5. **Check each new dependency.** For every library to be added, record: license, whether it is maintained, its effect on bundle size where that matters, and whether it is accessible by keyboard. Reject one that fails on any point the project cares about.

6. **Write the restyle note.** For each row, state which tokens replace the library's defaults: color roles, type, spacing, radius, elevation, motion. If the library is themed through a configuration file, name the file.

7. **Mark states.** For each component, confirm all nine states can be shown. Where a state does not apply, write "not applicable" with a reason.

8. **Mark motion.** For each component that animates, point to its row in `motion-plan.md`. Add missing rows.

9. **Remove duplicates.** If two rows resolve to components that do the same job, keep one.

10. **Flag custom components.** Each custom component gets a short description and a reason no existing source fits. Custom work is scheduled in a sprint like any other task.

11. **Write the inventory and review it with the user.** Point out every new dependency. The user approves it as part of the stage 5 gate.

## Inventory format

`docs/05-design/component-inventory.md` holds one table. The rows below show the shape; the sources are examples.

```markdown
| Need | Component | Source | Restyled to tokens by | States covered | Used on |
|---|---|---|---|---|---|
| Confirm a destructive action | Alert dialog | <base library> | Surface, text, and border roles; radius token; modal motion tokens | All nine; empty not applicable (always has content) | Settings, Orders |
| Brief confirmation | Toast | <toast library> | Theme passed through its style props; no default colors | Default, success, error | Global |
| Reorder a list | Sortable list | <drag and drop library> | Custom item component built from project tokens | All nine | Board |
| Product mark animation | Custom | Custom: no library fits the brand asset | Built from tokens | Default, loading | Home |
```

Below the table, add a "Dependencies" list: each new library, its license, its documentation link, and the date its install steps were checked.

## Outputs

| File path in project | Contents |
|---|---|
| `docs/05-design/component-inventory.md` | The inventory table (need, component, source, restyle note, states, screens) and the dependencies list |
| `docs/05-design/motion-plan.md` | Rows added for any component that animates |
| `docs/05-design/README.md` | Updated index and the stage 5 gate result |
| `docs/DECISIONS.md` | Any library choice that had a real alternative, with the reason |

A significant library choice, such as the base component library, may also need an ADR. That is decided in stage 3.

## Gate checklist

- [ ] Every interface need in the UX spec has a row.
- [ ] Every row has a component and a source.
- [ ] Every row from a library has a restyle note that names tokens.
- [ ] No library ships its default colors or typefaces.
- [ ] No two rows do the same job.
- [ ] One icon set is named, and no second set remains.
- [ ] Every component can show all nine states, or says why a state does not apply.
- [ ] Every new dependency was checked against its current documentation, with the date recorded.
- [ ] The user approved the inventory.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Library defaults shipped | A screen shows colors or type that are not in the design system | Complete the restyle note and theme the library |
| Duplicate components | Two dialogs, toasts, or date pickers in the dependency list | Keep one and migrate |
| Mixed icon sets | More than one icon package installed | Replace the second set's icons |
| A need with no source | An empty source cell | Choose a source, or mark it custom with a reason |
| Outdated install steps | Setup fails or uses removed APIs | Check the current docs and record the date |
| An animated library chosen for decoration | A component with no need in the UX spec | Remove the row |
| Inaccessible custom component | No keyboard or focus behavior | Rebuild on an accessible primitive |
| Inventory written after the build | Rows describe what was installed, not what was needed | Rebuild the list from the UX spec |
