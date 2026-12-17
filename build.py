#!/usr/bin/env python3
"""Draws the blueprint-style images for the GitHub profile README.

Edit the data below, then run:  python3 build.py
Every image switches between a paper drawing (light mode) and a classic
blue cyanotype (dark mode) on its own.
"""
import json
import os
import urllib.request
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "assets"

PROFILE = {
    "name": "MOHAMED ADEM",
    "surname": "BEL HADJ AMOR",
    "role": "Full-stack product engineer",
    "line": "I build and run B2B SaaS in production, from the database schema to the last pixel",
    "drawing": "MAB-001",
    "rev": "2026.12",
    "block": [
        ("DESIGNER", "Mohamed Adem"),
        ("BASED IN", "Tunisia, UTC+1"),
        ("DISCIPLINE", "NestJS · React · Next.js"),
        ("STATUS", "Open to remote and relocation"),
    ],
}

LINKS = [
    ("01", "PORTFOLIO", "medadem.quietloop.tech"),
    ("02", "LINKEDIN", "in/medadem"),
    ("03", "EMAIL", "Write to me"),
    ("04", "GITHUB", "@MedAdemBHA"),
]

# general notes, read like the notes block on a drawing
ABOUT = [
    "Full-stack product engineer from Tunisia with 3+ years shipping production platforms in fintech, delivery, recruitment and marketplaces.",
    "I own features end to end: API design and database schema, then the interface, CI/CD and monitoring.",
    "I like the parts most people skip: multi-role permissions, billing lifecycles, and Arabic right-to-left interfaces that really work.",
    "I build and run two products of my own, an events marketplace and a coaching platform, and work as a frontend engineer at Astrolab Group.",
    "In the open I make tools for AI coding agents and small, careful desktop apps.",
    "I speak Arabic, French and English.",
]

# open-source register: (repo, what it is). Stars are read from GitHub when the images are built.
OPEN_SOURCE = [
    ("docflow", "Documentation memory for AI coding agents"),
    ("mythical-agent-month", "Honest time estimates from AI coding agents"),
    ("satchel", "Clipboard history for Windows, macOS and Linux"),
    ("wortschatz", "German vocabulary app for Tunisian learners, offline, RTL"),
    ("Waqt-tab", "Prayer-first new tab for Chrome"),
    ("promo-flow", "Claude Code skill that turns an app into promo videos"),
]
STARS_FALLBACK = {"docflow": 43, "mythical-agent-month": 29, "wortschatz": 5, "Waqt-tab": 3, "promo-flow": 2, "satchel": 0}

# what I work on most: share of code across all my repositories, public and private
LANGUAGES = [("TypeScript", 48.2), ("HTML", 24.7), ("SQL (PL/pgSQL)", 13.3), ("Dart", 6.1),
             ("JavaScript", 2.5), ("CSS", 2.0), ("Python", 1.8)]
MEASURED = "Measured Dec 2026 across 30 repositories"
FOCUS = [("5,309", "contributions in the last year"), ("2", "products I run in production"),
         ("6", "open-source projects")]

# (drawing number, title, what it is, specs, status, glyph)
PROJECTS = [
    ("DWG-02", "Events marketplace", "B2B marketplace for event services in Tunisia. 500+ verified providers",
     "NestJS · Next.js · Expo · PostgreSQL", "LIVE", "tent"),
    ("DWG-03", "Coaching platform", "Coaching operations SaaS. One NestJS API, Flutter app and React dashboard",
     "NestJS · Prisma · BullMQ · Flutter", "LIVE", "chart"),
    ("DWG-04", "docflow", "Documentation memory for AI coding agents like Claude Code and Codex",
     "Shell · Markdown · MIT", "43 STARS", "docs"),
    ("DWG-05", "Satchel", "Keyboard-first clipboard history for Windows, macOS and Linux",
     "Tauri · Rust · TypeScript · MIT", "NEW", "bag"),
]

