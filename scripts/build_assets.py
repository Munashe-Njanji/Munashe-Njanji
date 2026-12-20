#!/usr/bin/env python3
"""Draw the SVG artwork for the profile README.

Reads assets/data/profile.json and writes:
  assets/header.svg        the banner at the top
  assets/divider.svg       the thin rule between sections
  (assets/capabilities.svg is hand-made: edit it directly.
   disciplines() is kept but no longer used by the README.)
  assets/projects/*.svg    one panel per featured public project
  assets/in-development.svg  projects not on GitHub yet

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
    "local": {"label": "IN DEVELOPMENT", "colour": BURGUNDY},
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
        "Building, operating and securing systems.",
        "Backend, databases, infrastructure, security.",
        "Secure by design. Data you can trust.",
    ]
    cycle = 12
    tag_svg = "\n  ".join(
        f'<text class="tag t{i}" x="232" y="230">{x(t)}</text>' for i, t in enumerate(taglines)
    )
    tag_css = "\n    ".join(
        f".t{i} {{ animation: tag {cycle}s ease-in-out infinite; animation-delay: {i * cycle / len(taglines)}s; }}"
        for i in range(len(taglines))
    )
    tx, ty = 806, 126
    term = [
        ("prompt", "$ whoami"),
        ("out", "software & systems engineer"),
        ("prompt", "$ focus"),
        ("out", "backend · databases · security · data"),
        ("prompt", "$ git status"),
    ]
    term_svg = "\n    ".join(
        f'<text class="term {cls}" x="{tx}" y="{ty + i * 22}">{x(line)}</text>' for i, (cls, line) in enumerate(term)
    )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
  <title id="title">Munashe Njanji</title>
  <desc id="desc">Software and systems engineer: backend, databases, infrastructure and information security. Masvingo, Zimbabwe.</desc>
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
    .role {{ font: 600 22px {SANS}; fill: {INK_SOFT}; }}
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

  <text class="name" x="230" y="120">Munashe Njanji</text>
  <text class="role" x="232" y="156">Software &amp; Systems Engineer</text>
  <text class="desc" x="232" y="188">SOFTWARE  •  SYSTEMS  •  INFORMATION SECURITY</text>
  {tag_svg}

  <g>
    <rect x="786" y="74" width="384" height="176" rx="12" fill="{PAPER_RAISED}" stroke="{RULE}"/>
    <circle cx="806" cy="94" r="5" fill="{BURGUNDY}"/><circle cx="824" cy="94" r="5" fill="{GOLD_BRIGHT}"/><circle cx="842" cy="94" r="5" fill="{RULE}"/>
    {term_svg}
    <text class="term gold" x="{tx}" y="{ty + 5 * 22}">more in development <tspan class="cursor">▍</tspan></text>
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


# --------------------------------------------------------------------------- disciplines
def disciplines(items: list[dict]) -> str:
    w = 1000
    cols, gap, pad = 2, 18, 40
    tile_w = (w - 2 * pad - gap * (cols - 1)) / cols
    tile_h = 128
    top = 96
    rows_n = (len(items) + cols - 1) // cols
    h = top + rows_n * (tile_h + gap) + 22
    tiles = []
    for i, c in enumerate(items):
        cx = pad + (i % cols) * (tile_w + gap)
        cy = top + (i // cols) * (tile_h + gap)
        accent = [BURGUNDY, GOLD_BRIGHT, INK, GOLD][i % 4]
        tiles.append(f"""
  <g>
    <rect x="{cx}" y="{cy}" width="{tile_w}" height="{tile_h}" rx="14" fill="{PAPER_RAISED}" stroke="{RULE}"/>
    <rect x="{cx}" y="{cy + 18}" width="4" height="{tile_h - 36}" rx="2" fill="{accent}"/>
    <text class="num" x="{cx + 24}" y="{cy + 38}">0{i + 1}</text>
    <text class="ct" x="{cx + 56}" y="{cy + 38}">{x(c["title"])}</text>
    <text class="cl" x="{cx + 24}" y="{cy + 70}">{x(c["line"])}</text>
    <text class="tech" x="{cx + 24}" y="{cy + 102}">{x(c["tech"])}</text>
  </g>""")
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">What I work on</title>
  <desc id="d">{x(" ".join(c["title"] + ": " + c["line"] + " " + c["tech"] + "." for c in items))}</desc>
  <defs>{paper_defs(w, h, 18)}</defs>
  <style>
    .h1 {{ font: 700 28px {SERIF}; fill: {INK}; }}
    .sub {{ font: 400 14px {SANS}; fill: {MUTED}; }}
    .num {{ font: 700 14px {MONO}; fill: {GOLD}; }}
    .ct {{ font: 700 19px {SERIF}; fill: {INK}; }}
    .cl {{ font: 400 14px {SANS}; fill: {INK_SOFT}; }}
    .tech {{ font: 600 11.5px {MONO}; fill: {BURGUNDY}; }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#paper)"/>
    <rect width="{w}" height="4" fill="{BURGUNDY}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{RULE}"/>
  <text class="h1" x="40" y="54">What I work on</text>
  <text class="sub" x="40" y="78">One thread through all of it: building, operating and securing reliable information systems.</text>
  {"".join(tiles)}
</svg>
"""


