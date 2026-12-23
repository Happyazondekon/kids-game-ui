// Bubble kit for Flutter. HeyHappy Studio, MIT. Same surfaces as css/bubble.css.
import 'package:flutter/material.dart';

class BubbleTone {
  final Color top, bottom, edge, socle, light, text;
  const BubbleTone(this.top, this.bottom, this.edge, this.socle, this.light, this.text);
}

const bubbleTones = <String, BubbleTone>{
  'primary': BubbleTone(Color(0xFF1D74CF), Color(0xFF0F62BD), Color(0xFF0D5CB0), Color(0xFF0A4C94), Color(0xFF8FD0FF), Colors.white),
  'accent': BubbleTone(Color(0xFFFFB63E), Color(0xFFFB8A14), Color(0xFFD8690F), Color(0xFFC25A0C), Color(0xFFFFD98A), Color(0xFF4A2200)),
  'success': BubbleTone(Color(0xFF55D46D), Color(0xFF2BB351), Color(0xFF1D8C3F), Color(0xFF187A37), Color(0xFFA2F0B0), Color(0xFF04300F)),
  'danger': BubbleTone(Color(0xFFD63B3C), Color(0xFFBD272C), Color(0xFFA82129), Color(0xFF8F1A21), Color(0xFFFFB0AB), Colors.white),
  'gold': BubbleTone(Color(0xFFFFD35A), Color(0xFFF7B02C), Color(0xFFD08A12), Color(0xFFBD7A0C), Color(0xFFFFEBA6), Color(0xFF4A3000)),
  'purple': BubbleTone(Color(0xFF8549DE), Color(0xFF6B36CB), Color(0xFF5A2CB4), Color(0xFF4C229E), Color(0xFFD9BEFF), Colors.white),
  'white': BubbleTone(Colors.white, Color(0xFFEAF4FC), Color(0xFFC3D8EB), Color(0xFFAFC8DF), Colors.white, Color(0xFF1F3557)),
  'disabled': BubbleTone(Color(0xFFDDE4EC), Color(0xFFC6D0DB), Color(0xFFAAB6C4), Color(0xFF9CA9B8), Color(0xFFEEF2F6), Color(0xFF4D5A69)),
};

LinearGradient _v(Color a, Color b) =>
    LinearGradient(begin: Alignment.topCenter, end: Alignment.bottomCenter, colors: [a, b]);

class _BodyPainter extends CustomPainter {
  final BubbleTone tone;
  final double radius, socle;
  final bool gloss;
  const _BodyPainter(this.tone, this.radius, this.socle, this.gloss);

  @override
  void paint(Canvas canvas, Size size) {
    final face = Offset.zero & size;
    RRect rr(Rect r, double rad) => RRect.fromRectAndRadius(r, Radius.circular(rad));
    canvas.drawRRect(rr(face.shift(Offset(0, socle)), radius), Paint()..color = tone.socle);
    canvas.drawRRect(rr(face, radius), Paint()..color = tone.edge);
    final inner = face.deflate(1.2);
    canvas.drawRRect(rr(inner, radius - 1.2), Paint()..shader = _v(tone.top, tone.bottom).createShader(face));
    canvas.drawRRect(
        rr(inner.deflate(.65), radius - 1.85),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = 1.3
          ..shader = _v(tone.light, tone.light.withAlpha(0)).createShader(face));
    if (gloss) {
      canvas.save();
      canvas.translate(16, 12);
      canvas.rotate(-.5);
      canvas.drawOval(Rect.fromCenter(center: Offset.zero, width: 12, height: 6), Paint()..color = const Color(0x99FFFFFF));
      canvas.restore();
    }
  }

  @override
  bool shouldRepaint(_BodyPainter old) => old.tone != tone || old.socle != socle || old.radius != radius;
}

class BubbleButton extends StatefulWidget {
  final String tone;
  final String? label;
  final Widget? child;
  final VoidCallback? onTap;
  final bool small, large;
  const BubbleButton({super.key, this.tone = 'accent', this.label, this.child, this.onTap, this.small = false, this.large = false});

  @override
  State<BubbleButton> createState() => _BubbleButtonState();
}

class _BubbleButtonState extends State<BubbleButton> {
  static const _depth = 5.0;
  bool _down = false;
  void _set(bool v) {
    if (widget.onTap != null) setState(() => _down = v);
  }