# bill of materials: (part no., assembly, components)
STACK = [
    ("P-100", "Frontend", "React · Next.js · TypeScript · Tailwind · shadcn/ui · React Query · Zod"),
    ("P-200", "Mobile", "Flutter · Riverpod · React Native · Expo"),
    ("P-300", "Backend", "NestJS · PostgreSQL · Prisma · Redis · BullMQ · Socket.io · OpenAPI"),
    ("P-400", "Infrastructure", "Docker · Nginx · GitHub Actions · Prometheus · Grafana · Loki"),
    ("P-500", "Quality", "Playwright · Vitest · Jest · Testing Library"),
    ("P-600", "Interfaces", "Design systems · Arabic and French RTL/LTR · multi-role permissions"),
]

# revision history: (rev, date, change)
REVISIONS = [
    ("F", "2026", "Building Satchel, an open-source clipboard app for every desktop"),
    ("E", "2025", "Founded a coaching SaaS; moved it from a Supabase MVP to a self-hosted NestJS stack"),
    ("D", "2025", "Engineering degree in software engineering, EPI Sousse"),
    ("C", "2024", "Frontend engineer at Astrolab Group: fintech, delivery, recruitment"),
    ("B", "2024", "Co-founded a B2B events marketplace as lead engineer"),
    ("A", "2022", "First production platform shipped"),
]

# ---------------------------------------------------------------- drawing kit

MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

