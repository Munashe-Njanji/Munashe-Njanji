#!/usr/bin/env python3
"""Draw the SVG artwork for the profile README.

Reads assets/data/profile.json and writes:
  assets/header.svg        the banner at the top
  assets/divider.svg       the thin rule between sections
  assets/roles.svg         what I do right now
  assets/capabilities.svg  what I can do
  assets/cards/*.svg       one card per project (hidden entries are skipped)

Standard library only. Run from anywhere:  python3 scripts/build_assets.py
"""

from __future__ import annotations

import json
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# Brand palette, light: beige paper, navy ink, burgundy and gold accents.
PAPER = "#f3ebdd"
PAPER_RAISED = "#fbf6ee"
PAPER_SUNK = "#e9dfcc"
RULE = "#cdbfa6"
INK = "#14213d"
INK_SOFT = "#3b4a6b"
MUTED = "#5c6070"
BURGUNDY = "#7a1f2b"
BURGUNDY_SOFT = "#f1dcd8"
GOLD = "#85600f"
GOLD_BRIGHT = "#b8892b"

SERIF = "Georgia, 'Times New Roman', Times, serif"
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

KIND = {
    "public": {"label": "PUBLIC", "colour": INK},
    "local": {"label": "NOT PUSHED YET", "colour": BURGUNDY},
}


def x(text: str) -> str:
    return escape(text, {'"': "&quot;"})


