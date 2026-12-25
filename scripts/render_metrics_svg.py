#!/usr/bin/env python3
"""
Draw metrics/metrics-dark.svg and metrics/metrics-light.svg: total
contributions beside a bar chart of commits per language. Reads
data/contributions.json and data/language_commits.json.
"""
import datetime
import json
import os
from html import escape

ROOT = os.path.join(os.path.dirname(__file__), "..")
THEMES = {
    "dark": {"bg": "#0d1117", "border": "#30363d", "ink": "#f0f6fc", "muted": "#9198a1", "bar": "#c08d34"},
    "light": {"bg": "#ffffff", "border": "#d1d9e0", "ink": "#1f2328", "muted": "#59636e", "bar": "#a87412"},
}
WIDTH, PAD = 840, 28
NAME_X, BAR_X, BAR_MAX = 300, 430, 330
ROW, BAR_H, FIRST_ROW = 27, 14, 78
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def load(name):
    with open(os.path.join(ROOT, "data", name)) as f:
        return json.load(f)


def bar(x, y, width, colour):
    """A bar that is square at the baseline and rounded at its data end."""
    r = min(4, width / 2)
    return (f'<path d="M{x} {y}h{width - r:.1f}a{r} {r} 0 0 1 {r} {r}v{BAR_H - 2 * r}'
            f'a{r} {r} 0 0 1 -{r} {r}h-{width - r:.1f}z" fill="{colour}"/>')


def render(theme, contributions, languages):
    c = THEMES[theme]
    rows = languages["languages"]
    height = FIRST_ROW + len(rows) * ROW + 40
    total = f'{contributions["total_contributions"]:,}'
    updated = datetime.date.fromisoformat(contributions["range"]["end"])
    top = rows[0]["commits"]
    summary = (f"{total} contributions in the last year. Commits by language: "
               + ", ".join(f'{r["name"]} {r["commits"]}' for r in rows) + ".")

    def text(x, y, value, size, colour, extra=""):
        return f'<text x="{x}" y="{y}" font-size="{size}" fill="{colour}" {extra}>{escape(str(value))}</text>'

    bold = 'font-weight="600"'
    mid = height // 2
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" '
        f'height="{height}" role="img" font-family="{FONT}">',
        f"<title>{escape(summary)}</title>",
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="10" fill="{c["bg"]}" stroke="{c["border"]}"/>',
        text(PAD, 40, "Total contributions", 15, c["ink"], bold),
        text(PAD, mid + 18, total, 72, c["ink"], bold),
        text(PAD + 3, mid + 46, "in the last year", 14, c["muted"]),
        text(PAD, height - 20, f"Updated {updated.day} {updated:%b %Y}", 12, c["muted"]),
        f'<path d="M{NAME_X - 28} 24V{height - 24}" stroke="{c["border"]}"/>',
        text(NAME_X, 40, "Commits by language", 15, c["ink"], bold),
        text(NAME_X, 60, "A commit counts once for each language it touches", 12, c["muted"]),
    ]
    for i, row in enumerate(rows):
        y = FIRST_ROW + i * ROW
        width = max(3, row["commits"] / top * BAR_MAX)
        out += [
            text(NAME_X, y + 12, row["name"], 13, c["ink"]),
            bar(BAR_X, y, width, c["bar"]),
            text(round(BAR_X + width + 8, 1), y + 12, row["commits"], 13, c["ink"]),
        ]
    out += [
        text(NAME_X, height - 20,
             f'{languages["commits_read"]:,} commits across {languages["repositories"]} public repositories',
             12, c["muted"]),
        "</svg>\n",
    ]
    return "\n".join(out)


if __name__ == "__main__":
    contributions, languages = load("contributions.json"), load("language_commits.json")
    os.makedirs(os.path.join(ROOT, "metrics"), exist_ok=True)
    for theme in THEMES:
        with open(os.path.join(ROOT, "metrics", f"metrics-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(render(theme, contributions, languages))