STYLE = f"""
<style>
  .paper {{ fill: #fcfcfd; }}
  .minor {{ stroke: #eef1f5; }}
  .major {{ stroke: #e1e6ee; }}
  .ink {{ fill: #1b2433; }}
  .ink-s {{ stroke: #c9d1dc; }}
  .soft {{ fill: #5d6b7e; }}
  .soft-s {{ stroke: #d5dbe4; }}
  .accent {{ fill: #2f6fdb; }}
  .accent-s {{ stroke: #2f6fdb; }}
  .tag {{ fill: #1b2433; }}
  .pen {{ stroke: #1b2433; }}
  .tag-t {{ fill: #fcfcfd; }}
  .mono {{ font-family: {MONO}; }}
  .sans {{ font-family: {SANS}; }}
  .draw {{ stroke-dasharray: 1400; stroke-dashoffset: 1400; animation: draw 2.6s cubic-bezier(.4,0,.2,1) forwards; }}
  .draw2 {{ stroke-dasharray: 1400; stroke-dashoffset: 1400; animation: draw 2.2s cubic-bezier(.4,0,.2,1) .5s forwards; }}
  .spin {{ animation: spin 24s linear infinite; }}
  .scan {{ animation: scan 7s ease-in-out infinite; }}
  .grow {{ transform-box: fill-box; transform-origin: left center; transform: scaleX(0); animation: grow 1.4s cubic-bezier(.2,.7,.2,1) forwards; }}
  .rise {{ opacity: 0; animation: rise .7s ease-out forwards; }}
  .blink {{ animation: blink 1.6s steps(2, start) infinite; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  @keyframes scan {{ 0% {{ transform: translateX(-40px); opacity: 0; }} 15% {{ opacity: .9; }} 85% {{ opacity: .9; }} 100% {{ transform: translateX(var(--w, 900px)); opacity: 0; }} }}
  @keyframes grow {{ to {{ transform: scaleX(1); }} }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes blink {{ to {{ visibility: hidden; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .draw, .draw2, .spin, .scan, .grow, .rise, .blink {{ animation: none; stroke-dashoffset: 0; transform: none; opacity: 1; }}
    .scan {{ display: none; }}
  }}
  @media (prefers-color-scheme: dark) {{
    .paper {{ fill: #0f141b; }}
    .minor {{ stroke: #151b24; }}
    .major {{ stroke: #1b2330; }}
    .ink {{ fill: #e6ebf2; }}
    .ink-s {{ stroke: #2c3644; }}
    .soft {{ fill: #8b97a8; }}
    .soft-s {{ stroke: #262f3c; }}
    .accent {{ fill: #6cb0ff; }}
    .accent-s {{ stroke: #6cb0ff; }}
    .tag {{ fill: #e6ebf2; }}
    .pen {{ stroke: #c3cdda; }}
    .tag-t {{ fill: #0f141b; }}
  }}
</style>"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{STYLE}'
            f'<rect class="paper" width="{w}" height="{h}" rx="6"/>{grid(w, h)}{body}</svg>')


def grid(w, h):
    lines = []
    for x in range(0, w, 24):
        lines.append(f'<line class="{"major" if x % 120 == 0 else "minor"}" x1="{x}" y1="0" x2="{x}" y2="{h}" stroke-width="1"/>')
    for y in range(0, h, 24):
        lines.append(f'<line class="{"major" if y % 120 == 0 else "minor"}" x1="0" y1="{y}" x2="{w}" y2="{y}" stroke-width="1"/>')
    return "".join(lines)


def frame(w, h, m=12):
    """Border, inner border and registration marks in the corners."""
    out = [f'<rect class="ink-s draw" x="{m}" y="{m}" width="{w - 2 * m}" height="{h - 2 * m}" fill="none" stroke-width="1.5" pathLength="1400"/>']
    for cx, cy in ((m, m), (w - m, m), (m, h - m), (w - m, h - m)):
        out.append(f'<circle class="ink-s" cx="{cx}" cy="{cy}" r="5" fill="none" stroke-width="1"/>'
                   f'<line class="ink-s" x1="{cx - 9}" y1="{cy}" x2="{cx + 9}" y2="{cy}" stroke-width="1"/>'
                   f'<line class="ink-s" x1="{cx}" y1="{cy - 9}" x2="{cx}" y2="{cy + 9}" stroke-width="1"/>')
    return "".join(out)


def text(x, y, s, size, cls="ink", family="mono", weight=400, anchor="start", spacing=0):
    return (f'<text x="{x}" y="{y}" class="{cls} {family}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" letter-spacing="{spacing}">{escape(s)}</text>')


def wrap(s, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur] if cur else lines


GLYPHS = {
    # small line drawings, each in a 64x64 box
    "tent": '<path d="M8 54 L32 12 L56 54 Z M32 12 L32 54 M22 54 L32 36 L42 54"/>',
    "chart": '<path d="M8 56 H56 M8 56 V8"/><path d="M12 46 L24 34 L34 40 L52 18"/><circle cx="52" cy="18" r="3"/>',
    "docs": '<rect x="18" y="8" width="32" height="40" rx="2"/><rect x="12" y="14" width="32" height="40" rx="2"/><path d="M20 26 H36 M20 34 H36 M20 42 H30"/>',
    "bag": '<path d="M24 18 V13 a4 4 0 0 1 4 -4 h8 a4 4 0 0 1 4 4 V18"/><rect x="8" y="18" width="48" height="38" rx="7"/><path d="M8 25 L32 40 L56 25"/>',
    "clock": '<circle cx="32" cy="32" r="22"/><path d="M32 18 V32 L42 38"/><path d="M32 6 V10 M32 54 V58 M6 32 H10 M54 32 H58"/>',
    "moon": '<path d="M40 10 a22 22 0 1 0 14 34 a18 18 0 0 1 -14 -34 Z"/><circle cx="46" cy="18" r="2"/>',
}


def glyph(kind, x, y, scale=1.0):
    body = GLYPHS[kind].replace("<path ", '<path class="draw2" pathLength="1400" ').replace("<rect ", '<rect class="draw2" pathLength="1400" ').replace("<circle ", '<circle class="draw2" pathLength="1400" ')
    return (f'<g transform="translate({x} {y}) scale({scale})" class="pen" fill="none" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def dim_h(x1, x2, y, label):
    """A horizontal dimension line with arrows and a label."""
    return (f'<g class="soft-s" stroke-width="1"><line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"/>'
            f'<line x1="{x1}" y1="{y - 6}" x2="{x1}" y2="{y + 6}"/><line x1="{x2}" y1="{y - 6}" x2="{x2}" y2="{y + 6}"/>'
            f'<path d="M{x1} {y} l8 -3 v6 Z M{x2} {y} l-8 -3 v6 Z" class="soft" stroke="none"/></g>'
            + f'<rect x="{(x1 + x2) / 2 - len(label) * 3.6 - 6}" y="{y - 8}" width="{len(label) * 7.2 + 12}" height="16" class="paper"/>'
            + text((x1 + x2) / 2, y + 4, label, 10, "soft", anchor="middle"))


# ---------------------------------------------------------------- sheets

def hero():
    W, H = 900, 340
    b = [frame(W, H)]
    b.append(text(28, 38, f"DWG NO. {PROFILE['drawing']}  ·  REV {PROFILE['rev']}  ·  SCALE 1:1  ·  SHEET 00 OF 06", 11, "soft", spacing=1))
    b.append(f'<line class="ink-s" x1="12" y1="52" x2="{W - 12}" y2="52" stroke-width="1"/>')
    b.append(text(28, 84, "SPECIFICATION // DEVELOPER", 11, "accent", weight=600, spacing=1.5))
    b.append(text(26, 134, PROFILE["name"], 48, "ink", "sans", 800, spacing=1))
    b.append(text(28, 164, PROFILE["surname"], 18, "soft", "sans", 600, spacing=4))
    b.append(text(28, 196, PROFILE["role"], 17, "ink", "sans", 600))
    for i, ln in enumerate(wrap(PROFILE["line"], 58)):
        b.append(text(28, 218 + i * 18, ln, 12.5, "soft"))
    b.append(dim_h(28, 470, 66, "SHIPPING SINCE 2022"))

    # isometric part on the right: a stacked server, drawn like a part
    # isometric part on the right: three stacked server units, drawn back to front
    # with filled faces so the upper units hide the lines behind them
    cx, cy, R = 690, 157, 92          # figure center and radius of the dial
    y0, step, depth, half, rise = 112, 34, 22, 70, 30
    iso = []
    for k in (2, 1, 0):               # bottom unit first
        y = y0 + k * step
        top = f"M{cx - half} {y} L{cx} {y - rise} L{cx + half} {y} L{cx} {y + rise} Z"
        left = f"M{cx - half} {y} L{cx} {y + rise} V{y + rise + depth} L{cx - half} {y + depth} Z"
        right = f"M{cx} {y + rise} L{cx + half} {y} V{y + depth} L{cx} {y + rise + depth} Z"
        for d in (left, right, top):
            iso.append(f'<path class="paper draw2" pathLength="1400" d="{d}"/>')
        # status light and two vents on the front-right face
        iso.append(f'<circle class="accent" cx="{cx + 52}" cy="{y + 20}" r="2.6"/>')
        for v in (14, 26):
            iso.append(f'<path d="M{cx + v - 6} {y + rise - v * rise / half + 8:.1f} l14 {-14 * rise / half:.1f}" fill="none"/>')
    b.append(f'<g class="pen" stroke-width="1.5" stroke-linejoin="round">{"".join(iso)}</g>')
    b.append(f'<circle class="accent-s" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke-width="1" stroke-dasharray="4 6"/>')
    import math
    p1 = (cx + R * math.cos(math.radians(-60)), cy + R * math.sin(math.radians(-60)))
    p2 = (cx + R * math.cos(math.radians(-15)), cy + R * math.sin(math.radians(-15)))
    b.append(f'<g class="spin" style="transform-origin:{cx}px {cy}px">'
             f'<path class="accent-s" d="M{p1[0]:.1f} {p1[1]:.1f} A{R} {R} 0 0 1 {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke-width="3" stroke-linecap="round"/>'
             f'<circle class="accent" cx="{p2[0]:.1f}" cy="{p2[1]:.1f}" r="4"/></g>')
    b.append(f'<g class="scan" style="--w:{W}px"><rect class="accent" x="0" y="53" width="2" height="208" opacity="0.5"/>'
             f'<rect class="accent" x="-30" y="53" width="30" height="208" opacity="0.06"/></g>')
    b.append(f'<circle class="accent blink" cx="{W - 34}" cy="34" r="4"/>')
    b.append(text(W - 44, 38, "AVAILABLE FOR WORK", 10, "accent", weight=700, anchor="end", spacing=1))
    b.append(text(W - 28, 80, "FIG 1.0", 10, "accent", weight=600, anchor="end"))
    b.append(text(W - 28, 93, "API · WEB · MOBILE", 10, "soft", anchor="end"))

    # title block
    ty = 262
    b.append(f'<line class="ink-s" x1="12" y1="{ty}" x2="{W - 12}" y2="{ty}" stroke-width="1.5"/>')
    cw = (W - 24) / len(PROFILE["block"])
    for i, (label, value) in enumerate(PROFILE["block"]):
        x = 12 + i * cw
        if i:
            b.append(f'<line class="ink-s" x1="{x}" y1="{ty}" x2="{x}" y2="{H - 12}" stroke-width="1"/>')
        b.append(text(x + 14, ty + 22, label, 10, "soft", spacing=1))
        b.append(text(x + 14, ty + 48, value, 13.5, "ink", "sans", 700))
    return svg(W, H, "".join(b), f"{PROFILE['name']} {PROFILE['surname']}, {PROFILE['role']}")


def link(num, label, value):
    W, H = 216, 52
    b = [f'<rect class="ink-s" x="1" y="1" width="{W - 2}" height="{H - 2}" rx="5" fill="none" stroke-width="1.2"/>',
         f'<rect class="tag" x="10" y="14" width="30" height="24" rx="3"/>',
         text(25, 30, num, 11, "tag-t", weight=700, anchor="middle"),
         text(52, 24, label, 10, "soft", spacing=1.5),
         text(52, 40, value, 12.5, "ink", "sans", 700),
         text(W - 14, 30, "↗", 14, "accent", anchor="end")]
    return svg(W, H, "".join(b), f"{label}: {value}")


def head(num, title, note):
    W, H = 900, 56
    b = [f'<line class="ink-s" x1="0" y1="44" x2="{W}" y2="44" stroke-width="1.5"/>',
         f'<rect class="tag" x="0" y="12" width="96" height="26" rx="3"/>',
         text(48, 30, f"SHEET {num}", 11, "tag-t", weight=700, anchor="middle", spacing=1),
         text(112, 32, title, 20, "ink", "sans", 800, spacing=0.5),
         text(W - 6, 32, note, 11, "soft", anchor="end", spacing=1)]
    return svg(W, H, "".join(b), title)


def card(dwg, title, desc, specs, status, kind):
    W, H = 440, 210
    b = [frame(W, H, 10),
         f'<rect class="tag" x="22" y="24" width="64" height="22" rx="3"/>',
         text(54, 39, dwg, 11, "tag-t", weight=700, anchor="middle"),
         text(W - 24, 39, status, 11, "accent", weight=700, anchor="end", spacing=1),
         text(22, 80, title, 22 if len(title) < 16 else 18, "ink", "sans", 800)]
    for i, ln in enumerate(wrap(desc, 40)[:3]):
        b.append(text(22, 106 + i * 18, ln, 12.5, "soft", "sans"))
    b.append(f'<rect class="ink-s" x="{W - 112}" y="64" width="88" height="88" fill="none" stroke-width="1"/>')
    b.append(f'<line class="soft-s" x1="{W - 68}" y1="58" x2="{W - 68}" y2="158" stroke-width="0.8" stroke-dasharray="3 3"/>')
    b.append(f'<line class="soft-s" x1="{W - 118}" y1="108" x2="{W - 18}" y2="108" stroke-width="0.8" stroke-dasharray="3 3"/>')
    b.append(glyph(kind, W - 100, 76))
    b.append(f'<line class="soft-s" x1="22" y1="170" x2="{W - 22}" y2="170" stroke-width="1" stroke-dasharray="2 4"/>')
    b.append(text(22, 190, specs, 11, "soft"))
    return svg(W, H, "".join(b), f"{title}: {desc}")


def table(title, cols, rows, widths, name):
    W = 900
    rh, top = 34, 40
    H = top + rh * (len(rows) + 1) + 16
    b = [frame(W, H, 8), text(24, 30, title, 11, "soft", spacing=1.5)]
    y = top
    b.append(f'<line class="ink-s" x1="8" y1="{y}" x2="{W - 8}" y2="{y}" stroke-width="1.5"/>')
    x = 24
    for c, w in zip(cols, widths):
        b.append(text(x, y + 22, c, 10, "soft", spacing=1))
        x += w
    y += rh
    b.append(f'<line class="ink-s" x1="8" y1="{y}" x2="{W - 8}" y2="{y}" stroke-width="1"/>')
    for r in rows:
        x = 24
        for i, (cell, w) in enumerate(zip(r, widths)):
            if i == 0:
                b.append(text(x, y + 22, cell, 12, "accent", weight=700))
            elif i == 1:
                b.append(text(x, y + 22, cell, 13, "ink", "sans", 700))
            else:
                b.append(text(x, y + 22, cell, 12.5, "soft", "sans"))
            x += w
        y += rh
        b.append(f'<line class="soft-s" x1="24" y1="{y}" x2="{W - 24}" y2="{y}" stroke-width="0.8" stroke-dasharray="2 4"/>')
    return svg(W, H, "".join(b), name)


STATS_FALLBACK = {"contributions": 5309, "streak": 0, "best": 0, "repos": 30, "public": 24,
                  "stars": 85, "followers": 27, "days": [0] * 30}


def api(url, body=None):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    headers = {"User-Agent": "profile-readme-build"}
    if token:
        headers["Authorization"] = f"bearer {token}"
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.load(r)


def live_stats():
    """Contributions, streaks, repositories, stars and followers. Needs a token for contributions."""
    st = dict(STATS_FALLBACK)
    try:
        user = api("https://api.github.com/users/MedAdemBHA")
        st["followers"], st["public"] = user["followers"], user["public_repos"]
        repos = api("https://api.github.com/users/MedAdemBHA/repos?per_page=100&type=owner")
        st["stars"] = sum(r["stargazers_count"] for r in repos if not r["fork"])
    except Exception as e:
        print("stats: public numbers unavailable:", e)
    try:
        q = """{ user(login: "MedAdemBHA") {
                  repositories(ownerAffiliations: OWNER, isFork: false) { totalCount }
                  contributionsCollection { contributionCalendar { totalContributions
                    weeks { contributionDays { contributionCount } } } } } }"""
        u = api("https://api.github.com/graphql", {"query": q})["data"]["user"]
        st["repos"] = u["repositories"]["totalCount"]
        cal = u["contributionsCollection"]["contributionCalendar"]
        st["contributions"] = cal["totalContributions"]
        days = [d["contributionCount"] for w in cal["weeks"] for d in w["contributionDays"]]
        st["days"] = days[-30:]
        best = run = 0
        for d in days:
            run = run + 1 if d else 0
            best = max(best, run)
        cur = 0
        for d in reversed(days[:-1] if days and not days[-1] else days):
            if not d:
                break
            cur += 1
        st["streak"], st["best"] = cur, best
    except Exception as e:
        print("stats: contributions need GITHUB_TOKEN:", e)
    return st


def stats_sheet(st):
    W, H = 900, 250
    b = [frame(W, H, 8), text(24, 32, "SPECIFICATION SHEET", 11, "soft", spacing=1.5),
         text(W - 24, 32, "UPDATED DAILY", 10, "soft", anchor="end", spacing=1),
         f'<line class="ink-s" x1="8" y1="44" x2="{W - 8}" y2="44" stroke-width="1.5"/>']
    cells = [(f"{st['contributions']:,}", "contributions this year"),
             (f"{st['streak']} d", f"current streak · best {st['best']} d"),
             (f"{st['repos']}", f"projects · {st['public']} public"),
             (f"★ {st['stars']}", "stars on my repositories"),
             (f"{st['followers']}", "followers")]
    cw = (W - 16) / len(cells)
    for i, (num, label) in enumerate(cells):
        x = 8 + i * cw
        if i:
            b.append(f'<line class="ink-s" x1="{x:.1f}" y1="44" x2="{x:.1f}" y2="134" stroke-width="1"/>')
        b.append(f'<g class="rise" style="animation-delay:{0.15 * i:.2f}s">'
                 + text(x + 16, 92, num, 28 if len(num) < 7 else 24, "accent" if i == 0 else "ink", "sans", 800)
                 + text(x + 16, 116, label, 11.5, "soft", "sans") + "</g>")
    b.append(f'<line class="ink-s" x1="8" y1="134" x2="{W - 8}" y2="134" stroke-width="1"/>')
    # last 30 days as a plotted line
    days = st["days"] or [0]
    top = max(days) or 1
    x0, x1, y0, y1 = 40, W - 40, 226, 160
    step = (x1 - x0) / max(1, len(days) - 1)
    pts = [(x0 + i * step, y0 - (y0 - y1) * d / top) for i, d in enumerate(days)]
    path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    b.append(text(24, 152, "LAST 30 DAYS", 10, "soft", spacing=1))
    b.append(text(W - 24, 152, f"PEAK {top} / DAY", 10, "soft", anchor="end", spacing=1))
    b.append(f'<line class="soft-s" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke-width="1"/>')
    b.append(f'<path class="accent-s draw2" pathLength="1400" d="{path}" fill="none" stroke-width="2" stroke-linejoin="round"/>')
    lx, ly = pts[-1]
    b.append(f'<circle class="accent blink" cx="{lx:.1f}" cy="{ly:.1f}" r="4"/>')
    return svg(W, H, "".join(b), f"{st['contributions']} contributions this year, {st['repos']} projects, {st['stars']} stars, {st['followers']} followers")


def stars():
    """Live star counts from the GitHub API, or the fallback numbers when offline."""
    out = dict(STARS_FALLBACK)
    for repo, _ in OPEN_SOURCE:
        try:
            req = urllib.request.Request(f"https://api.github.com/repos/MedAdemBHA/{repo}",
                                         headers={"User-Agent": "profile-readme-build"})
            with urllib.request.urlopen(req, timeout=10) as r:
                out[repo] = json.load(r)["stargazers_count"]
        except Exception:
            pass
    return out


def about():
    W = 900
    lines = []
    for i, note in enumerate(ABOUT, 1):
        for j, ln in enumerate(wrap(note, 92)):
            lines.append((i if j == 0 else None, ln))
    H = 56 + len(lines) * 22 + 20
    b = [frame(W, H, 8), text(24, 32, "GENERAL NOTES", 11, "soft", spacing=1.5),
         f'<line class="ink-s" x1="8" y1="44" x2="{W - 8}" y2="44" stroke-width="1.5"/>']
    y = 70
    for num, ln in lines:
        if num:
            b.append(f'<circle class="ink-s" cx="34" cy="{y - 5}" r="10" fill="none" stroke-width="1.2"/>')
            b.append(text(34, y - 1, str(num), 11, "ink", weight=700, anchor="middle"))
        b.append(text(56, y, ln, 13.5, "ink" if num else "ink", "sans"))
        y += 22
    return svg(W, H, "".join(b), "About me: " + " ".join(ABOUT))


def open_source(star_counts):
    W = 900
    rh, top = 38, 44
    H = top + rh * len(OPEN_SOURCE) + 20
    b = [frame(W, H, 8), text(24, 32, "OPEN-SOURCE REGISTER", 11, "soft", spacing=1.5),
         text(W - 24, 32, "STARS", 11, "soft", anchor="end", spacing=1.5),
         f'<line class="ink-s" x1="8" y1="{top}" x2="{W - 8}" y2="{top}" stroke-width="1.5"/>']
    most = max(star_counts.get(r, 0) for r, _ in OPEN_SOURCE) or 1
    y = top
    for i, (repo, what) in enumerate(OPEN_SOURCE, 1):
        n = star_counts.get(repo, 0)
        b.append(text(24, y + 25, f"OS-{i:02d}", 11, "accent", weight=700))
        b.append(text(92, y + 25, repo, 14, "ink", "sans", 700))
        b.append(text(300, y + 25, what, 12.5, "soft", "sans"))
        bar = 120 * n / most
        b.append(f'<rect class="soft-s" x="{W - 200}" y="{y + 15}" width="120" height="12" fill="none" stroke-width="1"/>')
        if bar:
            b.append(f'<rect class="accent grow" style="animation-delay:{0.2 + i * 0.12:.2f}s" x="{W - 200}" y="{y + 15}" width="{bar:.1f}" height="12"/>')
        b.append(text(W - 24, y + 26, f"★ {n}", 12, "ink", weight=700, anchor="end"))
        y += rh
        b.append(f'<line class="soft-s" x1="24" y1="{y}" x2="{W - 24}" y2="{y}" stroke-width="0.8" stroke-dasharray="2 4"/>')
    return svg(W, H, "".join(b), "Open source: " + ", ".join(f"{r} ({star_counts.get(r, 0)} stars)" for r, _ in OPEN_SOURCE))


def measurements():
    W = 900
    rh = 30
    H = 70 + rh * len(LANGUAGES) + 110
    b = [frame(W, H, 8), text(24, 32, "WHAT I WORK ON MOST", 11, "soft", spacing=1.5),
         text(W - 24, 32, MEASURED.upper(), 10, "soft", anchor="end", spacing=1),
         f'<line class="ink-s" x1="8" y1="44" x2="{W - 8}" y2="44" stroke-width="1.5"/>']
    x0, full = 200, 560
    top = LANGUAGES[0][1]
    # scale ticks
    for t in range(0, 51, 10):
        x = x0 + full * t / top
        b.append(f'<line class="soft-s" x1="{x:.1f}" y1="56" x2="{x:.1f}" y2="{56 + rh * len(LANGUAGES)}" stroke-width="0.6" stroke-dasharray="2 4"/>')
        b.append(text(x, 56 + rh * len(LANGUAGES) + 16, f"{t}%", 10, "soft", anchor="middle"))
    y = 64
    for i, (lang, pct) in enumerate(LANGUAGES):
        b.append(text(24, y + 13, lang, 13, "ink", "sans", 700))
        w = full * pct / top
        cls = "accent" if i == 0 else "ink"
        b.append(f'<rect class="{cls} grow" style="animation-delay:{0.2 + i * 0.12:.2f}s" x="{x0}" y="{y + 2}" width="{w:.1f}" height="14" opacity="{1 if i == 0 else 0.55}"/>')
        b.append(text(x0 + w + 10, y + 14, f"{pct:.1f}%", 11, "ink", weight=700))
        y += rh
    y += 36
    b.append(f'<line class="ink-s" x1="8" y1="{y - 14}" x2="{W - 8}" y2="{y - 14}" stroke-width="1"/>')
    cw = (W - 16) / len(FOCUS)
    for i, (num, label) in enumerate(FOCUS):
        x = 8 + i * cw
        if i:
            b.append(f'<line class="ink-s" x1="{x}" y1="{y - 14}" x2="{x}" y2="{H - 8}" stroke-width="1"/>')
        b.append(text(x + 18, y + 26, num, 26, "accent", "sans", 800))
        b.append(text(x + 18, y + 48, label, 12, "soft", "sans"))
    return svg(W, H, "".join(b), "What I work on most: " + ", ".join(f"{l} {p}%" for l, p in LANGUAGES))


def main():
    OUT.mkdir(exist_ok=True)
    star_counts = stars()
    files = {"hero.svg": hero(),
             "stats.svg": stats_sheet(live_stats()),
             "about.svg": about(),
             "open-source.svg": open_source(star_counts),
             "measurements.svg": measurements(),
             "head-about.svg": head("01", "About", "GENERAL NOTES"),
             "head-projects.svg": head("02", "Selected drawings", "WHAT I BUILD AND RUN"),
             "head-oss.svg": head("03", "Open source", "PUBLIC REPOSITORIES"),
             "head-focus.svg": head("04", "Measurements", "WHAT I WORK ON MOST"),
             "head-stack.svg": head("05", "Bill of materials", "WHAT I BUILD WITH"),
             "head-history.svg": head("06", "Revision history", "WHERE I HAVE BEEN"),
             "stack.svg": table("BILL OF MATERIALS", ["PART NO.", "ASSEMBLY", "COMPONENTS"], STACK, [110, 170, 600], "Tech stack"),
             "history.svg": table("REVISION HISTORY", ["REV", "DATE", "CHANGE"], REVISIONS, [80, 90, 700], "Experience")}
    for num, label, value in LINKS:
        files[f"link-{label.lower()}.svg"] = link(num, label, value)
    for p in PROJECTS:
        files[f"card-{p[1].lower().split()[0]}.svg"] = card(*p)
    for name, content in files.items():
        (OUT / name).write_text(content)
    print(f"wrote {len(files)} images to {OUT}")


if __name__ == "__main__":
    main()