def write(path: Path, svg: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg.strip() + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")


def paper_defs(w: int, h: int, rx: int) -> str:
    return f"""
    <linearGradient id="paper" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{PAPER_RAISED}"/>
      <stop offset="1" stop-color="{PAPER}"/>
    </linearGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{RULE}" fill-opacity="0.55"/>
    </pattern>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>"""


# --------------------------------------------------------------------------- header
def header() -> str:
    w, h = 1200, 300
    taglines = [
        "Software, databases and security that hold up.",
        "Remote database engineering, under NDA.",
        "ISO/IEC 27001 and 42001, worked control by control.",
    ]
    cycle = 12
    tag_svg = "\n  ".join(
        f'<text class="tag t{i}" x="232" y="222">{x(t)}</text>' for i, t in enumerate(taglines)
    )
    tag_css = "\n    ".join(
        f".t{i} {{ animation: tag {cycle}s ease-in-out infinite; animation-delay: {i * cycle / len(taglines)}s; }}"
        for i in range(len(taglines))
    )
    tx, ty = 806, 126
    term = [
        ("prompt", "$ whoami"),
        ("out", "engineer · databases · security"),
        ("prompt", "$ roles --now"),
        ("out", "db engineer (remote) · ict l3 · freelance"),
        ("prompt", "$ git status"),
    ]
    term_svg = "\n    ".join(
        f'<text class="term {cls}" x="{tx}" y="{ty + i * 22}">{x(line)}</text>' for i, (cls, line) in enumerate(term)
    )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
  <title id="title">Munashe Njanji</title>
  <desc id="desc">Software, systems and information security. Database engineer, ICT support and freelance engineer in Masvingo, Zimbabwe.</desc>
  <defs>{paper_defs(w, h, 20)}
    <radialGradient id="glowRed" cx="0.05" cy="1" r="0.5">
      <stop offset="0" stop-color="{BURGUNDY}" stop-opacity="0.12"/>
      <stop offset="1" stop-color="{BURGUNDY}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowGold" cx="0.95" cy="0" r="0.5">
      <stop offset="0" stop-color="{GOLD_BRIGHT}" stop-opacity="0.18"/>
      <stop offset="1" stop-color="{GOLD_BRIGHT}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .name {{ font: 700 56px {SERIF}; fill: {INK}; letter-spacing: 0.5px; }}
    .desc {{ font: 700 14px {MONO}; fill: {BURGUNDY}; letter-spacing: 3px; }}
    .tag {{ font: 400 19px {SANS}; fill: {INK_SOFT}; opacity: 0; }}
    .mono {{ font: 700 40px {SERIF}; fill: {BURGUNDY}; }}
    .term {{ font: 500 13px {MONO}; }}
    .prompt {{ fill: {MUTED}; }} .out {{ fill: {INK}; }} .gold {{ fill: {GOLD}; font-weight: 700; }}
    .ring {{ transform-origin: 130px 150px; animation: spin 40s linear infinite; }}
    .cursor {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes tag {{ 0% {{ opacity: 0; transform: translateY(6px); }} 4%, 30% {{ opacity: 1; transform: translateY(0); }} 34%, 100% {{ opacity: 0; transform: translateY(-6px); }} }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    {tag_css}
    @media (prefers-reduced-motion: reduce) {{
      .ring, .cursor, .tag {{ animation: none; }} .t0 {{ opacity: 1; }}
    }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#paper)"/>
    <rect width="{w}" height="{h}" fill="url(#dots)"/>
    <rect width="{w}" height="{h}" fill="url(#glowRed)"/>
    <rect width="{w}" height="{h}" fill="url(#glowGold)"/>
    <rect x="0" y="{h - 5}" width="{w}" height="5" fill="{BURGUNDY}"/>
    <rect x="0" y="{h - 5}" width="240" height="5" fill="{GOLD_BRIGHT}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="20" fill="none" stroke="{RULE}"/>

  <circle cx="130" cy="150" r="64" fill="{PAPER_RAISED}" stroke="{GOLD_BRIGHT}" stroke-width="2.5"/>
  <circle class="ring" cx="130" cy="150" r="75" fill="none" stroke="{GOLD_BRIGHT}" stroke-width="1.4" stroke-dasharray="2 9"/>
  <circle cx="130" cy="150" r="55" fill="none" stroke="{BURGUNDY}" stroke-opacity="0.3"/>
  <text class="mono" x="130" y="164" text-anchor="middle">MN</text>

  <text class="name" x="230" y="138">Munashe Njanji</text>
  <text class="desc" x="232" y="178">SOFTWARE  •  SYSTEMS  •  INFORMATION SECURITY</text>
  {tag_svg}

  <g>
    <rect x="786" y="74" width="384" height="176" rx="12" fill="{PAPER_RAISED}" stroke="{RULE}"/>
    <circle cx="806" cy="94" r="5" fill="{BURGUNDY}"/><circle cx="824" cy="94" r="5" fill="{GOLD_BRIGHT}"/><circle cx="842" cy="94" r="5" fill="{RULE}"/>
    {term_svg}
    <text class="term gold" x="{tx}" y="{ty + 5 * 22}">4 projects not pushed yet <tspan class="cursor">▍</tspan></text>
  </g>
</svg>
"""


# --------------------------------------------------------------------------- divider
def divider() -> str:
    w = 1200
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="28" viewBox="0 0 {w} 28" role="presentation">
  <defs>
    <linearGradient id="l" x1="0" x2="1">
      <stop offset="0" stop-color="{GOLD_BRIGHT}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{GOLD_BRIGHT}" stop-opacity="1"/>
      <stop offset="1" stop-color="{GOLD_BRIGHT}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0" y="13.5" width="{w}" height="1" fill="url(#l)"/>
  <rect x="{w / 2 - 6}" y="8" width="12" height="12" transform="rotate(45 {w / 2} 14)" fill="{PAPER_RAISED}" stroke="{GOLD_BRIGHT}" stroke-width="1.5"/>
  <circle cx="{w / 2}" cy="14" r="2" fill="{BURGUNDY}"/>
</svg>
"""


# --------------------------------------------------------------------------- roles
def roles(items: list[dict]) -> str:
    w = 1000
    row_h = 92
    top = 96
    h = top + row_h * len(items) + 20
    rows = []
    for i, r in enumerate(items):
        y = top + i * row_h
        tag_w = len(r["tag"]) * 8.2 + 22
        lines = textwrap.wrap(r["line"], 96)[:2]
        body = "".join(
            f'<text class="rline" x="64" y="{y + 50 + j * 20}">{x(t)}</text>' for j, t in enumerate(lines)
        )
        rows.append(f"""
  <g>
    <circle cx="44" cy="{y + 20}" r="6" fill="{PAPER_RAISED}" stroke="{BURGUNDY}" stroke-width="2"/>
    {'' if i == len(items) - 1 else f'<line x1="44" x2="44" y1="{y + 28}" y2="{y + row_h + 12}" stroke="{RULE}" stroke-width="2" stroke-dasharray="3 5"/>'}
    <text class="rtitle" x="64" y="{y + 27}">{x(r["title"])}</text>
    <rect x="{w - 40 - tag_w}" y="{y + 9}" width="{tag_w}" height="24" rx="12" fill="{BURGUNDY_SOFT}" stroke="{BURGUNDY}" stroke-opacity="0.35"/>
    <text class="rtag" x="{w - 40 - tag_w / 2}" y="{y + 25}" text-anchor="middle">{x(r["tag"])}</text>
    {body}
  </g>""")
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">What I do right now</title>
  <desc id="d">{x(" ".join(f"{r['title']} ({r['tag'].lower()}): {r['line']}" for r in items))}</desc>
  <defs>{paper_defs(w, h, 18)}</defs>
  <style>
    .h1 {{ font: 700 28px {SERIF}; fill: {INK}; }}
    .sub {{ font: 400 14px {SANS}; fill: {MUTED}; }}
    .rtitle {{ font: 700 19px {SERIF}; fill: {INK}; }}
    .rtag {{ font: 700 11px {MONO}; letter-spacing: 1.4px; fill: {BURGUNDY}; }}
    .rline {{ font: 400 14px {SANS}; fill: {INK_SOFT}; }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#paper)"/>
    <rect width="{w}" height="4" fill="{BURGUNDY}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{RULE}"/>
  <text class="h1" x="40" y="54">What I do right now</text>
  <text class="sub" x="40" y="78">Four hats, one way of working: careful, documented and secure by default.</text>
  {"".join(rows)}
</svg>
"""


# --------------------------------------------------------------------------- capabilities
def capabilities(items: list[dict]) -> str:
    w = 1000
    cols, gap, pad = 3, 18, 40
    tile_w = (w - 2 * pad - gap * (cols - 1)) / cols
    tile_h = 152
    top = 96
    rows_n = (len(items) + cols - 1) // cols
    h = top + rows_n * (tile_h + gap) + 22
    tiles = []
    for i, c in enumerate(items):
        cx = pad + (i % cols) * (tile_w + gap)
        cy = top + (i // cols) * (tile_h + gap)
        accent = BURGUNDY if i % 2 == 0 else GOLD_BRIGHT
        body = "".join(
            f'<text class="cl" x="{cx + 22}" y="{cy + 66 + j * 21}">{x(t)}</text>' for j, t in enumerate(c["lines"])
        )
        tiles.append(f"""
  <g>
    <rect x="{cx}" y="{cy}" width="{tile_w}" height="{tile_h}" rx="14" fill="{PAPER_RAISED}" stroke="{RULE}"/>
    <rect x="{cx + 22}" y="{cy + 20}" width="28" height="3" rx="1.5" fill="{accent}"/>
    <text class="ct" x="{cx + 22}" y="{cy + 44}">{x(c["title"])}</text>
    {body}
  </g>""")
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">What I can do</title>
  <desc id="d">{x(" ".join(c["title"] + ": " + "; ".join(c["lines"]) + "." for c in items))}</desc>
  <defs>{paper_defs(w, h, 18)}</defs>
  <style>
    .h1 {{ font: 700 28px {SERIF}; fill: {INK}; }}
    .sub {{ font: 400 14px {SANS}; fill: {MUTED}; }}
    .ct {{ font: 700 16.5px {SERIF}; fill: {INK}; }}
    .cl {{ font: 400 13px {SANS}; fill: {INK_SOFT}; }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#paper)"/>
    <rect width="{w}" height="4" fill="{GOLD_BRIGHT}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{RULE}"/>
  <text class="h1" x="40" y="54">What I can do</text>
  <text class="sub" x="40" y="78">From the database up to the audit, and the people who need it explained.</text>
  {"".join(tiles)}
</svg>
"""


# --------------------------------------------------------------------------- cards
def chip_row(stack: list[str], y: int, x0: int, max_x: int) -> str:
    out, cx = [], x0
    for item in stack:
        cw = int(len(item) * 6.9 + 20)
        if cx + cw > max_x:
            break
        out.append(
            f'<rect x="{cx}" y="{y - 15}" width="{cw}" height="22" rx="11" fill="{PAPER}" stroke="{RULE}"/>'
            f'<text class="chip" x="{cx + cw / 2}" y="{y}" text-anchor="middle">{x(item)}</text>'
        )
        cx += cw + 8
    return "\n  ".join(out)


def card(p: dict) -> str:
    w, h = 440, 236
    kind = KIND[p["kind"]]
    wrapped = textwrap.wrap(p["summary"], 54)
    lines = wrapped[:4]
    if len(wrapped) > 4:
        lines[-1] = lines[-1].rstrip(".,; ") + "…"
    body = "\n  ".join(
        f'<text class="body" x="28" y="{108 + i * 20}">{x(line)}</text>' for i, line in enumerate(lines)
    )
    dashed = ' stroke-dasharray="6 5"' if p["kind"] == "local" else ""
    arrow = f'<text class="arrow" x="{w - 26}" y="74" text-anchor="end">↗</text>' if p.get("link") else ""
    label = kind["label"]
    label_w = len(label) * 8.4 + 8
    metric = p.get("metric", "")
    kicker = "· " + p["kicker"].upper()
    room = (w - 26 - len(metric) * 7.4 - 14) - (44 + label_w)
    max_chars = int(room // 8.0)
    if len(kicker) > max_chars:
        kicker = kicker[: max(0, max_chars - 1)].rstrip() + "…"
    title_size = 25 if len(p["name"]) <= 20 else 21
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">{x(p["name"])}</title>
  <desc id="d">{x(p["summary"])}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{PAPER_RAISED}"/>
      <stop offset="1" stop-color="{PAPER}"/>
    </linearGradient>
    <clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>
  <style>
    .kind {{ font: 700 11px {MONO}; letter-spacing: 1.6px; fill: {kind["colour"]}; }}
    .kicker {{ font: 600 11px {MONO}; letter-spacing: 1.4px; fill: {MUTED}; }}
    .metric {{ font: 700 12px {MONO}; fill: {GOLD}; }}
    .title {{ font: 700 {title_size}px {SERIF}; fill: {INK}; }}
    .body {{ font: 400 13.5px {SANS}; fill: {INK_SOFT}; }}
    .chip {{ font: 600 11px {MONO}; fill: {INK}; }}
    .arrow {{ font: 700 20px {SANS}; fill: {BURGUNDY}; }}
  </style>
  <g clip-path="url(#c)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    <rect width="4" height="{h}" fill="{kind["colour"]}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{RULE}"{dashed}/>
  <circle cx="34" cy="37" r="4" fill="{kind["colour"]}"/>
  <text class="kind" x="44" y="41">{label}</text>
  <text class="kicker" x="{44 + label_w}" y="41">{x(kicker)}</text>
  <text class="metric" x="{w - 26}" y="41" text-anchor="end">{x(metric)}</text>
  <text class="title" x="28" y="76">{x(p["name"])}</text>
  {arrow}
  {body}
  {chip_row(p["stack"], 212, 28, w - 24)}
</svg>
"""


def main() -> None:
    data = json.loads((ASSETS / "data" / "profile.json").read_text(encoding="utf-8"))
    write(ASSETS / "header.svg", header())
    write(ASSETS / "divider.svg", divider())
    write(ASSETS / "roles.svg", roles(data["roles"]))
    write(ASSETS / "capabilities.svg", capabilities(data["capabilities"]))
    for p in data["projects"]:
        if not p.get("hidden"):
            write(ASSETS / "cards" / f"{p['slug']}.svg", card(p))


if __name__ == "__main__":
    main()
