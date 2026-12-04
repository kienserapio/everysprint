# Libraries

A neutral catalog of interface libraries, grouped by need. It is a starting point for [step 6](06-component-and-library-selection.md), not a list of requirements.

## Rules that apply to every library

1. **Every library is restyled to the project's tokens.** No library ships its default colors, typefaces, spacing, radius, shadows, or motion. The component inventory records how each one is restyled.
2. **Check install steps against current documentation.** Package names, commands, and APIs change. Verify each library against its own docs at the time of use, and record the date in the inventory.
3. **Choose by need.** A library is added because the UX spec needs a component, never because the library is appealing.
4. **Prefer what the project already has.** In an existing codebase, reuse before adding.
5. **Check the license and maintenance status** before adding a dependency. Some catalogs include paid components; licenses vary and can change.
6. **One library per need.** Two libraries for the same job is a defect.

Most libraries in this catalog target React or React Native. For other stacks, use the "need" columns and look for the equivalent in that ecosystem.

Inclusion here is not an endorsement, and omission is not a criticism. Links were confirmed reachable on 2026-12-03.

## Base components

The foundation: buttons, inputs, dialogs, menus, and the accessible behavior under them.

| Library | Link | Use for |
|---|---|---|
| shadcn/ui | [ui.shadcn.com](https://ui.shadcn.com) | Components copied into the project as source files, so the project owns and restyles them |
| Radix | [radix-ui.com](https://www.radix-ui.com) | Unstyled, accessible primitives for behavior such as focus management and keyboard handling |
| 21st.dev | [21st.dev](https://21st.dev) | A directory for finding community components |
| Kibo UI | [kibo-ui.com](https://www.kibo-ui.com) | Larger composed components built on the shadcn/ui approach |
| Cult UI | [cult-ui.com](https://www.cult-ui.com) | Additional shadcn/ui-style components |

## Animated components

Ready-made components with motion built in. Check each against the frequency rule in [motion.md](motion.md) before using it.

| Library | Link | Use for |
|---|---|---|
| React Bits | [reactbits.dev](https://reactbits.dev) | Animated text, backgrounds, and components |
| Magic UI | [magicui.design](https://magicui.design) | Animated components and sections, often for marketing pages |
| Aceternity UI | [ui.aceternity.com](https://ui.aceternity.com) | Expressive effects, best used sparingly |
| Motion Primitives | [motion-primitives.com](https://motion-primitives.com) | Small motion building blocks |
| Animate UI | [animate-ui.com](https://animate-ui.com) | Animated versions of common components |

Animated components suit rare, first-impression surfaces. They seldom belong in a tool used all day.

## AI interface

| Library | Link | Use for |
|---|---|---|
| prompt-kit | [prompt-kit.com](https://www.prompt-kit.com) | Chat input, message lists, and streaming text for model-backed interfaces |

## Motion and 3D

| Library | Link | Use for |
|---|---|---|
| Motion | [motion.dev](https://motion.dev) | Component animation, springs, gestures, and layout transitions |
| Lenis | [lenis.darkroom.engineering](https://lenis.darkroom.engineering) | Smooth scrolling |
| GSAP | [gsap.com](https://gsap.com) | Timelines and scroll-driven sequences |
| Three.js | [threejs.org](https://threejs.org) | 3D scenes in the browser |
| React Native Reanimated | [docs.swmansion.com/react-native-reanimated](https://docs.swmansion.com/react-native-reanimated/) | Animation and gestures on mobile |
| Lottie | [airbnb.io/lottie](https://airbnb.io/lottie/) | Playing exported vector animations |
| Rive | [rive.app](https://rive.app) | Interactive, state-driven vector animation |

Notes:

- Platform features come first. CSS transitions and the platform's own animation APIs cover most interface motion with no dependency.
- Smooth scrolling changes a native behavior. Confirm that it respects reduced motion and keyboard scrolling before adopting it.
- For illustrated or character animation, a vector animation format generally scales and performs better than an animated image file.

## Icons

Open icon sets, listed neutrally.

| Set | Link |
|---|---|
| Phosphor | [phosphoricons.com](https://phosphoricons.com) |
| Heroicons | [heroicons.com](https://heroicons.com) |
| Tabler Icons | [tabler.io/icons](https://tabler.io/icons) |

Rules for icons:

- **Pick one set per project and never mix.** Sets differ in stroke, proportion, and corner style; mixing them is visible.
- If a component library installs a different set, replace its icons with the project's set.
- Use one weight or style by default, and define when a second (for example, a filled variant for the active state) applies.
- Use a small, fixed set of sizes. Icons in one row share a size.
- An icon appears only when it adds meaning. An icon-only control has an accessible name.

The chosen set is recorded in the Iconography section of `docs/05-design/design-system.md`.

## Component-need table

A typical mapping from need to component to source. "Typical" means commonly used for that need in the React ecosystem; the project may choose differently.

| Need | Typical component | Typical source |
|---|---|---|
| Button, input, select, checkbox, switch, slider | Base primitives | shadcn/ui on Radix |
| Form with validation | Form | [React Hook Form](https://react-hook-form.com) with a schema library such as [Zod](https://zod.dev) |
| Confirmation | Alert dialog | shadcn/ui on Radix |
| Side panel, record detail | Sheet | shadcn/ui on Radix |
| Bottom sheet on phones | Drawer | [Vaul](https://vaul.emilkowal.ski) |
| Toast | Toast | [Sonner](https://sonner.emilkowal.ski) |
| Command palette, quick search | Command menu | [cmdk](https://cmdk.paco.me) |
| Dropdown, context menu, popover, tooltip | Base primitives | shadcn/ui on Radix |
| Tabs, accordion, collapsible | Base primitives | shadcn/ui on Radix |
| Data table with sorting and filtering | Table | [TanStack Table](https://tanstack.com/table) |
| Date picker | Calendar | [react-day-picker](https://daypicker.dev) |
| One-time code input | Code input | [input-otp](https://input-otp.rodz.dev) |
| Carousel | Carousel | [Embla](https://www.embla-carousel.com) |
| Charts | Chart | [Recharts](https://recharts.org) |
| Drag and drop, sortable lists | Sortable | [dnd-kit](https://dndkit.com) |
| Rich text editor | Editor | [Tiptap](https://tiptap.dev) |
| Resizable panels | Panel group | [react-resizable-panels](https://github.com/bvaughn/react-resizable-panels) |
| Kanban board, timeline | Composed block | Kibo UI |
| Chat input, message list, streaming text | Chat components | prompt-kit |
| Smooth scrolling | Scroll wrapper | Lenis |
| Component animation, gestures | Animation primitives | Motion (web), React Native Reanimated (mobile) |
| Illustrated or character animation | Animation player | Lottie or Rive |
| Icons | Icon components | One open icon set |

## Overlay conventions

Whatever the source, keep overlay choices consistent across the product:

| Task | Typical overlay |
|---|---|
| Confirming a decision | Centered dialog |
| Viewing or editing a record beside its list | Side sheet on wide screens |
| The same task on a phone | Bottom sheet |
| Brief, non-blocking confirmation | Toast |
| A short list of choices | Dropdown or popover anchored to its trigger |

## How to record a choice

Each chosen library becomes one or more rows in `docs/05-design/component-inventory.md`:

```markdown
| Need | Component | Source | Restyled to tokens by | States covered | Used on |
|---|---|---|---|---|---|
| Toast | Toast | <library> | <which tokens replace its defaults> | Default, success, error | Global |
```

And one entry in that file's dependencies list:

```markdown
- <library>: <license>; docs <link>; install steps checked <date>
```

## Related files

- [06-component-and-library-selection.md](06-component-and-library-selection.md): the selection procedure and gate.
- [05-design-system.md](05-design-system.md): the tokens every library is restyled to.
- [motion.md](motion.md) and [interaction-feel.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/interaction-feel.md): standards for anything that moves.
