"""Refresh the generated parts of the profile README from the daily-projects table.

Generated, between markers in README.md:
  * latest: the six newest projects
  * areas:  every project, grouped by area in collapsible sections

Generated images in assets/ (light and dark): a stats strip and an activity chart.

Nothing is written if a link does not work or the table cannot be read. Files are only rewritten when their
content changes. All dates are relative to the newest project, so the output does not change on days with no
new project.
"""

from __future__ import annotations

import re
import sys
import urllib.request
from collections import Counter
from datetime import date, timedelta
from html import escape
from pathlib import Path

OWNER = "Atharv1414"
SOURCE = f"https://raw.githubusercontent.com/{OWNER}/daily-projects/main/README.md"
TREE = f"https://github.com/{OWNER}/daily-projects/tree/main/"
START, END = "<!-- latest:start -->", "<!-- latest:end -->"
SHOW = 6
DAYS = 30

ROW = re.compile(
    r"^\|\s*(\d{3})\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|"
    r"\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$",
    re.M,
)

# Areas in display order. A role goes to the first area whose words it contains.
AREAS = [
    ("Business analysis", ("Business",)),
    ("AI and machine learning", ("Agentic", "AI Engineer", "Machine Learning")),
    ("Data analysis", ("Data Analyst",)),
    ("Data engineering", ("Data Engineer",)),
    ("BI and dashboards", ("BI ",)),
    ("Front-end", ("Front-End",)),
    ("Software engineering", ("Software",)),
]
OTHER = "Other"

THEMES = {
    "light": {"bg": "#f3f6f9", "card": "#ffffff", "line": "#dde4ea", "ink": "#14202b", "ink2": "#4a5a68",
              "ink3": "#7a8996", "accent": "#1f5fa8", "track": "#e6ecf1"},
    "dark": {"bg": "#141c24", "card": "#1b252f", "line": "#2a3642", "ink": "#eef3f7", "ink2": "#a7b5c1",
             "ink3": "#7d8b97", "accent": "#6fb1f2", "track": "#24303b"},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


# ------------------------------------------------------------------ reading


def parse(markdown: str) -> list[dict]:
    rows = [
        {"n": int(n), "date": date.fromisoformat(d), "title": re.sub(r"^\W+", "", title).strip(),
         "folder": folder.strip("./"), "role": role, "stack": stack}
        for n, d, title, folder, role, stack in ROW.findall(markdown)
    ]
    numbers = [r["n"] for r in rows]
    if not rows or len(set(numbers)) != len(numbers):
        raise ValueError("the projects table is missing or has repeated numbers")
    return sorted(rows, key=lambda r: r["n"])


def area(role: str) -> str:
    for name, words in AREAS:
        if any(w in role + " " for w in words):
            return name
    return OTHER


def short_stack(stack: str, limit: int = 64, items: int = 3) -> str:
    """The first few tools, without bracketed detail, never cut inside a word."""
    plain = re.sub(r"\s*\([^()]*\)", "", stack)
    parts = [p.strip() for p in re.split(r"[,;:]", plain) if p.strip()]
    out = parts[0]
    for p in parts[1:items]:
        if len(out) + len(p) + 2 > limit:
            break
        out += f", {p}"
    return out


def stats(rows: list[dict]) -> dict:
    last = max(r["date"] for r in rows)
    first = min(r["date"] for r in rows)
    week = [r for r in rows if r["date"] > last - timedelta(days=7)]
    return {
        "projects": len(rows),
        "areas": len({area(r["role"]) for r in rows}),
        "days": (last - first).days + 1,
        "week": len(week),
        "first": first,
        "last": last,
    }


def _day(d: date) -> str:
    return f"{d.day} {d:%b %Y}"


# ------------------------------------------------------------------ markdown


def render(rows: list[dict]) -> str:
    latest = list(reversed(rows))[:SHOW]
    n_areas = len({area(r["role"]) for r in rows})
    lines = ["| Added | Project | Role | Built with |", "|---|---|---|---|"]
    lines += [
        f"| {_day(r['date'])} | [{r['title']}]({TREE}{r['folder']}) "
        f"| {r['role']} | {short_stack(r['stack'])} |" for r in latest]
    count = f"{len(rows)} project{'s' if len(rows) != 1 else ''}"
    areas = f"{n_areas} area{'s' if n_areas != 1 else ''}"
    lines += ["", f"{count} so far, covering {areas}."]
    return "\n".join(lines)


def render_areas(rows: list[dict]) -> str:
    """Every project, newest first, in one collapsible section per area."""
    groups: dict[str, list[dict]] = {}
    for r in reversed(rows):
        groups.setdefault(area(r["role"]), []).append(r)
    order = [name for name, _ in AREAS] + [OTHER]
    out = []
    for name in order:
        items = groups.get(name)
        if not items:
            continue
        out += [
            "<details>",
            f"<summary><b>{name}</b> · {len(items)} project{'s' if len(items) != 1 else ''}</summary>",
            "",
            "| # | Project | Built with | Added |",
            "|---|---|---|---|",
        ]
        out += [
            f"| {r['n']:03d} | [{r['title']}]({TREE}{r['folder']}) | {short_stack(r['stack'])} | {_day(r['date'])} |"
            for r in items
        ]
        out += ["", "</details>"]
    return "\n".join(out)


def replace(readme: str, body: str, start: str = START, end: str = END) -> str:
    if readme.count(start) != 1 or readme.count(end) != 1 or readme.index(start) > readme.index(end):
        raise ValueError("the README must contain the two markers once each, in order")
    head, rest = readme.split(start)
    return f"{head}{start}\n{body}\n{end}{rest.split(end)[1]}"


def marker(name: str) -> tuple[str, str]:
    return f"<!-- {name}:start -->", f"<!-- {name}:end -->"


# ------------------------------------------------------------------ images


def _svg(w: int, h: int, label: str, body: str, t: dict) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
        f'aria-label="{escape(label)}">\n<title>{escape(label)}</title>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{t["bg"]}"/>\n'
        f'<g font-family="{FONT}">\n{body}</g>\n</svg>\n'
    )