  @override
  Widget build(BuildContext context) {
    final enabled = widget.onTap != null;
    final tone = bubbleTones[enabled ? widget.tone : 'disabled']!;
    final h = widget.large ? 64.0 : widget.small ? 48.0 : 54.0;
    return Semantics(
      button: true,
      enabled: enabled,
      child: GestureDetector(
        onTapDown: (_) => _set(true),
        onTapUp: (_) => _set(false),
        onTapCancel: () => _set(false),
        onTap: widget.onTap,
        child: Padding(
          padding: const EdgeInsets.only(bottom: _depth),
          child: TweenAnimationBuilder<double>(
            tween: Tween(end: _down ? 1 : 0),
            duration: const Duration(milliseconds: 90),
            curve: Curves.easeOut,
            builder: (_, t, child) => Transform.translate(
              offset: Offset(0, t * (_depth - 1)),
              child: CustomPaint(painter: _BodyPainter(tone, widget.large ? 18 : widget.small ? 12 : 15, _depth - t * (_depth - 1), enabled && widget.tone != 'white'), child: child),
            ),
            child: ConstrainedBox(
              constraints: BoxConstraints(minHeight: h, minWidth: 48),
              child: Padding(
                padding: EdgeInsets.symmetric(horizontal: widget.small ? 16 : 24, vertical: 6),
                child: Center(
                  widthFactor: 1,
                  heightFactor: 1,
                  child: widget.child ??
                      Text(widget.label ?? '',
                          textAlign: TextAlign.center,
                          style: TextStyle(fontFamily: 'Baloo 2', fontWeight: FontWeight.w800, color: tone.text, fontSize: widget.large ? 23 : widget.small ? 16 : 18)),
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// Card tints: face top, face bottom, rim, socle.
const bubbleTints = <String, (Color, Color, Color, Color)>{
  'white': (Color(0xFFF8FCFF), Color(0xFFEBF5FD), Colors.white, Color(0xFFBEDAF2)),
  'blue': (Color(0xFFE4F2FF), Color(0xFFD3E9FE), Color(0xFFF7FBFF), Color(0xFFA5CDF2)),
  'purple': (Color(0xFFF3EDFF), Color(0xFFE8DDFF), Color(0xFFFCFAFF), Color(0xFFCBB6F2)),
  'green': (Color(0xFFE8FAEE), Color(0xFFD6F4E0), Color(0xFFF9FFFB), Color(0xFFA6DDB9)),
  'orange': (Color(0xFFFFF3E4), Color(0xFFFFE7CC), Color(0xFFFFFCF8), Color(0xFFF2C795)),
  'yellow': (Color(0xFFFFF9E0), Color(0xFFFFF1C2), Color(0xFFFFFEF8), Color(0xFFEDD387)),
};

class BubbleCard extends StatelessWidget {
  final String tint;
  final Widget child;
  final EdgeInsets padding;
  const BubbleCard({super.key, this.tint = 'white', required this.child, this.padding = const EdgeInsets.all(16)});

  @override
  Widget build(BuildContext context) {
    final (top, bottom, rim, socle) = bubbleTints[tint]!;
    return Container(
      margin: const EdgeInsets.only(bottom: 4),
      padding: padding,
      decoration: BoxDecoration(
        gradient: _v(top, bottom),
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: rim, width: 2.6),
        boxShadow: [
          const BoxShadow(color: Color(0x1A142850), blurRadius: 22, offset: Offset(0, 10)),
          BoxShadow(color: socle, offset: const Offset(0, 4)),
        ],
      ),
      child: child,
    );
  }
}

class BubbleProgress extends StatelessWidget {
  final double value;
  final String tone;
  const BubbleProgress({super.key, required this.value, this.tone = 'success'});

  @override
  Widget build(BuildContext context) {
    final t = bubbleTones[tone]!;
    return Semantics(
      value: '${(value * 100).round()} %',
      child: Container(
        height: 18,
        clipBehavior: Clip.antiAlias,
        decoration: BoxDecoration(borderRadius: BorderRadius.circular(9), gradient: _v(const Color(0xFFBACFE3), const Color(0xFFDCE9F5))),
        alignment: Alignment.centerLeft,
        child: FractionallySizedBox(
          widthFactor: value.clamp(.05, 1.0),
          child: Container(
            decoration: BoxDecoration(borderRadius: BorderRadius.circular(9), border: Border.all(color: t.edge), gradient: _v(t.top, t.bottom)),
            alignment: Alignment.topCenter,
            padding: const EdgeInsets.fromLTRB(5, 2, 5, 0),
            child: Container(height: 4, decoration: BoxDecoration(borderRadius: BorderRadius.circular(4), color: t.light)),
          ),
        ),
      ),
    );
  }
}
