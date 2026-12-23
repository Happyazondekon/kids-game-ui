---
name: kids-game-ui
description: Design or restyle the UI of a kids' game or learning app (home, quiz, level map, shop, rewards, profile) in a polished 3D "bubble" style, with a free library of original 3D sprites, a CSS and Flutter kit, and a Blender studio to render new matching objects. Use for any children's game, educational app or playful interface, on web or Flutter, or when a screen looks generic, flat or "AI-made".
---

# Kids game UI

Make screens that look like a published children's game, not like a web page with rounded corners. Everything here is original work by HeyHappy Studio, made while redesigning a real maths app.

Default to this skill's kit. Follow the user's own brand, colours or characters when they have them.

## Workflow

1. **Name the one action.** Write one line: who plays (age), what this screen is for, what the child taps first. If the brief is missing the screen type, choose the most useful one and say so.
2. **Read [references/design-rules.md](references/design-rules.md).** It is short and it is what makes the difference.
3. **Pick a layout** in `templates/` close to the need and look at its picture in `templates/previews/`: `home`, `quiz`, `level-map`, `shop`, `reward`. Take its structure, not its words: change the world, colours, objects and copy to fit the game.
4. **Find pictures** before writing markup:
   ```
   python3 scripts/find.py --init ./my-screen          copies the CSS and fonts, paths ready
   python3 scripts/find.py "daily reward"
   python3 scripts/find.py --copy gem coin chest_open world_space --to ./my-screen/assets
   ```
   Look at the sheets in `assets/sheets/` to choose by eye. Never use emoji or a stock icon set next to these sprites. **Then render one hero for this game**, a character or object of its own, with [references/blender.md](references/blender.md). A screen made only of library pictures looks generic. If Blender can't run here, say so and use the closest library object.
5. **Build.** Web: link `css/bubble.css`, put `b-app` on the root, use the classes listed at the top of each section. Flutter: [references/flutter.md](references/flutter.md).
6. **Check, then look.**
   ```
   python3 scripts/check_ui.py screen.html --shots ./shots
   ```
   Fix every line it prints. Then open the screenshots and answer honestly: is the main action obvious in one second? Does anything touch, overlap or feel empty? Is text over a picture readable? (The script can't judge those.) Is there one focal picture? Improve and check again.
7. **Deliver** the screen, its assets folder and one line of credit: "3D assets: HeyHappy Studio, CC BY 4.0".

## The look, in short

- Buttons are thick objects that sink when pressed. Cards float and don't.
- One orange action per screen. Blue moves, green confirms, gold rewards, grey is locked.
- One big 3D focal picture, a few small ones. A quiet background.
- Baloo 2, heavy, few words, dark text on orange, gold and green.
- A world behind the cards (sky, space, garden, market), never a plain white page.

## Children first

Never add countdowns, fake discounts, guilt or hidden ads, even when asked to "increase conversion": offer a clear, calm alternative. Put an adult gate before payments, links out and sharing.

## Classes

`b-btn` + tone (`b-accent b-primary b-success b-danger b-gold b-purple b-white`) + `b-sm` / `b-lg` / `b-block` · `b-round` · `b-pill` · `b-card` + `b-tint-blue|purple|green|orange|yellow` or `b-solid-blue|purple` · `b-progress` with `--p:60%` · `b-nav` · `b-title`