# --------------------------------------------------------------------------- shared bits
def chips(stack: list[str], y: float, x0: float, max_x: float, cls: str = "chip") -> str:
    out, cx = [], x0
    for item in stack:
        cw = len(item) * 6.6 + 18
        if cx + cw > max_x:
            break
        out.append(
            f'<rect x="{cx:.1f}" y="{y - 14}" width="{cw:.1f}" height="20" rx="10" fill="{PAPER}" stroke="{RULE}"/>'
            f'<text class="{cls}" x="{cx + cw / 2:.1f}" y="{y}" text-anchor="middle">{x(item)}</text>'
        )
        cx += cw + 7
    return "\n  ".join(out)


PANEL_STYLE = f"""
    .eyebrow {{ font: 700 10px {SANS}; letter-spacing: 2px; fill: {GOLD}; }}
    .num {{ font: 700 11px {MONO}; fill: {GOLD}; letter-spacing: 1px; }}
    .title {{ font: 700 25px {SERIF}; fill: {INK}; }}
    .body {{ font: 400 13px {SANS}; fill: {INK_SOFT}; }}
    .label {{ font: 700 9.5px {SANS}; letter-spacing: 1.8px; fill: {BURGUNDY}; }}
    .proves {{ font: 600 13px {SERIF}; fill: {INK}; font-style: italic; }}
    .big {{ font: 700 24px {SERIF}; fill: {BURGUNDY}; }}
    .bigl {{ font: 400 11.5px {SANS}; fill: {MUTED}; }}
    .chip {{ font: 600 10.5px {MONO}; fill: {INK}; }}
    .link {{ font: 700 11px {SANS}; letter-spacing: .6px; fill: {BURGUNDY}; }}
    .item {{ font: 400 12.5px {SANS}; fill: {INK_SOFT}; }}
    .status {{ font: 600 11px {SANS}; fill: {GOLD}; }}"""


