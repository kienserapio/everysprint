# House design system

Use this starting point only when the project has no established design and the
user has supplied no visual direction. Follow the [source order](05-design-system.md#source-order).
A prompt describing only what to build qualifies. A project theme, approved brand
guide, supplied design file, or visual direction in the prompt takes precedence.

Take these rules into the design interview and document the chosen tokens,
components, and motion in the Stage 5 outputs. Record the source and any
approved changes in the decision log. Confirm the result with the user.

## Color and surfaces

| Role | Starting value | Use |
|---|---|---|
| Background | `#ffffff` | Page and solid reading surfaces |
| Foreground | `#1d1d1f` | Main text and focus ring |
| Muted surface | `#f5f5f5` | Secondary buttons and alternate sections |
| Hover fill | `#f0f0f0` | Quiet hover treatment |
| Secondary text | `#6e6e73` | Small labels and supporting copy on white. Check other surfaces. |
| Soft graphite | `#86868b` | Large text or icons only where the pairing passes contrast |
| Hairline | `#e3e3e3` | Decorative dividers. Use a stronger boundary when needed to identify a control. |

- Start with a light, monochrome palette. Use graphite for emphasis and let photos
  and brand marks carry color. Give statuses a visible label.
- Use light glass on cards and floating navigation, drawers, menus, and toasts.
  Start with a white gradient at 72% to 42% opacity, up to 16px of backdrop blur,
  a thin inner highlight, and a soft shadow. Use a solid fallback.
- Use dark glass on primary buttons. Start with a graphite gradient at 92% to 96%
  opacity and white text. Secondary buttons are solid and reading pages sit on
  solid white. Verify contrast against the final composited surface.
- Backgrounds are white or a restrained graphite dot field. Use 16% opacity on a
  28px grid, with a fade toward the bottom. Panel dots use a static 20px grid.
  Keep glass over a muted or dotted surface and avoid stacking blur layers.
- Use a translucent white scrim for overlays. Leave out dark scrims, blurred
  background blobs, gradient meshes, and colored glows.

## Type and layout

Use one family per project. Mona Sans is the default, with Inter and Geist as
alternatives. Avoid tabular numerals in Mona Sans. Use a fluid scale between
360 and 1280 CSS pixels, with `clamp()` where appropriate.

| Role | Size from 360 to 1280 | Weight | Tracking | Max width |
|---|---|---|---|---|
| Display | 34.8–58.9px | 400 | −0.085em | 16ch |
| H1 | 24.2–33.2px | 500 | −0.08em | 20ch |
| H2 | 20.2–24.9px | 500 | −0.07em | 28ch |
| H3 | 16.8–18.7px | 500 | −0.055em | — |
| Lead | 15.3–16.2px | 300 | −0.01em | 44ch, or 40ch under display |
| Body | 14px | 300 | −0.01em | 60ch |
| Small | 12px | 400 | Normal | — |

- Use display type at most once per page. Use 400 for Inter body and lead, and
  start body line height at 1.4. Labels, buttons, and table headers use 500
  with sentence case. Emphasize with weight and size.
- Use a 4px spacing base and the scale 4, 8, 12, 16, 24, 32, 48, 64, 96, and
  128px. Start with 24px card padding, 16px for compact cards, and 96–128px
  between desktop sections or 64px on phones.
- Use a container up to 1200px wide with 24px side padding, or 16px on phones.
  Use a 12-column desktop grid and 4 columns on phones. Keep a desktop text
  block to 5–7 columns and long reading pages to about 680px.
- Align text and adjacent visuals to a shared left edge. Keep supporting
  text narrower than its heading and left-align longer paragraphs. Use 8–12px
  between a heading and its copy, and 32–48px before the next heading.

## Components and content

- Use pill buttons and tags, 10px corners on small controls, 12px on cards,
  and 20–24px on large panels. Restyle library components and raw HTML to
  the project's tokens.
- Use Phosphor icons at 16, 20, or 24px. Keep icons consistent in a row, use
  regular for resting states and filled for active states, and include them
  where they add meaning. Give images dimensions to reserve space.
- Put a thumbnail, icon tile, or small monochrome chart on the left of
  static and metric cards. Keep the value or title and its label together.
- Place tables in a light-glass card with horizontal and vertical rules.
  Use medium weight for column headers and row labels. At 360px, tighten
  the layout or stack rows if needed to fit.
- Style listboxes and controls to suit the system. On a custom listbox, support
  arrow keys, Home, End, Enter, Escape, and typeahead. Use frosted tracks and
  a glass lens thumb for switches and sliders.
- If the layout calls for a dock, use a floating light-glass pill, a sliding
  lens for the current item, and dark tooltips. Pointer magnification is
  optional on hover-capable devices. Keep touch targets stable.
- Lead with the point. Use short blocks, action verbs on buttons, and error
  text that says what happened and what to do. Show numbers with a label.
  Show status with a dot and a word, and make progress and current location
  visible. Use tables for comparisons, diagrams for flows, and charts for trends.

## Motion and accessibility

- Favor tactile, lightly springy feedback where it helps. Start with a soft
  spring at 2% overshoot for hover or reveal, a snappy spring at 5% for
  occasional popovers, and a bouncy spring at 13% for switches or checks.
  Use fast press feedback around 140ms, then spring back on release. Use an
  ease-out exit around 180ms. Keep frequent actions immediate.
- Use transform and opacity for movement and fades. A rare entry or reveal
  can rise up to 28px with a short stagger. Declare hover transitions on the
  resting state so they work in both directions. Keep the [motion standards](motion.md)
  for frequency, performance, and keyboard interactions.
- Use native scrolling in apps, dashboards, docs, and galleries. Smooth
  scrolling with Lenis is an option for landing pages. Suspend it for
  overlays and when reduced motion is requested.
- Honor reduced motion. Remove bounces, travel, and dot drift, with a simple
  fade when it helps. Avoid animating glass over constantly moving content.
- Specify default, hover, focus, pressed, disabled, loading, empty, error,
  and success states. Check WCAG 2.2 AA contrast, visible keyboard focus,
  accessible labels, and at least 44px touch targets for the fallback.
  Verify the key screens at 360, 768, and 1280px before approval.
