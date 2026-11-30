#!/usr/bin/env python3
"""Add a lightweight Sakura frame to Platane/snk's animated SVG output.

Preserves the original contribution cells, snake paths, keyframe animations,
timing, and daily regeneration. Python standard library only.
"""

from pathlib import Path
import sys
import xml.etree.ElementTree as ET


THEMES = {
    "light": {
        "top": "#FFFCFE", "bottom": "#FFF1F8", "outline": "#EBC7DA",
        "title": "#875773", "subtle": "#A884A0", "petal": "#EBA0C4",
        "accent": "#D77FAC", "center": "#FFDAB3",
    },
    "dark": {
        "top": "#191725", "bottom": "#302339", "outline": "#6C4D6B",
        "title": "#F3CCDF", "subtle": "#C49AB9", "petal": "#D582B4",
        "accent": "#EAA3CD", "center": "#FFE0B4",
    },
}


def blossom(x: int, y: int, size: float, color: str, center: str) -> str:
    petals = "".join(
        f'<ellipse cx="0" cy="-6" rx="3.8" ry="6.5" '
        f'transform="rotate({i * 72})"/>'
        for i in range(5)
    )
    return (
        f'<g transform="translate({x} {y}) scale({size})" opacity="0.75">'
        f'<g fill="{color}">{petals}</g>'
        f'<circle r="2.5" fill="{center}"/></g>'
    )


def decorate(svg: str, mode: str) -> str:
    if mode not in THEMES:
        raise ValueError(f"Unknown mode: {mode}")
    if '<svg ' not in svg or '<desc>Generated with https://github.com/Platane/snk</desc>' not in svg:
        raise ValueError("Unexpected snk SVG structure; refusing to modify output")
    if 'id="sakura-frame"' in svg:
        raise ValueError("Sakura frame has already been applied")
    if '</svg>' not in svg:
        raise ValueError("Truncated SVG")

    t = THEMES[mode]
    overlay = f'''<defs>
      <linearGradient id="sakura-paper" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="{t['top']}"/>
        <stop offset="100%" stop-color="{t['bottom']}"/>
      </linearGradient>
    </defs>
    <g id="sakura-frame" pointer-events="none">
      <rect x="-14" y="-30" width="876" height="188" rx="17"
            fill="url(#sakura-paper)" stroke="{t['outline']}" stroke-width="1"/>
      {blossom(835, -13, 0.8, t['petal'], t['center'])}
      {blossom(29, 126, 0.6, t['petal'], t['center'])}
      <circle cx="19" cy="119" r="1.6" fill="{t['accent']}" opacity="0.62"/>
      <circle cx="47" cy="134" r="1.1" fill="{t['accent']}" opacity="0.5"/>
      <circle cx="799" cy="-15" r="1.5" fill="{t['accent']}" opacity="0.5"/>
    </g>'''

    # Decorate behind the moving cells. Keep snk's animation CSS intact.
    svg = svg.replace('</desc>', '</desc>' + overlay, 1)
    svg = svg.replace('rx="2" ry="2"', 'rx="3.5" ry="3.5"')
    ET.fromstring(svg)
    return svg


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: style_sakura_snake.py light.svg [dark.svg]")
    for item in sys.argv[1:]:
        path = Path(item)
        mode = "dark" if "dark" in path.name else "light"
        original = path.read_text(encoding="utf-8")
        decorated = decorate(original, mode)
        path.write_text(decorated, encoding="utf-8")
        print(f"Styled {path.name} ({mode}): {len(original)} -> {len(decorated)} bytes")


if __name__ == "__main__":
    main()
