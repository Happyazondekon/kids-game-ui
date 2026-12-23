# Design rules

These come from redesigning a shipped maths game for ages 5 to 14 (52 screens). Follow them in order: hierarchy first, decoration last.

## 1. One obvious action
- Each screen has **one** large button (`b-lg`). Everything else is smaller, white, or an icon.
- A child who can't read yet must know where to tap. Put a picture next to the word.
- Primary action sits in the lower half, where a thumb or a small hand reaches.

## 2. Buttons are objects, cards are not
- Tappable = solid base (socle) of 4 to 5 px under the face, plus a soft shadow. It **sinks** by the same distance when pressed, in 80 to 100 ms.
- Not tappable = soft shadow and a thin base only. If a card opens something, give it a visible button.
- Never use a flat rounded rectangle with a grey blurred shadow as a button.

## 3. Colour has a job
| tone | job |
|---|---|
| accent (orange) | the one main action |
| primary (blue) | navigation, secondary actions |
| success (green) | confirm, correct |
| danger (red) | wrong, lose, delete |
| gold | rewards, currency |
| purple | special, bonus |
| disabled (grey) | locked |

Never signal right or wrong with colour alone: add an icon or a word.

## 4. Real pictures, never emoji
- Use the 3D library for currencies, rewards, tabs and objects. Emoji change look on every phone.
- One light source for everything: warm, top left. That is why library assets can be mixed freely and stock icons can't.
- Give a picture room: 64 to 120 px for a hero object, 26 to 34 px in pills and tabs. Never stretch it.

## 5. Text
- Rounded heavy type (Baloo 2, 700 to 800). Body 16 px or more, answers 24 px or more, labels never under 12 px.
- Maximum 6 words on a button, 12 on a card title. Cut words before shrinking type.
- Contrast 4.5:1 or more for text. White on orange, gold or green fails: the kit uses dark text there.

## 6. Layout
- Tap targets 48 × 48 px or more, 8 px or more apart.
- Outer margin 16 to 20 px. Gaps of 8, 12, 16 or 24 px, nothing in between.
- Group by space, not by boxes inside boxes. Two nested cards at most.
- The mascot or hero object may overlap a card edge, never text or a button.
- Test at 360 px and 412 px wide, and with text 30 % longer (French, Spanish).

- A tile that is itself the button (picture above a word): `<button class="b-btn b-white b-tile"><img …>Pizza</button>`.
- Scenes are square. On a tall phone, anchor the scene to the top, let it cover 40 to 60 % of the height, and continue its bottom colour under the cards.
- Spread the blocks so no empty band is taller than a button.

## 7. Depth without clutter
- Three planes: sky or room, cards, controls. Blur or lighten the back plane.
- At most two moving things at once. Respect reduced motion.

## 8. Kind to children
- Ask an adult before any payment, external link or sharing (parental gate).
- No countdowns, crossed-out fake prices, "last chance", or sad characters when a child leaves.
- Wrong answers get a hint and another try, not a loss scene.
- Label ads. Collect nothing the game doesn't need.

## Quick self-check
Squint at the screen. If you can't point to the main action in one second, remove things.