# --------------------------------------------------------------------------- featured project panel
def project_panel(p: dict, n: int) -> str:
    w, h = 1000, 252
    lines = textwrap.wrap(p["summary"], 90)[:3]
    body = "".join(f'<text class="body" x="44" y="{100 + i * 19}">{x(t)}</text>' for i, t in enumerate(lines))
    fx = 700
    facts = "".join(
        f'<text class="big" x="{fx}" y="{76 + i * 54}">{x(v)}</text>'
        f'<text class="bigl" x="{fx}" y="{94 + i * 54}">{x(lab)}</text>'
        for i, (v, lab) in enumerate(p["facts"][:3])
    )
    accent = [BURGUNDY, GOLD_BRIGHT, INK][n % 3]
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">{x(p["name"])}</title>
  <desc id="d">{x(p["summary"] + " What it proves: " + p["proves"] + ". " + " ".join(v + " " + lab + "." for v, lab in p["facts"]))}</desc>
  <defs>{paper_defs(w, h, 18)}</defs>
  <style>{PANEL_STYLE}</style>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#paper)"/>
    <rect x="0" y="0" width="5" height="{h}" fill="{accent}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{RULE}"/>
  <text class="num" x="44" y="36">0{n + 1}</text>
  <text class="eyebrow" x="72" y="36">{x(p["kicker"])}</text>
  <text class="title" x="44" y="72">{x(p["name"])}</text>
  {body}
  <text class="label" x="44" y="170">WHAT IT PROVES</text>
  <text class="proves" x="44" y="190">{x(p["proves"])}</text>
  {chips(p["stack"], 226, 44, 650)}
  <line x1="672" y1="28" x2="672" y2="{h - 28}" stroke="{RULE}"/>
  {facts}
  <text class="link" x="{w - 32}" y="36" text-anchor="end">VIEW REPOSITORY ↗</text>
</svg>
"""


# --------------------------------------------------------------------------- in-development panel
def dev_panel(items: list[dict]) -> str:
    w = 1000
    col_w = (w - 80 - 20) / 2
    h = 384
    cols = []
    for i, p in enumerate(items[:2]):
        cx = 40 + i * (col_w + 20)
        lines = textwrap.wrap(p["summary"], 62)[:2]
        body = "".join(f'<text class="body" x="{cx + 24}" y="{162 + j * 18}">{x(t)}</text>' for j, t in enumerate(lines))
        built = "".join(
            f'<circle cx="{cx + 28}" cy="{232 + j * 21}" r="2.5" fill="{BURGUNDY}"/>'
            f'<text class="item" x="{cx + 38}" y="{236 + j * 21}">{x(t)}</text>'
            for j, t in enumerate(p["building"][:3])
        )
        cols.append(f"""
  <g>
    <rect x="{cx}" y="78" width="{col_w}" height="{h - 102}" rx="14" fill="{PAPER_RAISED}" stroke="{RULE}" stroke-dasharray="6 5"/>
    <circle cx="{cx + 28}" cy="101" r="4" fill="{BURGUNDY}"/>
    <text class="eyebrow" x="{cx + 40}" y="105">{x(p["kicker"])}</text>
    <text class="title" x="{cx + 24}" y="134">{x(p["name"])}</text>
    {body}
    <text class="label" x="{cx + 24}" y="214">WHAT I'M BUILDING</text>
    {built}
    {chips(p["stack"], 318, cx + 24, cx + col_w - 16)}
    <text class="status" x="{cx + 24}" y="{h - 34}">{x(p["status"])}</text>
  </g>""")
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
  <title id="t">In development</title>
  <desc id="d">{x(" ".join(p["name"] + ": " + p["summary"] + " Building: " + "; ".join(p["building"]) + ". " + p["status"] + "." for p in items))}</desc>
  <defs>{paper_defs(w, h, 18)}</defs>
  <style>{PANEL_STYLE}
    .h1 {{ font: 700 24px {SERIF}; fill: {INK}; }}
    .sub {{ font: 400 13px {SANS}; fill: {MUTED}; }}</style>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#paper)"/>
    <rect width="{w}" height="4" fill="{BURGUNDY}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{RULE}"/>
  <text class="eyebrow" x="40" y="34">IN DEVELOPMENT · NOT ON GITHUB YET</text>
  <text class="h1" x="40" y="62">On the workbench</text>
  {"".join(cols)}
</svg>
"""


def main() -> None:
    data = json.loads((ASSETS / "data" / "profile.json").read_text(encoding="utf-8"))
    write(ASSETS / "header.svg", header())
    write(ASSETS / "divider.svg", divider())
    for i, p in enumerate(data["featured"]):
        write(ASSETS / "projects" / f"{p['slug']}.svg", project_panel(p, i))
    write(ASSETS / "in-development.svg", dev_panel(data["in_development"]))


if __name__ == "__main__":
    main()
