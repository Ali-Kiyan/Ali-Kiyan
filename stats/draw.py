#!/usr/bin/env python3
"""Draw the two cards of the profile page from data.json.

  activity   contributions, streaks, and languages with their lines of code
  tech       libraries and tools, with the number of repositories that use each

Each card is drawn once for light and once for dark pages. The background is solid, so
that a reader who is served the wrong one of the two can still read it. Python's
standard library is all this needs.
"""

import datetime
import html
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
WIDTH, MARGIN = 416, 20
RIGHT = WIDTH - MARGIN
ROW = 21
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "light": {"card": "#ffffff", "ink": "#1f2328", "soft": "#59636e", "line": "#d1d9e0"},
    "dark": {"card": "#151b23", "ink": "#e6edf3", "soft": "#9198a1", "line": "#3d444d"},
}
# The colours GitHub itself puts beside these languages.
COLOURS = {
    "Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "Lean": "#3d6ac9", "Rust": "#dea584",
    "Go": "#00ADD8", "C++": "#f34b7d", "C": "#555555", "Java": "#b07219", "Scala": "#c22d40", "Swift": "#F05138",
    "C#": "#7355dd", "PHP": "#4F5D95", "R": "#198CE7", "Haskell": "#5e5086", "OCaml": "#ef7a08", "Shell": "#89e051",
    "Metal": "#8f14e9",
}
LISTED = 12  # languages that get a row; the rest share a line


def text(x, y, words, size=12, kind="ink", end=False, bold=False):
    more = (' text-anchor="end"' if end else "") + (' font-weight="600"' if bold else "")
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" class="{kind}"{more}>{html.escape(str(words), quote=False)}</text>'


def rule(y):
    return f'<path class="line" d="M{MARGIN} {y}H{RIGHT}"/>'


def paragraph(y, words, width):
    """Small print, broken into lines of at most width characters. Returns the next free y as well."""
    lines = [""]
    for word in words.split(" "):
        if len(lines[-1]) + len(word) + 1 > width:
            lines.append("")
        lines[-1] = f"{lines[-1]} {word}".strip()
    return [text(MARGIN, y + 16 * i, line, 11, "soft") for i, line in enumerate(lines)], y + 16 * len(lines)


def day(iso, year=True):
    date = datetime.date.fromisoformat(iso)
    return f"{date.day} {date:%b}" + (f" {date.year}" if year else "")


def span(streak):
    """The dates of a streak. The first year is named only where it differs from the last."""
    if not streak["days"]:
        return "nothing yesterday or today"
    return f"{day(streak['from'], streak['from'][:4] != streak['to'][:4])} – {day(streak['to'])}"


def activity(data):
    numbers = data["contributions"]
    now, best, peak = numbers["current_streak"], numbers["longest_streak"], numbers["most_in_a_day"]
    out = [
        text(MARGIN, 36, "Contributions", 13, bold=True),
        text(MARGIN, 74, f"{numbers['total']:,}", 28, bold=True),
        text(MARGIN, 94, f"since {day(numbers['since'])}", 11, "soft"),
    ]
    cells = [
        ("Current streak", f"{now['days']:,} day" + "s" * (now["days"] != 1), span(now)),
        ("Longest streak", f"{best['days']:,} day" + "s" * (best["days"] != 1), span(best)),
        ("Most in a day", f"{peak['count']:,}", day(peak["day"])),
        ("Average per day", f"{numbers['average_per_day']:,}", "last 365 days"),
    ]
    for number, (label, value, note) in enumerate(cells):
        x, y = MARGIN + number % 2 * 194, 128 + number // 2 * 68
        out += [text(x, y, label, 11, "soft"), text(x, y + 23, value, 17, bold=True), text(x, y + 41, note, 11, "soft")]

    columns = {"lines": 240, "commits": 320, "repos": RIGHT}
    out += [rule(258), text(MARGIN, 288, "Languages", 13, bold=True)]
    out += [text(x, 288, name, 11, "soft", end=True) for name, x in columns.items()]
    y = 288
    for language in data["languages"][:LISTED]:
        y += ROW
        out.append(f'<circle cx="{MARGIN + 5}" cy="{y - 4.5}" r="5" fill="{COLOURS.get(language["name"], "#8b949e")}"/>')
        out.append(text(MARGIN + 18, y, language["name"]))
        for value, x in zip((language["lines"], language["commits"], language["repositories"]), columns.values()):
            out.append(text(x, y, f"{value:,}", end=True))
    rest = [f"{language['name']} {language['lines']:,}" for language in data["languages"][LISTED:]]
    if rest:
        small, _ = paragraph(y + 26, "Also " + ", ".join(rest), 56)
        out += small
    return out


def tech(data):
    out = [text(MARGIN, 36, "Tech", 13, bold=True), text(RIGHT, 36, "repos that use it", 11, "soft", end=True)]
    groups = {}
    for tool in data["tools"]:
        if tool["repositories"]:
            groups.setdefault(tool["group"], []).append(tool)
    column, y = 170, 66
    listed = list(groups.items())
    for start in range(0, len(listed), 2):
        pair = listed[start: start + 2]
        for number, (group, tools) in enumerate(pair):
            x = MARGIN + number * (RIGHT - MARGIN - column)
            out.append(text(x, y, group, 11, "soft"))
            for place, tool in enumerate(sorted(tools, key=lambda tool: (-tool["repositories"], tool["name"].lower()))):
                row = y + (place + 1) * ROW
                out += [text(x, row, tool["name"]), text(x + column, row, f"{tool['repositories']:,}", end=True)]
        y += (max(len(tools) for _, tools in pair) + 1) * ROW + 12

    out.append(rule(y - 6))
    for number, (label, value) in enumerate((("repositories", data["repositories"]), ("commits", data["commits"]), ("lines of code", data["lines"]))):
        x = MARGIN + (0, 116, 222)[number]
        out += [text(x, y + 26, f"{value:,}", 17, bold=True), text(x, y + 43, label, 11, "soft")]
    small, _ = paragraph(y + 74, "Private repositories included. Lines are non-blank lines on default branches, without forks or "
                                 f"imported, vendored and generated code. Counted {day(data['date'])}.", 56)
    return out + small


def card(title, body, height, theme):
    ink = THEMES[theme]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img">\n'
        f"<title>{title}</title>\n"
        f"<style>text{{font-family:{FONT}}}.ink{{fill:{ink['ink']}}}.soft{{fill:{ink['soft']}}}"
        f".line{{fill:none;stroke:{ink['line']}}}</style>\n"
        f'<rect x=".5" y=".5" width="{WIDTH - 1}" height="{height - 1}" rx="6" fill="{ink["card"]}" stroke="{ink["line"]}"/>\n'
        + "\n".join(body) + "\n</svg>\n"
    )


def main(folder=HERE):
    data = json.loads((folder / "data.json").read_text())
    cards = {"activity": ("Contributions and languages", activity(data)), "tech": ("Tech", tech(data))}
    for name, (title, body) in cards.items():
        for theme in THEMES:
            (folder / f"{name}-{theme}.svg").write_text(card(title, body, 606, theme))


if __name__ == "__main__":
    main(*map(pathlib.Path, sys.argv[1:2]))