def svg_stats(s: dict, theme: str) -> str:
    t = THEMES[theme]
    cards = [
        (str(s["projects"]), "projects built and tested"),
        (str(s["areas"]), "areas of work, from analysis to C++"),
        (str(s["days"]), f"days building, since {_day(s['first'])}"),
        (str(s["week"]), "new in the last 7 days"),
    ]
    w, h, gap, pad = 1200, 132, 16, 20
    cw = (w - 2 * pad - 3 * gap) / 4
    body = []
    for i, (value, label) in enumerate(cards):
        x = pad + i * (cw + gap)
        body.append(
            f'<rect x="{x:.0f}" y="{pad}" width="{cw:.0f}" height="{h - 2 * pad}" rx="10" fill="{t["card"]}" '
            f'stroke="{t["line"]}"/>\n'
            f'<text x="{x + 22:.0f}" y="{pad + 50}" font-size="34" font-weight="700" fill="{t["ink"]}">{value}</text>\n'
            f'<text x="{x + 22:.0f}" y="{pad + 76}" font-size="15" fill="{t["ink2"]}">{escape(label)}</text>\n'
        )
    label = (f"{s['projects']} projects across {s['areas']} areas over {s['days']} days; "
             f"{s['week']} in the last 7 days")
    return _svg(w, h, label, "".join(body), t)


