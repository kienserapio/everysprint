# Interaction feel

How to make a product interface feel responsive to the person using it, by borrowing a way of thinking from game design.

A feature makes a product useful. How it answers the user makes it pleasant to use. This file covers the second part, and it is applied in [step 8, path B](08-refinement.md).

## Where the idea comes from

Game designers use the term "game feel" for the moment-to-moment sensation of control: press a button, and the character answers at once, with weight, and the result is clear.

Product interfaces have the same loop on a smaller scale. A person acts; the interface answers. The quality of that answer is what people mean when they say a product "feels good", even when they cannot say why.

This file was influenced by the talk [Steering AI With Design Taste](https://steering-ai-with-design-taste.vercel.app). The wording and structure here are this kit's own.

## The four tests

Every action in the interface should pass all four.

| Test | Question | Fails when |
|---|---|---|
| Acknowledged | Did the interface show, at once, that it received the action? | A press shows nothing until the server answers |
| Continuous | Does the change flow from the previous state to the next? | Content jumps, flashes, or is replaced with no connection |
| Physical | Does it behave like an object, with origin, weight, and direction? | An element appears from nowhere, or moves against its cause |
| Complete | Is the outcome clear, so the user knows it is finished? | The user is left wondering whether it worked |

An action that fails "acknowledged" feels broken. One that fails "complete" causes repeat presses and doubt. These two matter most; fix them first.

## Attentive, not animated

The aim is an interface that pays attention to the user, not one that performs for them.

- Feedback answers something the user did. It does not start on its own.
- The answer is proportionate: a small action gets a small response.
- The user's result comes first. Feedback never delays it.
- Many of the best responses involve no movement at all: an instant state change, a count that updates, a label that changes from "Save" to "Saved".

If an effect would be noticed and admired, it is probably too much. If its absence would be noticed, it is right.

## Build in layers

Feel is the third of five layers used in [step 7](07-interface-development.md). It only works on top of the first two.

1. **Structure**: the content and layout are right.
2. **Interaction**: everything works by pointer, touch, and keyboard.
3. **Feel**: the response to each action has timing and weight.
4. **Feedback**: states, status, confirmations, and errors.
5. **Restraint**: remove whatever does not serve the task.

Feel added to a broken interaction makes the problem more visible, not less.

## Feedback by moment

### Hover

- Signals "this is interactive" before the user commits.
- A quiet change is enough: a surface, an underline, a slight shift.
- Applies only where hover exists; see [motion.md](motion.md).
- The same affordance appears on keyboard focus.

### Press

- Responds on press down, not on release. The response is immediate.
- A slight scale down or a surface change reads as physical contact.
- The element holds its pressed look while held and returns on release.
- For actions that take time, the control changes to a loading state at once and keeps its size.

### Success

- Confirms the result where the user is looking, in specific words.
- One short flourish at most: a check mark drawing in, a number counting up.
- Celebration is kept for rare, meaningful wins. A routine save does not earn one.
- Where the server may be slow, show the expected result at once and correct it if the request fails.

### Error

- Appears next to the cause, as soon as it is known.
- Says what happened and what to do next.
- A brief, small movement can draw the eye. It never replaces the message.
- The user's input is preserved.

### Drag and gesture

- The element follows the pointer or finger directly, with no lag.
- On release it continues with the velocity it had, using a spring.
- Possible drop targets respond as the element approaches.
- A snap into place is a meaningful moment and can carry feedback.

## Sound and haptics

Sound and haptics are strong signals. Used rarely, they add a great deal. Used often, they irritate.

**Only on meaningful moments:**

| Moment | Example |
|---|---|
| Success | A payment completes, a task is checked off |
| Error | An action is refused |
| Commit | A message is sent, a change is published |
| Snap | A dragged item locks into place, a control reaches a detent |

**Rules:**

- **Quiet by default.** Sounds are short, soft, and low in volume. Consider off by default for work tools.
- **A user control.** Settings include a way to turn sound and haptics off, or to adjust them.
- **Never the only feedback.** Every sound and haptic has a visible equivalent. Devices are muted, haptics are unavailable on many, and some users cannot hear or feel them.
- **Respect system settings.** Silent mode and system haptic settings win.
- **Not on frequent actions.** Typing, scrolling, and navigation stay silent.
- **Consistent meaning.** One sound means one thing throughout the product.
- **Matched intensity.** Lighter haptics for selection, stronger for commit, distinct patterns for success and error, where the platform provides them.

## Thresholds and restraint

Delight has a threshold. Below it, the interface feels flat. Past it, the same effects become noise, then an obstacle.

Where the threshold sits depends on frequency of use:

| Surface | Threshold |
|---|---|
| A tool used all day | Very low: instant state changes and press feedback only |
| A product used a few times a week | Moderate: standard transitions, clear confirmations |
| A first-run or marketing surface | Higher: expressive moments are welcome |
| A rare milestone | Highest: a single celebration is appropriate |

Ways to stay under the threshold:

- Give each screen at most one moment that stands out.
- When adding an effect, look for one to remove.
- Use the product for ten minutes without stopping. Anything that was pleasant the first time and tiresome the tenth is removed or reduced.
- Ask whether the effect would survive being seen 100 times in a day. The frequency rule in [motion.md](motion.md) decides.

## Learning from physical objects

A familiar physical object can teach an interaction without a word of instruction.

People already know how a switch flips, how a card is dealt, how a drawer slides, how a dial clicks through positions. An interface element that behaves like one of these is understood on first contact.

How to use this:

1. Name the object the interaction resembles.
2. List what makes that object legible: its resistance, its travel, its stops, the sound or click at the end.
3. Carry over the behavior, not the appearance. The element does not need to look like the object.
4. Keep the mapping honest. If it behaves like a drawer, it closes like a drawer.

Examples of behavior, independent of look:

| Object | Behavior worth borrowing |
|---|---|
| Light switch | Two clear positions; the change is instant and certain |
| Drawer or sheet of paper | Slides from an edge, can be pulled partly, and returns the way it came |
| Dial or detent wheel | Discrete stops, each one felt |
| Rubber band | Resistance that grows at a limit, then a return |
| Stack of cards | Depth shows order; the top one is the current one |

## Checklist

- [ ] Every action is acknowledged at once.
- [ ] Every change is continuous from the state before it.
- [ ] Every element that moves has an origin, a direction, and a weight that make sense.
- [ ] Every action ends with a clear outcome.
- [ ] Press feedback happens on press down.
- [ ] Hover feedback exists only where hover exists, and focus matches it.
- [ ] Success feedback is specific, brief, and scaled to the moment.
- [ ] Sound and haptics appear only on success, error, commit, or snap.
- [ ] Sound and haptics are quiet by default, have a user control, and always have a visible equivalent.
- [ ] No screen has more than one standout moment.
- [ ] Nothing used 100 or more times a day carries an effect.

## Related files

- [motion.md](motion.md): timing, easing, springs, reduced motion.
- [principles.md](principles.md): states and indicators.
- [08-refinement.md](08-refinement.md): where this is applied.
- [libraries.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/libraries.md): motion libraries.
