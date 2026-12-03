---
title: Design system
stage: 5
status: approved
owner: design-system-writer
last_synced: 1c0e4a2
---

# Design system

Purpose: the tokens, components, motion, and accessibility rules every page of the Larkspur Bakery site follows.

Source of the look: the design interview (D-13 to D-15 in the [decision log](../DECISIONS.md)). The look is taken from the shop itself: cream walls, terracotta floor tiles, and a hand-painted sign. Approved by the owner on 2026-10-12 (D-16).

## Principles

1. **Warm and calm.** Color and type carry the warmth. Nothing moves unless someone pressed it.
2. **Phone first.** Every token is chosen at 360 pixels wide first.
3. **Facts in text.** Hours, prices, and the address are always real text, never part of an image.
4. **One accent.** Terracotta marks what can be pressed. It is not used for decoration.

## Color

### Tokens

| Token | Value | Role |
|---|---|---|
| `--color-cream` | `#FBF5EC` | Page background |
| `--color-paper` | `#FFFDF9` | Raised surfaces: cards, the open navigation list |
| `--color-oat` | `#F1E6D6` | Quiet bands: the footer, the hours table header row |
| `--color-ink` | `#2B2320` | Body text and headings |
| `--color-ink-soft` | `#5E4E45` | Secondary text: captions, notes, table footnotes |
| `--color-terracotta` | `#9E4A2C` | Links and primary buttons |
| `--color-terracotta-dark` | `#7F3A21` | Hover and pressed state of the primary button |
| `--color-sage` | `#4F6550` | Menu tags (vegan, contains nuts), always with a text label |
| `--color-rule` | `#D9CBB8` | Hairlines between sections; decorative only |
| `--color-focus` | `#2B2320` | Focus ring |

### Contrast

All pairs were measured with the WCAG 2.2 relative luminance formula. Normal text needs 4.5:1.

| Text | Background | Ratio | Use |
|---|---|---|---|
| ink | cream | 14.20:1 | Body text |
| ink | paper | 15.15:1 | Text on cards |
| ink | oat | 12.49:1 | Footer text |
| ink-soft | cream | 7.31:1 | Captions |
| ink-soft | paper | 7.80:1 | Notes on cards |
| ink-soft | oat | 6.42:1 | Footer notes |
| terracotta | cream | 5.58:1 | Links in body text |
| terracotta | paper | 5.96:1 | Links on cards |
| terracotta | oat | 4.91:1 | Links in the footer |
| white | terracotta | 6.05:1 | Primary button label |
| white | terracotta-dark | 8.30:1 | Primary button label, hover and pressed |
| sage | cream | 5.85:1 | Menu tag text |
| cream | ink | 14.20:1 | Skip link when focused |

Lowest ratio: 4.91:1 (terracotta on oat). Every pair passes AA for normal text.

`--color-rule` (1.47:1 against cream) is used only for decorative lines. It never marks the edge of anything a visitor must find or press.

## Typography

Two self-hosted families, both under the SIL Open Font License. No request goes to a font service.

| Role | Family | Weight | Fallback |
|---|---|---|---|
| Headings | Fraunces | 600 | Georgia, serif |
| Body and interface | Source Sans 3 | 400 and 600 | system-ui, sans-serif |

### Scale

| Token | Phone (360) | Desktop (1280) | Line height | Use |
|---|---|---|---|---|
| `--text-display` | 34px | 52px | 1.1 | Bakery name on Home |
| `--text-h1` | 30px | 42px | 1.15 | Page titles |
| `--text-h2` | 24px | 30px | 1.2 | Section headings |
| `--text-h3` | 20px | 22px | 1.3 | Menu categories |
| `--text-lead` | 20px | 21px | 1.45 | The "today" line on Home |
| `--text-body` | 18px | 18px | 1.6 | Body text |
| `--text-small` | 15px | 15px | 1.5 | Captions, notes |

Body text on phones is 18 pixels, one step larger than the first draft, at the owner's request before approval (D-16).

Reading width is capped at 68 characters.

## Spacing

One scale, base 4 pixels. No value outside it.

| Token | Value |
|---|---|
| `--space-1` | 4px |
| `--space-2` | 8px |
| `--space-3` | 12px |
| `--space-4` | 16px |
| `--space-6` | 24px |
| `--space-8` | 32px |
| `--space-12` | 48px |
| `--space-16` | 64px |
| `--space-24` | 96px |

| Use | Phone | Desktop |
|---|---|---|
| Page side margin | 20px (`--space-4` plus `--space-1`) | Auto, content max 1120px |
| Card padding | `--space-6` | `--space-8` |
| Between sections | `--space-16` | `--space-24` |
| Between related items | `--space-2` to `--space-3` | Same |

## Shape and depth

| Token | Value | Use |
|---|---|---|
| `--radius-sm` | 6px | Tags |
| `--radius-md` | 10px | Buttons, cards |
| `--radius-lg` | 16px | Photographs |
| `--shadow-card` | `0 1px 2px rgb(43 35 32 / 0.08)` | Cards only |

Depth comes from the paper surface on the cream page, with one light shadow. No glass or blur effects.

## Components

The site uses nine components. All are written for this project; no component library is used.

| Component | Purpose | States |
|---|---|---|
| Header | Bakery name and page links | Default; navigation open (phones) |
| Navigation disclosure | Opens the page list on phones, without scripts | Closed, open, focus |
| Footer | Address, phone, compact hours, page links | Default |
| ButtonLink | The two button styles (primary terracotta, secondary outline) | Default, hover, focus, pressed |
| HoursTable | The week's hours, with today marked by a "Today" label | Default, today marked, no scripts (no mark) |
| ContactBlock | Address, directions link, phone link | Default; device cannot call (plain text number) |
| MenuSection and MenuItem | Category heading, items, prices, tags | Default; item with tags |
| PhotoFigure | Responsive photograph with caption | Loading (reserved space), loaded |
| TodayLine | Today's hours on Home | Open, closed, planned closure, no scripts |

Every interactive component has a visible focus state: a 2-pixel `--color-focus` outline with a 2-pixel offset.

Touch targets are at least 44 by 44 pixels.

## Motion

Four transitions exist. Nothing animates on page load or on scroll.

| What | Trigger | Duration | Easing | Reduced motion |
|---|---|---|---|---|
| Button background | Hover, press | 150ms | ease-out | Instant |
| Button press | Press | 100ms, scale to 0.98 | ease-out | No scale |
| Link underline | Hover | 150ms | ease-out | Instant |
| Navigation list | Open on phones | 180ms, fade and 4px slide | ease-out | Fade only, instant |

There is no sound and no haptic feedback (D-13).

## Imagery

- Only the bakery's own 12 photographs (D-15). No stock or generated images.
- Every photograph has alternative text that describes what is shown, not what it means.
- Photographs are served in three widths (480, 960, 1600 pixels) in a modern format with a fallback, with width and height set to prevent layout shift.

## Accessibility rules

- Meets WCAG 2.2 level AA (QR-2).
- Nothing is conveyed by color alone: today's hours carry a "Today" label; menu tags carry text.
- Headings follow order on every page, starting at `h1`.
- Pages work with scripts turned off (QR-7).
- `prefers-reduced-motion` removes movement and keeps only instant state changes.

## Never

- Text inside images
- Pop-ups, banners, or overlays of any kind
- Terracotta used for decoration rather than for something pressable
- Animation on page load or scroll
- Fonts or scripts from another domain, other than the analytics added in sprint 3
