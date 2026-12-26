"""Widescreen close-up: the eyes open, and the iris is a firing network."""
import math

from kit import *
from opening import spike_ring

W, H = 1200, 400

WHITE = "M-154 38C-112 6 -62 -26 0 -34C62 -40 116 -28 156 -6C132 24 88 46 28 50C-40 54 -108 52 -154 38Z"
LASH = (
    "M-172 50C-136 4 -78 -40 0 -52C70 -60 128 -44 166 -22L214 -40C200 -18 184 -4 162 4C120 -18 62 -28 2 -22C-60 -16 -112 12 -154 40Z"
)
LOWER = "M-60 58C-10 64 50 62 96 46C116 38 134 24 146 10C130 44 84 64 26 66C-10 68 -40 64 -60 58Z"
CREASE = "M-96 -34C-56 -68 -10 -80 40 -78C92 -76 134 -62 160 -46"
BROW = "M-186 -22C-160 -44 -120 -66 -80 -82C-10 -108 96 -128 206 -118C130 -108 50 -92 -20 -66C-76 -46 -132 -20 -170 6Z"


def eye(side):
    iris = (
        '<circle r="66" fill="#0A0322"/><circle r="61" fill="url(#iris)"/>'
        f'<g class="ring">{spike_ring(0, 0, 27, 7, 4, "#E9FEFF", 0, 6)}</g>'
        f'<circle r="61" fill="none" stroke="{CYAN}" stroke-width="3" opacity=".8"/>'
        f'<circle r="24" fill="#05030F"/><circle r="24" fill="none" stroke="{MAGENTA}" stroke-width="2.5"/>'
        f'<circle class="core" r="6" fill="{CYAN}"/>'
    )
    # Highlights stay on the same side for both eyes because the light source is fixed.
    shine = '<ellipse cx="-24" cy="-26" rx="15" ry="11" fill="#fff"/><circle cx="25" cy="26" r="6" fill="#fff" opacity=".8"/>'
    return (
        f'<g transform="translate({600 + side * 262} 206) scale({side} 1) rotate(-3)">'
        f'<ellipse cx="4" cy="4" rx="215" ry="120" fill="url(#aura)"/>'
        f'<g class="lid"><path d="{WHITE}" fill="url(#white)"/>'
        f'<g clip-path="url(#eye)"><g transform="translate(-8 -4)">{iris}<g transform="scale({side} 1)">{shine}</g></g>'
        f'<path d="M-170 -80H190V4C120 -20 -20 -22 -170 60Z" fill="#0A0322" opacity=".6"/></g>'
        f'<path d="{LASH}" fill="#040110"/><path d="{LOWER}" fill="#040110"/></g>'
        f'<path class="trail" d="M14 -10C70 -40 170 -78 330 -96C200 -58 100 -22 14 -10Z" fill="url(#trail)"/>'
        f'<path d="{CREASE}" stroke="#040110" stroke-width="4" fill="none" stroke-linecap="round"/>'
        f'<path d="{BROW}" fill="#040110"/>'
        "</g>"
    )


def hair():
    r = rng(8)
    locks = [(60, 210, 80), (150, 120, 110), (262, 176, 90), (372, 96, 90), (470, 190, 86), (566, 268, 84), (650, 150, 92), (742, 104, 90), (838, 172, 88), (948, 110, 100), (1060, 200, 92), (1160, 130, 90)]
    d, rim = [], []
    for x, tip, w in locks:
        lean = r.randint(-34, 34)
        d.append(f"M{x - w} -10C{x - w * 0.5:.0f} {tip * 0.4:.0f} {x + lean - 20} {tip * 0.75:.0f} {x + lean} {tip}C{x + lean + 14} {tip * 0.6:.0f} {x + w * 0.6:.0f} {tip * 0.35:.0f} {x + w} -10Z")
        rim.append(f"M{x + lean} {tip}C{x + lean + 14} {tip * 0.6:.0f} {x + w * 0.6:.0f} {tip * 0.35:.0f} {x + w} -10")
    return (
        f'<path d="{"".join(d)}" fill="#07031A"/><path d="{"".join(rim)}" fill="none" stroke="url(#rim)" stroke-width="2.5"/>'
    )


def build():
    defs = (
        grad("skin", [(0, "#1E3F8F"), (0.3, "#2A1468"), (0.6, "#33125F"), (1, "#9C1B8C")], 0, 0, 1, 0)
        + grad("dark", [(0, ABYSS, 0.8), (0.35, ABYSS, 0), (0.7, ABYSS, 0.1), (1, ABYSS, 0.95)])
        + radial("iris", [(0, MAGENTA), (0.45, "#7A2BFF"), (0.8, ELECTRIC), (1, CYAN)])
        + radial("aura", [(0, "#0A0322", 0.75), (1, "#0A0322", 0)])
        + grad("white", [(0, "#5B4B9E"), (0.6, "#CFC2F5"), (1, "#A996E0")])
        + grad("trail", [(0, "#DFFFFF", 0.2), (0.18, "#DFFFFF", 0.95), (0.45, CYAN, 0.6), (1, ELECTRIC, 0)], 0, 0, 1, 0)
        + f'<linearGradient id="rim" gradientUnits="userSpaceOnUse" x1="0" x2="{W}" y1="0" y2="0"><stop stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{MAGENTA}"/></linearGradient>'
        + f'<clipPath id="eye"><path d="{WHITE}"/></clipPath><clipPath id="frame"><path d="M0 26L1200 0V374L0 400Z"/></clipPath>'
    )
    css = (
        ".ring{animation:turn 40s linear infinite}@keyframes turn{to{transform:rotate(360deg)}}"
        ".core{animation:core 1.6s ease-in-out infinite alternate}@keyframes core{from{opacity:.4;transform:scale(.7)}to{opacity:1;transform:scale(1.25)}}"
        ".trail{animation:trail 7s ease-out infinite}@keyframes trail{0%,8%{opacity:0}13%{opacity:1}40%,61%{opacity:.5}64%{opacity:0}69%{opacity:1}96%{opacity:.45}99%,100%{opacity:0}}"
        ".lid{animation:blink 7s ease-in-out infinite}@keyframes blink{0%{transform:translateY(24px) scaleY(.04)}9%,62%,68%,96%{transform:none}65%{transform:translateY(24px) scaleY(.05)}100%{transform:translateY(24px) scaleY(.04)}}"
    )
    line = "Amar means undying. I sign my builds with it."
    d = outline(line, W / 2, 358, 35, "italic", "middle")
    body = (
        '<g clip-path="url(#frame)">'
        f'<rect width="{W}" height="{H}" fill="url(#skin)"/>'
        '<path d="M566 400C574 330 566 268 548 214C574 254 590 320 584 400Z" fill="#12062E" opacity=".5"/>'
        f"{eye(-1)}{eye(1)}{hair()}"
        f'<rect width="{W}" height="{H}" fill="url(#dark)"/>'
        f'<path d="{d}" stroke="#05030F" stroke-width="9" stroke-linejoin="round" fill="none"/><path d="{d}" fill="#FFF6C9"/>'
        "</g>"
    )
    save("awakening.svg", W, H, body, defs, css, line)


if __name__ == "__main__":
    build()
