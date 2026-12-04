import json
import math
import pathlib
from datetime import date
from html import escape

ROOT = pathlib.Path(__file__).resolve().parents[1]
W = 880
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "light": dict(bg="#f6f7f9", card="#ffffff", line="#dde2ea", ink="#141a26", muted="#5b6578",
                  accent="#3b63d6", ok="#1a7f37", wait="#b7791f",
                  ramp=["#eceff4", "#9db4f2", "#6a8de8", "#3b63d6", "#2443a8"]),
    "dark": dict(bg="#10151f", card="#161d2a", line="#283245", ink="#e7ebf2", muted="#97a2b6",
                 accent="#7b9dff", ok="#3fb950", wait="#d29922",
                 ramp=["#1d2533", "#2a4a9c", "#3d69ce", "#6892f2", "#b1c7ff"]),
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
PHONE = ".p{display:none}@media (max-width:560px){.d{display:none}.p{display:inline}}"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(h, body, label, css=""):
    style = f".s{{font-family:{SANS}}}.m{{font-family:{MONO}}}{PHONE}{css}{REDUCED}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'role="img" aria-label="{escape(label)}"><style>{style}</style>{body}</svg>\n')


def t(x, y, s, size, fill, cls="s", weight=400, anchor="start"):
    return (f'<text class="{cls}" x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def layers(desktop, phone):
    return f'<g class="d">{"".join(desktop)}</g><g class="p">{"".join(phone)}</g>'


def box(x, y, w, h, c, fill=None, stroke=None, r=12):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" '
            f'fill="{fill or c["card"]}" stroke="{stroke or c["line"]}" stroke-width="1.5"/>')


