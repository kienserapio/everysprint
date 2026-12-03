---
title: UX specification
stage: 5
status: approved
owner: ux-writer
last_synced: 1c0e4a2
---

# UX specification

Purpose: what each of the five screens is for, what is on it, and how people move between them.

Look and feel is in the [design system](design-system.md). Requirements and stories are in the [PRD](../02-requirements/prd.md).

## Design principles for this product

1. **The answer comes first.** Each page opens with the fact its visitor came for. Story and atmosphere come after.
2. **Text, not pictures of text.** Hours, prices, and the address are always real text that can be read aloud, searched, zoomed, and copied.
3. **One tap to act.** Calling, getting directions, and starting an email are each one tap from where the need arises.
4. **Nothing to dismiss.** No pop-ups, banners, or overlays. The site sets no cookies, so it needs no notice about them.
5. **Quiet.** Warmth comes from color, type, and photographs, not from motion or effects.

## Site map

```text
Home                /
  Menu              /menu/
  Our story         /story/
  Visit             /visit/
  Custom orders     /custom-orders/
Not found           (any unknown address)
```

| Screen | Route | Primary action | Who uses it |
|---|---|---|---|
| Home | `/` | See today's hours | Nearby visitor |
| Menu | `/menu/` | Read what is sold and what it costs | Nearby visitor |
| Our story | `/story/` | Get a feel for the place | Both |
| Visit | `/visit/` | Get directions | Nearby visitor |
| Custom orders | `/custom-orders/` | Email a request | Celebration planner |
| Not found | Any unknown address | Get back to a real page | Anyone |

## Navigation

| Element | Contents | Small screens (under 768 pixels) | Large screens |
|---|---|---|---|
| Header | Bakery name (links to Home); Menu, Our story, Visit, Custom orders | Name on the left; a "Menu" disclosure button on the right opens the four links as a list below the header. The disclosure is labeled "Pages" for assistive technology, to avoid confusion with the food menu | Name on the left; four links in a row on the right |
| Footer | Address, tappable phone number, compact week's hours, the five page links | Stacked in one column | Three columns |

The header is not sticky. Pages are short, and a sticky header would take space from a small screen.

The current page's link is marked with `aria-current="page"` and an underline.

## User flows

### Check whether the bakery is open (US-1)

1. Visitor opens the home page -> the first screen shows "Open today 7:00 am to 3:00 pm" (or "Closed today. Open tomorrow from 7:00 am").
2. Visitor wants another day -> taps "All hours and directions" -> the Visit page shows the week with today marked.
3. If scripts are off: the home page line reads "See this week's hours" and links to the Visit page, which shows the full week.

### Find or call the bakery (US-2)

1. Visitor opens the home page -> the address is under the hours line.
2. Visitor taps "Get directions" -> their maps application opens with the address.
3. Or: visitor taps the phone number in the footer of any page -> their phone offers to call.
4. On a device that cannot call: the number is plain, selectable text.

### Send a custom-order inquiry (US-4, US-5)

1. Visitor opens Custom orders from the header -> the first screen states "We need five days' notice" and shows starting prices.
2. Visitor reads "What to tell us": date, servings, flavor, message, allergies.
3. Visitor taps "Email your request" -> their email application opens, addressed to the bakery, with those five headings in the body.
4. If no email application is set up: the email address and phone number are printed directly below the button.
5. If the date is less than five days away: a line under the notice says "Need it sooner? Call us, we can sometimes help", with the phone number.

## Screens

### Home

| Property | Value |
|---|---|
| Route | `/` |
| Primary action | See today's hours |
| Entry points | Search results, map listing, typed address |
| Stories | US-1, US-2 |

**Content, in order**

1. Heading: "Larkspur Bakery", with the line "Bread, pastries, and cakes baked every morning in Alder Hollow."
2. Today line: today's hours, in the largest body style. This is the reason most people came.
3. Address, one line, as text.
4. Two buttons: "See the menu" (primary), "Get directions" (secondary).
5. One photograph: the front counter in the morning.
6. Three short blocks linking onward: "On the menu" (three example items and a link), "Custom cakes" (the notice period and a link), "Our story" (two sentences and a link).

**States**

| State | When | What is shown |
|---|---|---|
| Open day | Today has hours | "Open today 7:00 am to 3:00 pm" |
| Closed day | Today is marked closed | "Closed today. Open tomorrow from 7:00 am" (or the next open day by name) |
| Planned closure | Today is in the closures list | "Closed today: [reason]. Open again [day]" |
| No scripts | Scripts are off or failed | "See this week's hours", linked to Visit |

**Responsive behavior**

| Width | Layout |
|---|---|
| 360 | One column. Items 1 to 4 fit in the first 640 pixels of height. Buttons are full width and stacked |
| 768 | One column, wider margins. Buttons side by side. Onward blocks in three columns |
| 1280 | Two columns for the top: text and buttons on the left, photograph on the right. Onward blocks in three columns |

### Menu

| Property | Value |
|---|---|
| Route | `/menu/` |
| Primary action | Read what is sold and what it costs |
| Entry points | Home button, header, search results |
| Stories | US-3 |

**Content, in order**

1. Heading: "Menu", with "Menu last updated [date]".
2. Allergen notice: "Everything is made in one kitchen that handles wheat, milk, eggs, and nuts. Please ask at the counter about allergies."
3. Category links: Bread, Pastries, Cakes and slices, Savory, Drinks.
4. Five category sections. Each has a heading, one photograph (four of the five categories), and its items.
5. Each item: name and price on one line, description beneath, tags after the description.
6. Closing line: "Some items sell out early. Call ahead if you are making a special trip," with the phone number.

