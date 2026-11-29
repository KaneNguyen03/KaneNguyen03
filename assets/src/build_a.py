"""Builds the pixel-art SVGs for README variant A ("Title screen").

Run: python3 assets/src/build_a.py  (writes into assets/a/)
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pixelfont import sprite_path, text_path, text_width  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent / "a"
W = 880

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"

RABBIT = [
    "..ww....ww..",
    "..wp....pw..",
    "..wp....pw..",
    "..wwwwwwww..",
    ".wwwwwwwwww.",
    ".wwewwwwewn.",
    ".wwwwnnwwww.",
    ".wwwwwwwwww.",
    "..wwwwwwww..",
    ".wwwwwwwwww.",
    ".ww.wwww.ww.",
]
KANE = [
    "...hhhhhh...",
    "..hhhhhhhh..",
    "..hsssssss..",
    "..sesssses..",
    "..ssssssss..",
    "...ssmmss...",
    "..cccccccc..",
    ".cccccccccc.",
    ".cccccccccc.",
    ".ss.cccc.ss.",
    "....ll.ll...",
    "....ll.ll...",
]
BOT = [
    ".....aa.....",
    ".....aa.....",
    "..mmmmmmmm..",
    "..meemmeem..",
    "..mmmmmmmm..",
    "..mmnnnnmm..",
    "...mmmmmm...",
    ".mmmmmmmmmm.",
    ".m.mmmmmm.m.",
    ".m.mmmmmm.m.",
    "...mm..mm...",
    "...mm..mm...",
]
QA = [
    "............",
    "..mmmmmmmm..",
    ".mmmmmmmmmm.",
    ".mvvvvvvvvm.",
    ".mvvvvvvvvm.",
    ".mmmmmmmmmm.",
    "...mmmmmm...",
    ".mmmmmmmmmm.",
    ".m.mmmmmm.m.",
    ".m.mmmmmm.m.",
    "...mm..mm...",
    "...mm..mm...",
]
FLAG = [
    ".pfffffff...",
    ".pffffffff..",
    ".pfffffff...",
    ".pffffffff..",
    ".p..........",
    ".p..........",
    ".p..........",
    ".p..........",
    ".p..........",
    "ppp.........",
    "............",
    "............",
]
JOYSTICK = [
    "....rrrr....",
    "...rrrrrr...",
    "...rrrrrr...",
    "....rrrr....",
    ".....kk.....",
    ".....kk.....",
    ".....kk.....",
    "..bbbbbbbb..",
    ".bbbbbbbbbb.",
    ".bybbbbbbgb.",
    ".bbbbbbbbbb.",
    "............",
]
WRENCH = [
    "........kk..",
    ".......k..k.",
    "........k.k.",
    ".......kkkk.",
    "......kkk...",
    ".....kkk....",
    "....kkk.....",
    "...kkk......",
    "..kkk.......",
    ".kkk........",
    ".kk.........",
    "............",
]
SCROLL = [
    "............",
    ".ssssssssss.",
    ".s........s.",
    ".s.kkkkkk.s.",
    ".s........s.",
    ".s.kkkk...s.",
    ".s........s.",
    ".s.kkkkkk.s.",
    ".s........s.",
    ".ssssssssss.",
    "............",
    "............",
]
HEART = [
    "............",
    "..rr....rr..",
    ".rrrr..rrrr.",
    ".rrrrrrrrrr.",
    ".rrrrrrrrrr.",
    "..rrrrrrrr..",
    "...rrrrrr...",
    "....rrrr....",
    ".....rr.....",
    "............",
    "............",
    "............",
]


def sprite(rows, x, y, px, colors):
    return "".join(
        f'<path fill="{col}" d="{sprite_path(rows, x, y, px, ch)}"/>' for ch, col in colors.items()
    )


def text(s, x, y, px, fill, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<path{c} fill="{fill}" d="{text_path(s, x, y, px)}"/>'


def svg(h, body, css="", label=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
        f'role="img" aria-label="{label}" shape-rendering="crispEdges">'
        f"<style>{css}{REDUCED}</style>{body}</svg>\n"
    )


def pixel_disc(cx, cy, r, px):
    rows = []
    n = int(r * 2 / px)
    for j in range(n):
        row = ""
        for i in range(n):
            dx = (i + 0.5) * px - r
            dy = (j + 0.5) * px - r
            row += "o" if dx * dx + dy * dy <= r * r else "."
        rows.append(row)
    return rows, cx - r, cy - r


def title(theme):
    dark = theme == "dark"
    bg = "#17132f" if dark else "#fbf1dc"
    bg2 = "#2a2258" if dark else "#f6dfb4"
    ink = "#f6ebcf" if dark else "#2b2140"
    accent = "#f2a65a" if dark else "#b8432f"
    sub = "#b9b0e8" if dark else "#5b4a7a"
    moon = "#f4e4b0" if dark else "#f2b84b"
    leaf = "#3f7a4a" if dark else "#5c9b5a"
    leaf2 = "#2f5e3a" if dark else "#3f7a4a"
    star = "#f6ebcf" if dark else "#e3c48e"

    h = 400
    css = (
        "@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}"
        ".s{animation:tw 3s steps(3) infinite}"
        "@keyframes bl{0%,59%{opacity:1}60%,100%{opacity:.3}}"
        ".b{animation:bl 1.2s steps(1) infinite}"
        "@keyframes hop{0%,60%,100%{transform:translateY(0)}70%{transform:translateY(-20px)}"
        "80%{transform:translateY(-28px)}90%{transform:translateY(-12px)}}"
        ".r{animation:hop 2.4s steps(6) infinite}"
    )
    body = [
        f'<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{h}">'
        f'<stop offset="0" stop-color="{bg}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>'
        f'<clipPath id="c"><rect width="{W}" height="{h}" rx="16"/></clipPath></defs><g clip-path="url(#c)">',
        f'<rect width="{W}" height="{h}" fill="url(#g)"/>',
    ]
    stars = [(40, 30), (300, 40), (420, 22), (520, 60), (610, 30), (830, 150), (470, 130),
             (800, 40), (650, 170), (360, 290), (580, 250), (770, 240), (240, 20), (150, 50)]
    for k, (sx, sy) in enumerate(stars):
        body.append(
            f'<rect class="s" style="animation-delay:{(k % 5) * 0.6:.1f}s" x="{sx}" y="{sy}" '
            f'width="4" height="4" fill="{star}"/>'
        )
    rows, mx, my = pixel_disc(730, 96, 52, 8)
    body.append(sprite(rows, mx, my, 8, {"o": moon}))
    if dark:
        body.append(sprite(rows, mx + 22, my - 10, 8, {"o": "url(#g)"}))  # crescent bite
    # tea bushes along the ground
    for i in range(0, W, 40):
        hh = 24 + (i * 7 % 3) * 8
        body.append(f'<rect x="{i}" y="{h - hh}" width="40" height="{hh}" fill="{leaf if (i // 40) % 2 else leaf2}"/>')
    body.append(f'<rect y="{h - 16}" width="{W}" height="16" fill="{leaf2}"/>')

    body.append(text("KANE NGUYEN", 56, 70, 8, ink))
    body.append(text("AI-NATIVE FULLSTACK ENGINEER", 56, 150, 4, accent))
    body.append(text("I DIRECT CODING AGENTS.", 56, 196, 4, sub))
    body.append(text("A SEPARATE AGENT REVIEWS.", 56, 236, 4, sub))
    body.append(text("> PRESS START", 56, 290, 4, ink, "b"))
    body.append(
        f'<g class="r" style="transform-box:fill-box">'
        + sprite(RABBIT, 700, h - 16 - 44 - 30, 4,
                 {"w": "#fffaf0", "p": "#f3a6b6", "e": "#2b2140", "n": "#f3a6b6"})
        + "</g></g>"
    )
    label = "Kane Nguyen. AI-native Fullstack Engineer. I direct coding agents. A separate agent reviews."
    return svg(h, "".join(body), css, label)


CHIP_BG = "#221c42"
CHIP_EDGE = "#f2a65a"
CREAM = "#f6ebcf"


def strip(tag, name, icon, colors, label):
    h = 80
    body = [
        f'<rect x="2" y="2" width="{W - 4}" height="{h - 4}" rx="10" fill="{CHIP_BG}" '
        f'stroke="{CHIP_EDGE}" stroke-width="4"/>',
        sprite(icon, 24, 16, 4, colors),
        text(tag, 92, 26, 4, CHIP_EDGE),
        text(name, 92 + text_width(tag, 4) + 24, 26, 4, CREAM),
    ]
    return svg(h, "".join(body), "", label)


def party():
    h = 350
    nodes = [
        ("KANE", "DIRECTS", KANE, {"h": "#3b2a1e", "s": "#f2c9a0", "e": "#2b2140", "m": "#b8432f",
                        "c": "#5b8def", "l": "#2b2140"}),
        ("BUILD", "AGENTS", BOT, {"a": CHIP_EDGE, "m": "#8fd3a8", "e": "#17132f", "n": "#17132f"}),
        ("REVIEW", "OPUS", QA, {"m": "#c9b6ff", "v": "#17132f"}),
        ("MAIN", "MERGE", FLAG, {"p": CREAM, "f": "#8fd3a8"}),
    ]
    col = W / 4
    body = [
        f'<rect x="2" y="2" width="{W - 4}" height="{h - 4}" rx="10" fill="{CHIP_BG}" '
        f'stroke="{CHIP_EDGE}" stroke-width="4"/>'
    ]
    for i, (name, sub, rows, colors) in enumerate(nodes):
        cx = col * i + col / 2
        body.append(sprite(rows, cx - 36, 56, 6, colors))
        body.append(text(name, cx - text_width(name, 4) / 2, 156, 4, CREAM))
        body.append(text(sub, cx - text_width(sub, 4) / 2, 194, 4, "#b9b0e8"))
        if i < 3:
            for d in range(int(cx + 52), int(cx + col - 52), 16):
                body.append(f'<rect x="{d}" y="96" width="8" height="4" fill="{CHIP_EDGE}"/>')
    # second builder behind the first
    body.insert(1, sprite(BOT, col * 1.5 - 36 + 18, 46, 6, {"a": "#6a5fb0", "m": "#4f7a64",
                                                         "e": "#17132f", "n": "#17132f"}))
    # moving PR packet from builders to QA, and an "OK" one from QA to main
    css = (
        "@keyframes mv{0%{transform:translateX(0);opacity:0}10%{opacity:1}90%{opacity:1}"
        "100%{transform:translateX(96px);opacity:0}}"
        ".p1{animation:mv 2.4s steps(8) infinite}.p2{animation:mv 2.4s steps(8) 1.2s infinite}"
    )
    x1 = col * 1.5 + 50
    body.append(f'<g class="p1"><rect x="{x1}" y="80" width="56" height="36" fill="{CREAM}"/>'
                + text("PR", x1 + 6, 84 + 0, 4, CHIP_BG) + "</g>")
    x2 = col * 2.5 + 50
    body.append(f'<g class="p2"><rect x="{x2}" y="80" width="56" height="36" fill="#8fd3a8"/>'
                + text("OK", x2 + 6, 84, 4, CHIP_BG) + "</g>")
    # fix loop: QA back to builders
    y = 256
    a, b = col * 1.5, col * 2.5
    body.append(f'<rect x="{a}" y="{y}" width="{b - a}" height="4" fill="#c9b6ff"/>')
    body.append(f'<rect x="{a}" y="232" width="4" height="{y - 228}" fill="#c9b6ff"/>')
    body.append(f'<rect x="{b - 4}" y="232" width="4" height="{y - 228}" fill="#c9b6ff"/>')
    body.append(f'<path fill="#c9b6ff" d="M{a - 8} 240h20l-10 -12z"/>')
    body.append(text("NOT YET? FIX AND RETRY", (a + b) / 2 - text_width("NOT YET? FIX AND RETRY", 4) / 2,
                     270, 4, "#c9b6ff"))
    body.append(text("MERGE NEEDS GREEN CI + QA PASS", W / 2 - text_width(
        "MERGE NEEDS GREEN CI + QA PASS", 4) / 2, 310, 4, CHIP_EDGE))
    label = ("Kane briefs builder agents. Builders open a pull request. A separate Claude Opus QA agent "
             "reviews it. Changes go back to the builders. Main only takes a merge with green CI and a QA pass.")
    return svg(h, "".join(body), css, label)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        "title-dark.svg": title("dark"),
        "title-light.svg": title("light"),
        "stage-arcade.svg": strip("1-1", "NEON ARCADE", JOYSTICK,
                                  {"r": "#e8566c", "k": CREAM, "b": "#5b8def", "y": "#f2c94c", "g": "#8fd3a8"},
                                  "Stage 1-1: Neon Arcade"),
        "stage-rabbit.svg": strip("1-2", "MOON RABBIT TEA GARDEN", RABBIT,
                                  {"w": "#fffaf0", "p": "#f3a6b6", "e": "#2b2140", "n": "#f3a6b6"},
                                  "Stage 1-2: Moon Rabbit Tea Garden"),
        "stage-upstream.svg": strip("BONUS", "UPSTREAM FIX", WRENCH, {"k": CREAM},
                                    "Bonus stage: upstream fix"),
        "stage-party.svg": strip("PARTY", "HOW I PLAY", BOT,
                                 {"a": CHIP_EDGE, "m": "#8fd3a8", "e": "#17132f", "n": "#17132f"},
                                 "Party: how I play"),
        "party.svg": party(),
        "stage-save.svg": strip("SAVE", "PREVIOUS RUNS", SCROLL, {"s": CREAM, "k": CHIP_EDGE},
                                "Save file: previous runs"),
        "stage-continue.svg": strip("CONTINUE?", "PLAYER 2", HEART, {"r": "#e8566c"},
                                    "Continue? Player 2"),
    }
    for name, content in files.items():
        (OUT / name).write_text(content)
        print(f"{name}: {len(content)} bytes")


if __name__ == "__main__":
    main()
