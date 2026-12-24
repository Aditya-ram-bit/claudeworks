#!/usr/bin/env python3
"""Check WCAG 2.x colour contrast between a text colour and a background.

Usage:
    python contrast.py "#767676" "#ffffff"
    python contrast.py "rgb(120, 120, 120)" "#fff" --suggest
    python contrast.py "#999" "#fff" --json

Prints the contrast ratio and whether it passes each WCAG level. With
--suggest, also finds the closest foreground colour (same hue, only
lighter or darker) that passes AA for normal text. No dependencies.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys

# WCAG 2.x thresholds
LEVELS = {
    "AA normal text (4.5:1)": 4.5,
    "AA large text / UI components (3:1)": 3.0,
    "AAA normal text (7:1)": 7.0,
    "AAA large text (4.5:1)": 4.5,
}

NAMED = {
    "white": (255, 255, 255),
    "black": (0, 0, 0),
    "red": (255, 0, 0),
    "green": (0, 128, 0),
    "blue": (0, 0, 255),
    "gray": (128, 128, 128),
    "grey": (128, 128, 128),
}


def parse_color(text: str) -> tuple[int, int, int]:
    """Parse #rgb, #rrggbb, #rrggbbaa (alpha ignored), rgb()/rgba() or a few names."""
    s = text.strip().lower()
    if s in NAMED:
        return NAMED[s]
    m = re.fullmatch(r"#?([0-9a-f]{3}|[0-9a-f]{6}|[0-9a-f]{8})", s)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    m = re.fullmatch(r"rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})(?:\s*[,/]\s*[\d.%]+)?\s*\)", s)
    if m:
        rgb = tuple(int(v) for v in m.groups())
        if all(0 <= v <= 255 for v in rgb):
            return rgb  # type: ignore[return-value]
    raise ValueError(f"Can't read colour {text!r}. Use #rrggbb, #rgb or rgb(r, g, b).")


def _channel(c: int) -> float:
    c = c / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb: tuple[int, int, int]) -> float:
    r, g, b = (_channel(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg: tuple[int, int, int], bg: tuple[int, int, int]) -> float:
    l1, l2 = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def suggest(fg, bg, target: float = 4.5):
    """Closest colour with fg's hue and saturation whose contrast meets target."""
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in fg))
    best = None
    for step in range(0, 1001):
        for direction in (-1, 1):
            nl = l + direction * step / 1000
            if not 0 <= nl <= 1:
                continue
            cand = tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, nl, s))
            if ratio(cand, bg) >= target:
                best = cand
                break
        if best:
            break
    return best


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="WCAG contrast checker")
    p.add_argument("foreground", help="text colour, e.g. '#767676'")
    p.add_argument("background", help="background colour, e.g. '#ffffff'")
    p.add_argument("--suggest", action="store_true", help="suggest a passing foreground colour")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = p.parse_args(argv)

    try:
        fg, bg = parse_color(args.foreground), parse_color(args.background)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2

    r = ratio(fg, bg)
    results = {name: r >= need for name, need in LEVELS.items()}
    fix = suggest(fg, bg) if args.suggest and r < 4.5 else None

    if args.json:
        print(json.dumps({
            "foreground": to_hex(fg),
            "background": to_hex(bg),
            "ratio": round(r, 2),
            "passes": results,
            "suggested_foreground": to_hex(fix) if fix else None,
        }, indent=2))
        return 0

    print(f"{to_hex(fg)} on {to_hex(bg)}: {r:.2f}:1")
    for name, ok in results.items():
        print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    if args.suggest:
        if r >= 4.5:
            print("Already passes AA for normal text.")
        elif fix:
            print(f"Closest passing foreground (AA normal): {to_hex(fix)} ({ratio(fix, bg):.2f}:1)")
        else:
            print("No colour with this hue passes; try a different background.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
