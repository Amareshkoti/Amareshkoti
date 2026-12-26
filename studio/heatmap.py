"""Contribution heatmap: each month is a building, each window is a day.

Reads the public contribution calendar, redraws ../assets/heatmap, and updates
the block between the heatmap markers in ../README.md.
"""
import calendar
import re
import shutil
from collections import defaultdict
from datetime import date
from html.parser import HTMLParser

from kit import *

USER = "Amareshkoti"
FIRST_YEAR = 2023
README = HERE.parent / "README.md"
LEVELS = ["#22154F", "#8A2592", "#BB35B4", "#EC5AD6", "#FFB0F0"]
CELL, GAP, PAD, ROOF, SIGN = 9, 2, 5, 16, 22


class Calendar(HTMLParser):
    """Collects {date: (level, count)} from GitHub's contribution calendar markup."""

    def __init__(self):
        super().__init__()
        self.cells, self.counts, self.tip = {}, {}, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-date" in a and "data-level" in a:
            self.cells[a["id"]] = (date.fromisoformat(a["data-date"]), int(a["data-level"]))
        self.tip = a.get("for") if tag == "tool-tip" else None

    def handle_data(self, data):
        if self.tip and (m := re.match(r"\s*([\d,]+) contribution", data)):
            self.counts[self.tip] = int(m[1].replace(",", ""))

    def days(self):
        return {d: (level, self.counts.get(i, 0)) for i, (d, level) in self.cells.items()}


def fetch(year):
    url = f"https://github.com/users/{USER}/contributions?from={year}-01-01&to={year}-12-31"
    page = Calendar()
    page.feed(download(url).decode())
    days = {d: v for d, v in page.days().items() if d.year == year}
    if len(days) < 365 or any(level and not count for level, count in days.values()):
        raise RuntimeError(f"GitHub's calendar markup for {year} was not understood; keeping the old heatmap")
    return days


