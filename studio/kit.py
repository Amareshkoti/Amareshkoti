"""Drawing kit: outlined text, glow, and a small spiking-network simulation."""
import math
import random
import time
import urllib.request
from functools import lru_cache
from pathlib import Path

import numpy as np
import uharfbuzz as hb

HERE = Path(__file__).parent
FONT_DIR = HERE / ".fonts"
OUT = HERE.parent / "assets"

ABYSS, INDIGO, VIOLET = "#05030F", "#160B3A", "#8B3DFF"
MAGENTA, ELECTRIC, CYAN, BONE = "#FF2BD6", "#2E6BFF", "#29F0FF", "#F2ECFF"
MUTED = "#B9A8E6"

GOOGLE_FONTS = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONTS = {
    "title": "delagothicone/DelaGothicOne-Regular.ttf",
    "body": "chakrapetch/ChakraPetch-Medium.ttf",
    "bold": "chakrapetch/ChakraPetch-SemiBold.ttf",
    "italic": "chakrapetch/ChakraPetch-BoldItalic.ttf",
    "led": "dotgothic16/DotGothic16-Regular.ttf",
    "telugu": "ramabhadra/Ramabhadra-Regular.ttf",
}


def download(url, waits=(5, 20, 60)):
    for wait in (*waits, None):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return r.read()
        except OSError as e:
            if wait is None:
                raise
            print(f"::warning::{url} failed ({e}), retrying in {wait}s")
            time.sleep(wait)


@lru_cache
def font(name):
    path = FONT_DIR / Path(FONTS[name]).name
    if not path.exists():
        FONT_DIR.mkdir(exist_ok=True)
        path.write_bytes(download(GOOGLE_FONTS + FONTS[name]))
    face = hb.Face(hb.Blob.from_file_path(str(path)))
    return hb.Font(face), face.upem


def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def shape(s, name):
    f, upem = font(name)
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(f, buf)
    if any(i.codepoint == 0 for i in buf.glyph_infos):
        raise ValueError(f"{name} is missing a glyph for {s!r}")
    return f, upem, buf


def width(s, size, name="body", track=0):
    _, upem, buf = shape(s, name)
    return sum(p.x_advance for p in buf.glyph_positions) * size / upem + track * len(s)


# GitHub serves SVGs as images, where web fonts never load, so all text becomes outlines.
def outline(s, x, y, size, name="body", anchor="start", track=0):
    f, upem, buf = shape(s, name)
    k = size / upem
    x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * width(s, size, name, track)
    out = []
    fn = hb.DrawFuncs()
    pen = {"x": 0, "y": 0}
    pt = lambda a, b: f"{n(pen['x'] + a * k)} {n(pen['y'] - b * k)}"
    fn.set_move_to_func(lambda a, b, *_: out.append("M" + pt(a, b)))
    fn.set_line_to_func(lambda a, b, *_: out.append("L" + pt(a, b)))
    fn.set_quadratic_to_func(lambda a, b, c, d, *_: out.append(f"Q{pt(a, b)} {pt(c, d)}"))
    fn.set_cubic_to_func(lambda a, b, c, d, e, g, *_: out.append(f"C{pt(a, b)} {pt(c, d)} {pt(e, g)}"))
    fn.set_close_path_func(lambda *_: out.append("Z"))
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen["x"], pen["y"] = x + pos.x_offset * k, y - pos.y_offset * k
        f.draw_glyph(info.codepoint, fn)
        x += pos.x_advance * k + track
    return "".join(out)


def text(s, x, y, size, name="body", fill=BONE, anchor="start", track=0, attrs=""):
    return f'<path d="{outline(s, x, y, size, name, anchor, track)}" fill="{fill}" {attrs}/>'


def vertical(s, x, y, size, name="title", fill=BONE, step=1.08, attrs=""):
    d = "".join(outline(c, x, y + size * 0.88 + i * size * step, size, name, "middle") for i, c in enumerate(s))
    return f'<path d="{d}" fill="{fill}" {attrs}/>'


# Stacked strokes instead of blur filters: animated SVG images repaint every frame and blur is slow.
def glow(d, color, w=2, spread=1.0, attrs="", core=None):
    layers = [(w + 16 * spread, 0.06), (w + 9 * spread, 0.11), (w + 4 * spread, 0.25)]
    body = "".join(f'<path d="{d}" stroke="{color}" stroke-width="{n(a)}" opacity="{o}"/>' for a, o in layers)
    body += f'<path d="{d}" stroke="{core or color}" stroke-width="{w}"/>'
    return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" {attrs}>{body}</g>'


def neon(s, x, y, size, name="title", color=CYAN, anchor="start", track=0, attrs="", spread=1.0, core="#fff"):
    d = outline(s, x, y, size, name, anchor, track)
    layers = "".join(
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{n(a * spread)}" stroke-linejoin="round" opacity="{o}"/>'
        for a, o in [(size * 0.42, 0.07), (size * 0.24, 0.13), (size * 0.1, 0.35)]
    )
    return f'<g {attrs}>{layers}<path d="{d}" fill="{core}"/></g>'


def grad(id_, stops, x1=0, y1=0, x2=0, y2=1, units="objectBoundingBox"):
    body = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>" for o, c, *a in stops
    )
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" gradientUnits="{units}">{body}</linearGradient>'


def radial(id_, stops, cx=0.5, cy=0.5, r=0.5):
    body = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>" for o, c, *a in stops
    )
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{body}</radialGradient>'


def poly(points, close=True):
    return "M" + "L".join(f"{n(x)} {n(y)}" for x, y in points) + ("Z" if close else "")


def save(name, w, h, body, defs="", css="", title="", page=False):
    size = f'width="100%" height="100%" style="background:{ABYSS}"' if page else f'width="{w}" height="{h}" role="img"'
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {size}>'
        f"<title>{title}</title><style>{css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        f"<defs>{defs}</defs>{body}</svg>"
    )
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8", newline="\n")
    print(f"{name:18} {len(svg.encode()) / 1024:7.1f} KB")


@lru_cache
def spikes(steps=600, seed=14):
    """Leaky integrate-and-fire run using NeuroCore's published constants (1 ms steps).

    Returns (time, neuron) pairs; neurons 0-799 are excitatory, 800-999 inhibitory.
    """
    rng = np.random.default_rng(seed)
    n_exc, total = 800, 1000
    tau_m, rest, reset, threshold, refractory = 20.0, -65.0, -70.0, -50.0, 2
    tau_exc, tau_inh = 5.0, 10.0
    weights = np.where(rng.random((total, total)) < 0.1, rng.random((total, total)), 0.0)
    v = rng.uniform(reset, threshold, total)
    g_exc, g_inh, hold = np.zeros(total), np.zeros(total), np.zeros(total)
    fired, events = np.zeros(total, bool), []
    for t in range(steps):
        g_exc += -g_exc / tau_exc + 1.15 * weights[:, :n_exc] @ fired[:n_exc]
        g_inh += -g_inh / tau_inh + 2.6 * weights[:, n_exc:] @ fired[n_exc:]
        drive = 13.6 + 2.2 * math.sin(t / 26) + rng.normal(0, 9, total)
        v += (rest - v + drive + g_exc - g_inh) / tau_m
        v[hold > 0] = reset
        hold = np.maximum(hold - 1, 0)
        fired = v >= threshold
        v[fired], hold[fired] = reset, refractory
        events += [(t, int(i)) for i in np.flatnonzero(fired)]
    return events


def rng(seed):
    return random.Random(seed)