def svg_activity(rows: list[dict], theme: str) -> str:
    """Left: projects per day for the last 30 days. Right: projects by area."""
    t = THEMES[theme]
    last = max(r["date"] for r in rows)
    first = max(min(r["date"] for r in rows), last - timedelta(days=DAYS - 1))
    days = [first + timedelta(days=i) for i in range((last - first).days + 1)]
    per_day = Counter(r["date"] for r in rows)
    by_area = Counter(area(r["role"]) for r in rows)
    w, h = 1200, 300
    body = []

    # per-day bars
    x0, y0, cw, ch = 40, 70, 640, 170
    top = max(4, max(per_day[d] for d in days))
    body.append(f'<text x="{x0}" y="44" font-size="17" font-weight="650" fill="{t["ink"]}">Projects per day</text>')
    body.append(f'<text x="{x0 + 150}" y="44" font-size="14" fill="{t["ink2"]}">last {len(days)} days to '
                f'{_day(last)}</text>')
    for v in range(0, top + 1, 2 if top > 4 else 1):
        y = y0 + ch - ch * v / top
        body.append(f'<line x1="{x0 + 22}" x2="{x0 + cw}" y1="{y:.1f}" y2="{y:.1f}" stroke="{t["line"]}"/>')
        body.append(f'<text x="{x0 + 12}" y="{y + 4:.1f}" font-size="12" fill="{t["ink3"]}" '
                    f'text-anchor="end">{v}</text>')
    step = (cw - 30) / len(days)
    bw = max(4, min(28, step - 6))
    for i, d in enumerate(days):
        v = per_day[d]
        x = x0 + 30 + i * step
        if v:
            bh = ch * v / top
            body.append(
                f'<path d="M{x:.1f} {y0 + ch:.1f} V{y0 + ch - bh + 4:.1f} q0 -4 4 -4 h{bw - 8:.1f} q4 0 4 4 '
                f'V{y0 + ch:.1f} Z" fill="{t["accent"]}"><title>{_day(d)}: {v} project'
                f'{"s" if v != 1 else ""}</title></path>'
            )
        if i % 7 == (len(days) - 1) % 7:
            body.append(f'<text x="{x + bw / 2:.1f}" y="{y0 + ch + 22}" font-size="12" fill="{t["ink3"]}" '
                        f'text-anchor="middle">{d.day} {d:%b}</text>')

    # by-area bars
    ax, aw = 740, 420
    body.append(f'<text x="{ax}" y="44" font-size="17" font-weight="650" fill="{t["ink"]}">By area</text>')
    names = [n for n, _ in AREAS] + [OTHER]
    items = sorted(((n, by_area[n]) for n in names if by_area[n]), key=lambda kv: -kv[1])
    most = max(v for _, v in items)
    row = min(28, (h - 80) / len(items))
    for i, (name, v) in enumerate(items):
        y = 64 + i * row
        bar = (aw - 230) * v / most
        body.append(f'<text x="{ax}" y="{y + 15:.1f}" font-size="14" fill="{t["ink2"]}">{escape(name)}</text>')
        body.append(f'<rect x="{ax + 180}" y="{y + 4:.1f}" width="{aw - 230}" height="14" rx="4" fill="{t["track"]}"/>')
        body.append(f'<rect x="{ax + 180}" y="{y + 4:.1f}" width="{max(bar, 6):.1f}" height="14" rx="4" '
                    f'fill="{t["accent"]}"/>')
        body.append(f'<text x="{ax + aw}" y="{y + 15:.1f}" font-size="14" font-weight="600" '
                    f'fill="{t["ink"]}" text-anchor="end">{v}</text>')

    label = (f"Projects per day over the last {len(days)} days, and {len(rows)} projects by area: "
             + ", ".join(f"{n} {v}" for n, v in items))
    return _svg(w, h, label, "\n".join(body) + "\n", t)


def images(rows: list[dict]) -> dict[str, str]:
    s = stats(rows)
    out = {}
    for theme in THEMES:
        out[f"assets/stats-{theme}.svg"] = svg_stats(s, theme)
        out[f"assets/activity-{theme}.svg"] = svg_activity(rows, theme)
    return out


# ------------------------------------------------------------------ running


def fetch(url: str) -> str:
    with urllib.request.urlopen(url, timeout=30) as r:
        return r.read().decode()


def works(url: str) -> bool:
    try:
        request = urllib.request.Request(url, method="HEAD")
        return urllib.request.urlopen(request, timeout=30).status == 200
    except OSError:
        return False


def _write(path: Path, text: str) -> bool:
    if path.exists() and path.read_text() == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return True


def main(path: Path = Path("README.md")) -> int:
    rows = parse(fetch(SOURCE))
    broken = [r["folder"] for r in rows[-SHOW:] if not works(TREE + r["folder"])]
    if broken:
        print(f"these links do not work, so nothing was changed: {', '.join(broken)}")
        return 1
    old = path.read_text()
    new = replace(old, render(rows))
    if old.count(marker("areas")[0]):
        new = replace(new, render_areas(rows), *marker("areas"))
    changed = [str(path)] if _write(path, new) else []
    changed += [name for name, text in images(rows).items() if _write(path.parent / name, text)]
    print("updated: " + ", ".join(changed) if changed else "already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