def check(x, y, c):
    return (f'<circle cx="{x}" cy="{y}" r="10" fill="{c["ok"]}"/>'
            f'<path d="M{x - 5} {y}l3.5 3.5l6.5-7" fill="none" stroke="{c["card"]}" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def header(c):
    h = 264
    checks = ["lint", "typecheck", "unit", "build", "planted-defects", "qa-review"]
    css = []
    body = [box(1, 1, W - 2, h - 2, c, fill=c["bg"]),
            t(40, 104, "Kane Nguyen", 54, c["ink"], weight=650),
            t(42, 146, "AI-native fullstack engineer", 25, c["muted"]),
            t(42, 182, "Ho Chi Minh City", 25, c["muted"]),
            box(472, 24, 384, 216, c)]
    desktop = [t(492, 56, "poke-life/main · required checks", 17, c["muted"], "m")]
    phone = [t(492, 58, "poke-life/main", 22, c["muted"], "m")]
    for i, name in enumerate(checks):
        y = 74 + 26 * i
        at = 8 + 7 * i
        css.append(f"@keyframes p{i}{{0%,{at}%{{opacity:1}}{at + .5}%,100%{{opacity:0}}}}"
                   f"@keyframes c{i}{{0%,{at}%{{opacity:0}}{at + .5}%,100%{{opacity:1}}}}")
        body.append(f'<g style="animation:p{i} 9s infinite;opacity:0">'
                    f'<circle cx="502" cy="{y + 12}" r="6" fill="none" stroke="{c["wait"]}" stroke-width="3"/></g>')
        body.append(f'<g style="animation:c{i} 9s infinite">{check(502, y + 12, c)}</g>')
        weight = 600 if name == "qa-review" else 400
        desktop.append(t(522, y + 18, name, 17, c["ink"], "m", weight))
        phone.append(t(522, y + 19, name, 22, c["ink"], "m", weight))
    last = 74 + 26 * 5
    desktop.append(t(836, last + 18, "passed at 62ed98c", 15, c["ok"], "m", anchor="end"))
    phone.append(t(836, last + 19, "62ed98c", 22, c["ok"], "m", anchor="end"))
    body.append(layers(desktop, phone))
    label = ("Kane Nguyen, AI-native fullstack engineer, Ho Chi Minh City. Required checks on poke-life main: "
             "lint, typecheck, unit, build, planted-defects and qa-review, passed at 62ed98c.")
    return svg(h, "".join(body), label, "".join(css))


def cells(days):
    offset = (date.fromisoformat(days[0]["date"]).weekday() + 1) % 7
    for i, day in enumerate(days):
        col, row = divmod(offset + i, 7)
        yield col, row, day


def stats(c, s):
    h = 560
    tiles = [("Contributions", s["contributions"]), ("Commits", s["commits"]),
             ("Pull requests", s["pull_requests"]), ("Reviews", s["reviews"])]
    body, desktop, phone = [], [], []
    for i, (label, value) in enumerate(tiles):
        x = i * 224
        body += [box(x + 1, 1, 206, 118, c), t(x + 22, 98, f"{value:,}", 50, c["ink"], weight=650)]
        desktop.append(t(x + 22, 40, label, 20, c["muted"]))
        phone.append(t(x + 22, 42, label, 24, c["muted"]))
    if s["private_visible"]:
        scope = "Last 12 months, private repos included"
    elif s["private_hidden"]:
        scope = f"Last 12 months, {s['private_hidden']:,} private contributions included"
    else:
        scope = "Last 12 months, public repos only"
    streak, longest = s["streak"], s["longest_streak"]
    desktop += [t(2, 152, scope, 18, c["muted"]),
                t(W - 2, 152, f"Streak {streak} days · longest {longest}", 18, c["muted"], anchor="end")]
    phone += [t(2, 154, scope, 22, c["muted"]),
              t(W - 2, 154, f"Streak {streak} · best {longest}", 22, c["muted"], anchor="end")]

    grid = list(cells(s["days"]))
    cols = grid[-1][0] + 1
    pitch, size = 15, 12
    x0, y0 = (W - (cols * pitch - 3)) / 2, 236
    body.append(box(1, 172, W - 2, 214, c))
    desktop.append(t(22, 204, "Contribution calendar", 18, c["ink"], weight=600))
    phone.append(t(22, 206, "Contribution calendar", 22, c["ink"], weight=600))
    lx = W - 22 - 5 * 16 - 44
    body += [f'<rect x="{lx + 16 * k}" y="{192}" width="12" height="12" rx="2" fill="{c["ramp"][k]}"/>'
             for k in range(5)]
    desktop += [t(lx - 8, 204, "Less", 14, c["muted"], anchor="end"), t(lx + 84, 204, "More", 14, c["muted"])]
    phone += [t(lx - 8, 205, "Less", 20, c["muted"], anchor="end"), t(lx + 84, 205, "More", 20, c["muted"])]
    for col, row, day in grid:
        if day["date"].endswith("-01") and col <= cols - 3:
            month = MONTHS[int(day["date"][5:7]) - 1]
            desktop.append(t(x0 + col * pitch, y0 - 8, month, 14, c["muted"]))
            phone.append(t(x0 + col * pitch, y0 - 7, month, 20, c["muted"]))
        body.append(f'<rect x="{x0 + col * pitch:g}" y="{y0 + row * pitch}" width="{size}" height="{size}" '
                    f'rx="2" fill="{c["ramp"][day["level"]]}"/>')
    month, peak = s["busiest_month"]
    pc = [col for col, row, day in grid if day["date"].startswith(month)]
    bx0, bx1, by = x0 + min(pc) * pitch, x0 + max(pc) * pitch + size, y0 + 7 * pitch + 8
    body.append(f'<path d="M{bx0:g} {by - 5}v5h{bx1 - bx0:g}v-5" fill="none" stroke="{c["accent"]}" stroke-width="2"/>')
    peak_label = f"{MONTHS[int(month[5:]) - 1]} {month[:4]} · {peak:,}"
    desktop.append(t(bx1, by + 24, peak_label, 16, c["accent"], "m", 600, "end"))
    phone.append(t(bx1, by + 26, peak_label, 22, c["accent"], "m", 600, "end"))

    body.append(box(1, 404, W - 2, 154, c))
    desktop.append(t(22, 436, "Languages by commits", 18, c["ink"], weight=600))
    phone.append(t(22, 438, "Languages by commits", 22, c["ink"], weight=600))
    langs = s["languages"]
    scale = max(10, math.ceil(max((p for _, p in langs), default=0) / 10) * 10)
    if not langs:
        desktop.append(t(22, 475, "No language data for this period", 17, c["muted"]))
        phone.append(t(22, 477, "No language data for this period", 22, c["muted"]))
    for i, (name, pct) in enumerate(langs):
        col, row = divmod(i, 3)
        x, y = 22 + 430 * col, 470 + 30 * row
        body.append(f'<rect x="{x + 128}" y="{y - 7}" width="200" height="10" rx="5" fill="{c["ramp"][0]}"/>')
        body.append(f'<rect x="{x + 128}" y="{y - 7}" width="{max(10, 200 * pct / scale):.1f}" height="10" rx="5" '
                    f'fill="{c["accent"]}"/>')
        desktop += [t(x, y + 5, name, 17, c["ink"]), t(x + 398, y + 5, f"{pct:.1f}%", 16, c["muted"], "m", anchor="end")]
        phone += [t(x, y + 6, name, 22, c["ink"]), t(x + 398, y + 6, f"{pct:.1f}%", 20, c["muted"], "m", anchor="end")]
    body.append(layers(desktop, phone))
    label = (f"{scope}: {s['contributions']:,} contributions, {s['commits']:,} commits, "
             f"{s['pull_requests']} pull requests, {s['reviews']} reviews. Streak {streak} days. "
             f"Busiest month {month} with {peak:,}. Languages by commits: "
             + ", ".join(f"{n} {p}%" for n, p in langs) + ".")
    return svg(h, "".join(body), label)


def pipeline(c):
    h = 292
    nodes = [("Brief", "one issue,", "its checks", "one issue", "coordinator", "coordinator"),
             ("Build", "Claude Code,", "own worktree", "Claude Code", "builder agent", "builder"),
             ("CI", "lint, tests,", "planted bugs", "lint, tests", "GitHub Actions", "Actions"),
             ("Review", "Opus 5.5,", "fresh clone", "Opus 5.5", "QA agent", "QA agent"),
             ("Merge", "green CI +", "qa-review", "qa-review", "coordinator", "coordinator")]
    nw, gap, top, nh = 152, 22, 64, 116
    x0 = (W - 5 * nw - 4 * gap) / 2
    cx = [x0 + i * (nw + gap) + nw / 2 for i in range(5)]
    mid = top + nh / 2
    body, desktop, phone = [box(1, 1, W - 2, h - 2, c, fill=c["bg"])], [], []
    for i, (name, a, b, short, who, who_short) in enumerate(nodes):
        body.append(box(cx[i] - nw / 2, top, nw, nh, c, stroke=c["ok"] if i == 4 else None))
        desktop += [t(cx[i], top - 14, who, 15, c["muted"], "m", anchor="middle"),
                    t(cx[i], top + 38, name, 24, c["ink"], weight=650, anchor="middle"),
                    t(cx[i], top + 70, a, 16, c["muted"], "m", anchor="middle"),
                    t(cx[i], top + 94, b, 16, c["muted"], "m", anchor="middle")]
        phone += [t(cx[i], top - 14, who_short, 21, c["muted"], "m", anchor="middle"),
                  t(cx[i], top + 48, name, 30, c["ink"], weight=650, anchor="middle"),
                  t(cx[i], top + 90, short, 21, c["muted"], "m", anchor="middle")]
        if i < 4:
            ax = cx[i] + nw / 2 + 3
            body.append(f'<path d="M{ax:g} {mid}h{gap - 8}" stroke="{c["muted"]}" stroke-width="2"/>'
                        f'<path d="M{ax + gap - 6:g} {mid}l-7 -5v10z" fill="{c["muted"]}"/>')
    track, ly = top + nh + 20, top + nh + 52
    body.append(f'<path d="M{cx[3]:g} {top + nh}V{ly}H{cx[1]:g}V{top + nh + 10}" fill="none" '
                f'stroke="{c["accent"]}" stroke-width="2" stroke-dasharray="6 5"/>'
                f'<path d="M{cx[1]:g} {top + nh + 2}l-6 9h12z" fill="{c["accent"]}"/>')
    desktop.append(t((cx[1] + cx[3]) / 2, ly + 28, "changes requested: fix, show red then green, review again",
                     16, c["accent"], "m", anchor="middle"))
    phone.append(t((cx[1] + cx[3]) / 2, ly + 30, "changes requested: fix, review again",
                   22, c["accent"], "m", anchor="middle"))
    body.append(layers(desktop, phone))
    pts = [(cx[1], track), (cx[2], track), (cx[3], track), (cx[3], ly), (cx[1], ly), (cx[1], track),
           (cx[2], track), (cx[3], track), (cx[4], track)]
    base = pts[-1]
    times = [0, 10, 20, 26, 40, 46, 56, 66, 78]
    frames = "".join(f"{tt}%{{transform:translate({x - base[0]:g}px,{y - base[1]:g}px);opacity:1}}"
                     for tt, (x, y) in zip(times, pts))
    css = (f"@keyframes tok{{{frames}92%{{transform:translate(0,0);opacity:1}}100%{{transform:translate(0,0);opacity:0}}}}"
           ".tok{animation:tok 10s linear infinite}")
    body.append(f'<g class="tok"><rect x="{base[0] - 20:g}" y="{base[1] - 12}" width="40" height="24" rx="12" '
                f'fill="{c["accent"]}"/>{t(base[0], base[1] + 6, "PR", 15, c["card"], "m", 700, "middle")}</g>')
    label = ("How I ship with agents: a coordinator agent writes a brief, a Claude Code builder agent works in its own worktree, "
             "GitHub Actions runs lint, tests and planted bugs, a separate Opus 5.5 QA agent reviews in a fresh clone, "
             "and the coordinator merges only on green CI plus the qa-review status. Requested changes loop back to the builder.")
    return svg(h, "".join(body), label, css)


def stack(c):
    groups = [
        ("Agents & QA", ["Claude Code · Opus 5.5", "Orca worktrees · skills", "planted-defect evals",
                         "golden sets · gitleaks"],
         ["Claude Code · Orca", "Opus 5.5 · skills", "planted defects", "golden sets"]),
        ("Languages", ["TypeScript · JavaScript", "C# · Rust · Go", "Python · Shell"],
         ["TypeScript", "JavaScript · C#", "Rust · Go", "Python · Shell"]),
        ("Frontend", ["React · Next.js", "React Query · Zustand", "Tailwind · HTML5 Canvas"],
         ["React · Next.js", "React Query", "Zustand · Tailwind", "HTML5 Canvas"]),
        ("Backend & data", ["NestJS · GraphQL", "WebSockets · REST", "PostgreSQL · MongoDB", "Redis"],
         ["NestJS · GraphQL", "WebSockets · REST", "PostgreSQL", "MongoDB · Redis"]),
        ("Cloud & DevOps", ["AWS (SAA-C03)", "Docker · Nginx", "Cloudflare · Actions", "Grafana · Prometheus"],
         ["AWS (SAA-C03)", "Docker · Nginx", "Cloudflare · Actions", "Grafana · Prometheus"]),
        ("Games", ["Unity 6 · C#", "macroquad · Rust", "WebAssembly · WebGPU"],
         ["Unity 6 · C#", "macroquad · Rust", "WebAssembly", "WebGPU"]),
    ]
    cw, gap, ch = 280, 20, 186
    h = 2 * ch + gap
    body, desktop, phone = [], [], []
    for i, (title, items, short) in enumerate(groups):
        r, col = divmod(i, 3)
        x, y = col * (cw + gap), r * (ch + gap)
        body.append(box(x + 1, y + 1, cw - 2, ch - 2, c))
        desktop.append(t(x + 22, y + 38, title.upper(), 15, c["accent"], "m", 600))
        desktop += [t(x + 22, y + 74 + 28 * k, item, 19, c["ink"]) for k, item in enumerate(items)]
        phone.append(t(x + 22, y + 40, title.upper(), 20, c["accent"], "m", 600))
        phone += [t(x + 22, y + 76 + 29 * k, item, 22, c["ink"]) for k, item in enumerate(short)]
    body.append(layers(desktop, phone))
    label = "Stack. " + " ".join(f"{g}: {', '.join(items)}." for g, items, _ in groups)
    return svg(h, "".join(body), label)


def main():
    s = json.loads((ROOT / "stats.json").read_text(encoding="utf-8"))
    for theme, c in THEMES.items():
        for name, content in [("header", header(c)), ("stats", stats(c, s)), ("pipeline", pipeline(c)),
                              ("stack", stack(c))]:
            (ROOT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")
            print(f"{name}-{theme}.svg: {len(content)} bytes")


if __name__ == "__main__":
    sample = json.loads((ROOT / "stats.json").read_text(encoding="utf-8"))
    assert "No language data" in stats(THEMES["light"], {**sample, "languages": []})
    assert "No language data" not in stats(THEMES["light"], {**sample, "languages": [["Rust", 0.0]]})
    main()
