# Flutter

Copy `flutter/bubble_surfaces.dart` into the app. It paints the same surfaces as the CSS kit, with no image to load.

```dart
BubbleButton(tone: 'accent', label: 'Play', onTap: start)
BubbleButton(tone: 'white', label: 'Hint', small: true, onTap: hint)
BubbleCard(tint: 'blue', child: Text('Fractions'))
BubbleProgress(value: .6, tone: 'success')
```

- Declare the font: Baloo 2 is in `assets/fonts` (OFL).
- Declare copied sprites in `pubspec.yaml`, show them with `Image.asset(path, width: 96, filterQuality: FilterQuality.medium)`.
- Keep every existing callback and variable name when restyling. Change only the presentation widgets.