def building(year, month, days, today):
    first = date(year, month, 1).isoweekday() % 7
    length = calendar.monthrange(year, month)[1]
    cols = (first + length + 6) // 7
    step = CELL + GAP
    w = cols * step - GAP + 2 * PAD + 2
    top = ROOF + PAD
    h = top + 7 * step + SIGN
    windows = defaultdict(str)
    for d in range(1, length + 1):
        if date(year, month, d) > today:
            continue
        slot = first + d - 1
        x, y = 1 + PAD + slot // 7 * step, top + slot % 7 * step
        windows[slot // 7, days[date(year, month, d)][0]] += f"M{x + 1.5} {y}h6a1.5 1.5 0 0 1 1.5 1.5v6a1.5 1.5 0 0 1 -1.5 1.5h-6a1.5 1.5 0 0 1 -1.5 -1.5v-6a1.5 1.5 0 0 1 1.5 -1.5z"
    mid = w // 2
    roof = [
        f"M{mid - 9} {ROOF}V{ROOF - 6}H{mid + 9}V{ROOF}",
        f"M{mid - 12} {ROOF}V{ROOF - 4}H{mid + 12}V{ROOF}M{mid + 6} {ROOF - 4}V3",
        f"M{w - 18} {ROOF}V{ROOF - 8}H{w - 7}V{ROOF}M{w - 12.5} {ROOF - 8}V4",
        f"M8 {ROOF}L13 {ROOF - 9}H27L32 {ROOF}",
    ][(month + year) % 4]
    body = (
        f'<path d="{roof}" fill="#0E0628" stroke="{VIOLET}" stroke-width="1.5" stroke-linejoin="round"/>'
        f'<path d="M1 {ROOF}H{w - 1}V{h - 1}H1Z" fill="#0E0628" stroke="{VIOLET}" stroke-width="1.5"/>'
        + "".join(
            f'<path d="{d}" fill="{LEVELS[level]}"' + (f' class="on" style="animation-delay:{(month - 1) * 0.05 + col * 0.02:.2f}s"' if level else "") + "/>"
            for (col, level), d in sorted(windows.items())
        )
        + text(calendar.month_abbr[month], w / 2, h - 7, 14, "bold", "#E9DDFF", "middle")
    )
    css = ".on{animation:on .5s ease-out both}@keyframes on{from{opacity:.12}}"
    label = summary(year, month, days)
    save(f"heatmap/{year}-{month:02}.svg", w, h, body, "", css, label)
    return w, h, label


def summary(year, month, days):
    counts = {d: c for d, (_, c) in days.items() if d.month == month}
    total, best = sum(counts.values()), max(counts, key=counts.get)
    peak = f" Busiest day: {best.day} {calendar.month_abbr[month]} with {counts[best]:,}." if total else ""
    return f"{calendar.month_name[month]} {year}: {total:,} contributions.{peak}"


def plate(year, days):
    w, h = 820, 46
    total = f"{sum(c for _, c in days.values()):,} contributions"
    key = "".join(f'<rect x="{656 + i * 17}" y="17" width="13" height="13" rx="2" fill="{c}"/>' for i, c in enumerate(LEVELS))
    body = (
        f'<path d="M14 2H{w - 2}L{w - 14} {h - 2}H2Z" fill="#0E0628" stroke="{VIOLET}" stroke-width="1.5"/>'
        + text(str(year), 26, 32, 25, "title") + text(total, 122, 31, 21, "bold")
        + text("Less", 646, 30, 17, "bold", "#C6B8F0", "end") + key + text("More", 749, 30, 17, "bold", "#C6B8F0")
    )
    save(f"heatmap/{year}.svg", w, h, body, title=f"{year}: {total}")
    return f"{year}: {total}"


def year_view(year, days, today, years):
    """A standalone page: opened directly, an SVG can react to the pointer with CSS alone."""
    w, h, cell, step = 1200, 836, 28, 32
    streets = ""
    for half in (0, 1):
        months = range(1 + 6 * half, 7 + 6 * half)
        spans = [(date(year, m, 1).isoweekday() % 7, calendar.monthrange(year, m)[1]) for m in months]
        widths = [(first + length + 6) // 7 * step + 14 for first, length in spans]
        x, y = (w - sum(widths)) / 2, 214 + half * 288
        for m, (first, length), span in zip(months, spans, widths):
            windows = ""
            for d in range(1, length + 1):
                when = date(year, m, d)
                if when > today:
                    continue
                slot, (level, count) = first + d - 1, days[when]
                told = f"{count:,} contribution{'' if count == 1 else 's'} on {when:%A}, {d} {when:%B %Y}"
                windows += (
                    f'<g class="day"><rect x="{x + 9 + slot // 7 * step:.0f}" y="{y + 9 + slot % 7 * step}" width="{cell}" height="{cell}" rx="5" fill="{LEVELS[level]}"/>'
                    f'<text x="600" y="168">{told}</text></g>'
                )
            streets += (
                f'<g id="m{m:02}" class="month"><path class="wall" d="M{x + 1:.0f} {y}h{span - 2}v{7 * step + 44}h{2 - span}z"/>{windows}'
                + text(calendar.month_name[m], x + span / 2, y + 7 * step + 31, 21, "bold", "#E9DDFF", "middle") + "</g>"
            )
            x += span
    total = f"{sum(c for _, c in days.values()):,} contributions"
    tabs = "".join(
        f'<a href="days-{y}.svg"><rect x="{744 + i * 104}" y="38" width="94" height="48" rx="6" fill="{VIOLET if y == year else "#0E0628"}" stroke="{VIOLET}" stroke-width="2"/>'
        + text(str(y), 791 + i * 104, 71, 24, "bold", "#fff", "middle") + "</a>"
        for i, y in enumerate(sorted(years)[-4:])
    )
    body = (
        neon(str(year), 44, 84, 58, color=MAGENTA, spread=0.6) + text(total, 72 + width(str(year), 58, "title"), 82, 30, "bold") + tabs
        + '<rect x="44" y="124" width="1112" height="66" rx="8" fill="#0E0628"/>'
        + text("Point at any day, or tap it", 600, 166, 27, "body", MUTED, "middle", attrs='class="ask"') + streets
        + f'<a href="https://github.com/{USER}">' + text(f"Back to {USER} on GitHub", 600, 814, 21, "bold", CYAN, "middle") + "</a>"
    )
    css = (
        "text{display:none;font:600 27px system-ui,sans-serif;fill:#fff;text-anchor:middle}.day:hover text{display:block}"
        ".day:hover rect{stroke:#fff;stroke-width:3}.wall{fill:#0E0628;stroke:#3D2486;stroke-width:2}"
        "svg:has(.day:hover) .ask{display:none}.month:target .wall{stroke:#29F0FF;stroke-width:3}a{cursor:pointer}a:hover{opacity:.8}"
    )
    save(f"heatmap/days-{year}.svg", w, h, body, "", css, f"{year}: {total}", page=True)


def link(year, anchor, label, image, w, h):
    url = f"https://raw.githubusercontent.com/{USER}/{USER}/main/assets/heatmap/days-{year}.svg{anchor}"
    return f'<a href="{url}" title="{label}"><img src="./assets/heatmap/{image}.svg" width="{w}" height="{h}" alt="{label}" title="{label}"></a>'


def build(today):
    shutil.rmtree(OUT / "heatmap", ignore_errors=True)
    years = {y: fetch(y) for y in range(today.year, FIRST_YEAR - 1, -1)}
    rows = []
    for year, days in years.items():
        year_view(year, days, today, years)
        rows.append(link(year, "", plate(year, days), year, 820, 46))
        street = []
        for month in range(1, 13 if year < today.year else today.month + 1):
            w, h, label = building(year, month, days, today)
            street.append((w, link(year, f"#m{month:02}", label, f"{year}-{month:02}", w, h)))
        assert sum(w for w, _ in street) <= 824, "a year must fit on one line of the profile column"
        rows.append("".join(a for _, a in street))
    block = '<div align="center">\n\n' + "<br>\n".join(rows) + "\n\n</div>"
    page = README.read_text(encoding="utf-8")
    page, found = re.subn(r"(<!-- heatmap:start -->\n).*?(\n<!-- heatmap:end -->)", lambda m: m[1] + block + m[2], page, flags=re.S)
    if found != 1:
        raise RuntimeError("README.md needs exactly one pair of heatmap markers")
    README.write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build(date.today())