**States**

| State | When | What is shown |
|---|---|---|
| Normal | Always | All categories and items |
| Empty category | A category has no items | The category and its link are not shown |

**Responsive behavior**

| Width | Layout |
|---|---|
| 360 | One column. Category links wrap onto two lines |
| 768 | One column of items at a comfortable reading width; category links on one line |
| 1280 | Items in two columns within each category; the photograph spans both |

### Our story

| Property | Value |
|---|---|
| Route | `/story/` |
| Primary action | Get a feel for the place |
| Entry points | Header, Home block |
| Stories | US-6 |

**Content, in order**

1. Heading: "Our story".
2. The owner's text, about 250 words, in four paragraphs.
3. Three photographs, one after each of the first three paragraphs: the oven, shaping loaves, the shop front.
4. Button: "Come and visit", linking to Visit.

No states beyond the default.

**Responsive behavior**

| Width | Layout |
|---|---|
| 360 | One column; photographs at full width |
| 768 and 1280 | Text in a centered column 34 rem wide; photographs slightly wider than the text |

### Visit

| Property | Value |
|---|---|
| Route | `/visit/` |
| Primary action | Get directions |
| Entry points | Home link, header, search results |
| Stories | US-1, US-2 |

**Content, in order**

1. Heading: "Visit".
2. Address as text, with the "Get directions" button (primary).
3. Hours table: seven rows, Monday first, with today marked by a "Today" label. Caption: "Opening hours".
4. Planned closures, if any, as a short list under the table.
5. Phone number, tappable.
6. "Getting here": three short lines on the nearest bus stop, street parking, and step-free access through the front door.
7. Two photographs: the shop front from the street, and the seating by the window.

**States**

| State | When | What is shown |
|---|---|---|
| Today marked | Scripts are running | "Today" label on the current row |
| No mark | Scripts are off or failed | All seven rows, none marked |
| No closures | The closures list is empty | The closures section is not shown |

**Responsive behavior**

| Width | Layout |
|---|---|
| 360 | One column: address and button, then hours, then the rest |
| 768 | Same order, wider |
| 1280 | Two columns: address, button, and "Getting here" on the left; hours on the right. Photographs below |

### Custom orders

| Property | Value |
|---|---|
| Route | `/custom-orders/` |
| Primary action | Email a request |
| Entry points | Header, Home block, search results |
| Stories | US-4, US-5 |

**Content, in order**

1. Heading: "Custom orders".
2. Notice line, emphasized: "We need five days' notice for custom cakes." Beneath it: "Need it sooner? Call us, we can sometimes help."
3. "What we make": one short paragraph and one photograph.
4. "Starting prices": a three-row table of servings and "from" prices.
5. "What to tell us": a five-item list (date needed, number of servings, flavor, message on the cake, allergies).
6. Buttons: "Email your request" (primary), "Call us" (secondary).
7. The email address and phone number as plain text.
8. One more photograph.

No states beyond the default.

**Responsive behavior**

| Width | Layout |
|---|---|
| 360 | One column. Items 1 and 2 fit in the first 640 pixels of height. Buttons full width, stacked |
| 768 | One column; buttons side by side |
| 1280 | Two columns from item 3: text on the left, photographs on the right |

### Not found

**Content, in order**

1. Heading: "We could not find that page".
2. One line: "It may have moved. Here is everything on the site:"
3. The five page links as a list.
4. The phone number.

## Content rules

| Topic | Rule | Example |
|---|---|---|
| Voice | Plain and friendly, as the staff speak at the counter. First person plural for the bakery | "We bake from 4 am." |
| Headings | Sentence case, no closing punctuation | "Getting here" |
| Button labels | Start with a verb; say what happens | "Get directions", not "Directions" |
| Times | 12-hour with "am" and "pm" in lowercase; a range uses "to" | "7:00 am to 3:00 pm" |
| Days | Full names | "Tuesday" |
| Prices | Currency symbol and two decimals; "from" before a starting price | "$4.50", "from $48.00" |
| Dates | Day, month name, year | "16 October 2026" |
| Phone | Displayed as the bakery writes it; always a link | "555-0142" |
| Dietary labels | Full words; "made without gluten ingredients", never "gluten-free" | "Vegan" |

## Forms and input

None. The site has no forms (D-6).

## Accessibility requirements

| Screen | Requirement |
|---|---|
| All | "Skip to content" is the first focusable element. Landmarks: `header`, `nav`, `main`, `footer` |
| All | The header disclosure is labeled "Pages" and reports its open or closed state |
| Home | The today line is ordinary text, not a live region; it is set before the page is read |
| Menu | Categories are `h2`; item names are `h3`. Each price is read with its item |
| Menu | Tags are text. The tag is not the only place the information appears when it matters for safety: the allergen notice is separate and comes first |
| Visit | The hours are a table with a caption and row headers. Today's row carries `aria-current="date"` and the visible word "Today" |
| Visit | The directions link's accessible name includes the address |
| Custom orders | The starting-prices table has a caption and column headers |
| All | Every photograph has alternative text describing what it shows; none is decorative |

## Open questions

| Question | Owner | Decision |
|---|---|---|
| A form for holiday pre-orders next year | Owner | O-1 |
| A "goes fast" tag on menu items | Owner | O-2 |
