![Kids game UI, for AI agents](media/cover.jpg)

# Kids Game UI

An agent skill that designs children's games and learning apps in a polished 3D "bubble" style, with **177 original 3D assets**, five ready screens, a CSS and Flutter kit, and a Blender studio that lets your agent model whatever is missing.

Made by [HeyHappy Studio](https://www.heyhappystudio.com) in Cotonou, Benin, while redesigning [MathsCool](https://play.google.com/store/apps/details?id=com.heyhappy.mathscool), our maths app for children.

**[Browse the library](https://happyazondekon.github.io/kids-game-ui/)**

## Install

Claude Code, as a plugin:

```
/plugin marketplace add Happyazondekon/kids-game-ui
/plugin install kids-game-ui@heyhappy
```

Any other agent that reads skills: copy `skills/kids-game-ui` into its skills folder.

Then ask:

> Make a kids' cooking game called Little Chef with a beautiful UI. Use the kids-game-ui skill.

## What you get

| | |
|---|---|
| `assets/` | 177 sprites and scenes: rewards, digits, A to Z, fruit, shapes, furniture, map buttons, worlds |
| `blender/` | Materials, lights, camera and 15 recipes. A new matching sprite takes 5 to 15 seconds on a 2-core CPU |
| `css/bubble.css`, `flutter/` | Buttons that sink, cards, pills, progress bars, navigation. No images needed |
| `templates/` | Home, quiz, level map, shop, reward |
| `scripts/find.py` | Search the library by idea and copy what you need |
| `scripts/check_ui.py` | Opens the screen at phone sizes: tap targets, contrast, cut text, overlaps, emoji, missing pictures |
| `references/design-rules.md` | The rules behind the look, including no fake discounts and no countdowns for children |

![Five template screens](media/screens.jpg)

## It models what it doesn't have

![An owl written as a recipe, rendered in Blender, then placed in a screen](media/owl.jpg)

Needs `pip install bpy pillow` (Python 3.13) or Blender 4.2 and later.

## Same prompt, with and without

![Little Chef home screen, without and with the skill](media/compare.jpg)

One run each, same model (Claude Opus 5.6), nothing retouched. Sources are in [`examples/`](examples).

## License

Code: [MIT](LICENSE). 3D assets: [CC BY 4.0](skills/kids-game-ui/assets/LICENSE.md), free in commercial games with the credit "3D assets: HeyHappy Studio, CC BY 4.0". Font: Baloo 2, SIL OFL.

The MathsCool name, logo and MathKid character are not included.

Want an object added? Open an issue.
