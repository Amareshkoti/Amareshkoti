"""Opening title card: Amaresh above a neon Visakhapatnam, wired into a spiking network."""
import math

from kit import *

W, H = 1200, 700
MOON = (872, 292, 176)
SEA = 548


def spike_ring(cx, cy, r0, gap, rings, color, seed_offset=0, ticks=7):
    """Bend a spike raster into a ring: angle is time, radius is neuron."""
    d = []
    for t, i in spikes():
        ring = (i * 7 + seed_offset) % 97
        if ring >= rings:
            continue
        a = t / 600 * math.tau
        r = r0 + ring * gap
        d.append(f"M{n(cx + r * math.cos(a))} {n(cy + r * math.sin(a))}L{n(cx + (r + ticks) * math.cos(a))} {n(cy + (r + ticks) * math.sin(a))}")
    return f'<path d="{"".join(d)}" stroke="{color}" stroke-width="2" fill="none"/>'


def skyline(seed, x0, x1, base, low, high, fill, windows, lit=0.35, edges=False):
    r = rng(seed)
    x, shapes, trim, lights = x0, [], [], {c: [] for c in windows}
    while x < x1:
        w = r.randint(34, 78)
        h = r.randint(low, high)
        top = base - h
        shapes.append(f"M{x} {base}V{top}")
        kind = r.random()
        if kind < 0.25:
            shapes.append(f"h{w * 0.3:.0f}v-14h{w * 0.4:.0f}v14H{x + w}")
        elif kind < 0.45:
            shapes.append(f"L{x + w} {top - 18}")
        elif kind < 0.6:
            m = x + w // 2
            shapes.append(f"H{m - 1}v-34h2v34H{x + w}")
        else:
            shapes.append(f"H{x + w}")
        shapes.append(f"V{base}Z")
        for wy in range(top + 10, base - 8, 11):
            for wx in range(x + 7, x + w - 8, 9):
                if r.random() < lit * 0.5:
                    lights[r.choice(windows)].append(f"M{wx} {wy}h4v5h-4z")
        if edges and r.random() < 0.4:
            trim.append((r.choice([CYAN, MAGENTA, ELECTRIC]), f"M{x + 1.5} {base}V{top + 2}" + (f"H{x + w - 2}" if kind >= 0.6 else "")))
        x += w + r.choice([0, 0, 3, 8])
    out = f'<path d="{"".join(shapes)}" fill="{fill}"/>'
    out += "".join(glow(d, c, 1.6, 0.6) for c, d in trim)
    return out + "".join(f'<path d="{"".join(d)}" fill="{c}" opacity=".75"/>' for c, d in lights.items())


def sign(x, y, w, h, s, color, name="title", cls=""):
    size = w * 0.62
    frame = f"M{x} {y}h{w}v{h}h{-w}z"
    return (
        f'<g class="{cls}"><path d="{frame}" fill="#0A0420"/>{glow(frame, color, 2, 0.7)}'
        + vertical(s, x + w / 2, y + (h - len(s) * size * 1.08) / 2, size, name, color)
        + "</g>"
    )


# Figure seen from behind. Origin is the ground between the feet; y grows upward as negatives.
HAIR = (
    "M-31 -291C-45 -289 -52 -279 -60 -276C-52 -288 -49 -297 -44 -305C-54 -306 -61 -303 -68 -299"
    "C-60 -313 -50 -321 -40 -324C-47 -331 -54 -333 -61 -333C-48 -343 -34 -343 -24 -339"
    "C-25 -348 -29 -355 -35 -360C-20 -359 -9 -353 -2 -345C3 -353 11 -359 21 -361C17 -353 17 -347 18 -341"
    "C28 -343 38 -340 46 -333C39 -333 34 -330 31 -326C39 -320 43 -312 44 -303C38 -308 34 -309 31 -308"
    "C35 -299 34 -289 29 -280C28 -286 26 -289 24 -291C24 -281 20 -271 13 -265C13 -270 12 -273 11 -276"
    "C7 -268 0 -262 -8 -260C-6 -265 -6 -269 -7 -273C-13 -267 -20 -265 -27 -266C-22 -271 -20 -276 -20 -281"
    "C-25 -278 -31 -276 -37 -277C-33 -281 -31 -286 -31 -291Z"
)
HEAD = "M-24 -318C-26 -296 -20 -272 -10 -264L-11 -246H12L11 -264C22 -272 27 -296 25 -318Z"
HOOD = "M-32 -246C-28 -260 -14 -263 0 -262C15 -263 29 -259 33 -246C37 -232 24 -214 0 -211C-23 -214 -36 -232 -32 -246Z"
COAT = (
    "M-30 -247C-44 -241 -58 -236 -64 -222C-74 -196 -80 -160 -84 -128L-88 -106C-90 -97 -78 -93 -73 -101L-62 -128"
    "L-54 -158C-53 -132 -56 -104 -66 -76C-76 -56 -98 -42 -122 -36C-104 -28 -84 -30 -66 -40"
    "C-72 -28 -82 -19 -94 -14C-62 -12 -34 -30 -22 -56L-6 -84L10 -58C22 -44 38 -38 56 -40"
    "C60 -78 58 -118 54 -156L62 -138C66 -128 62 -120 54 -114L58 -98C76 -106 88 -122 84 -138"
    "C80 -166 74 -196 66 -222C60 -236 46 -241 32 -247Z"
)
LEGS = (
    "M-34 -92L-30 -44L-31 -12C-40 -9 -47 -5 -47 1H-13L-12 -10L-10 -46L-2 -84L10 -46L13 -10L14 1H48"
    "C48 -5 41 -9 32 -12L32 -46L36 -92Z"
)


def scarf(k):
    """Three wave phases with identical commands so the shape can morph."""
    a, b, c = 12 * math.sin(k), 16 * math.sin(k + 1.4), 20 * math.sin(k + 2.6)
    return (
        f"M-26 -258C-60 {-262 + a:.0f} -92 {-238 + a:.0f} -128 {-250 + b:.0f}C-164 {-264 + b:.0f} -194 {-236 + c:.0f} -236 {-256 + c:.0f}"
        f"C-226 {-244 + c:.0f} -224 {-238 + c:.0f} -228 {-228 + c:.0f}C-194 {-216 + c:.0f} -160 {-240 + b:.0f} -128 {-226 + b:.0f}"
        f"C-92 {-214 + a:.0f} -58 {-236 + a:.0f} -22 -236Z"
    )


def figure(x, y, k):
    phases = [scarf(i * math.tau / 4) for i in range(5)]
    wave = f'<animate attributeName="d" dur="5s" repeatCount="indefinite" values="{";".join(phases)}"/>'
    body = "".join(f'<path d="{d}"/>' for d in (LEGS, COAT, HEAD, HAIR, HOOD))
    folds = (
        "M-14 -208C-18 -170 -24 -130 -40 -92M12 -208C18 -168 24 -120 40 -66M-54 -158C-52 -178 -50 -196 -46 -214"
        "M54 -156C52 -176 50 -196 46 -214M-24 -242C-14 -228 14 -228 25 -242"
    )
    return (
        f'<g transform="translate({x} {y}) scale({k})">'
        f'<g fill="none" stroke="url(#rim)" stroke-width="5" stroke-linejoin="round">{body}</g>'
        f'<g fill="#080318">{body}</g>'
        f'<path d="{folds}" fill="none" stroke="#5B35B8" stroke-width="1.6" opacity=".8" stroke-linecap="round"/>'
        f'<path d="M-24 -300C-30 -310 -30 -322 -22 -330M4 -338C-6 -330 -8 -318 -4 -308M20 -330C26 -322 26 -312 22 -304" fill="none" stroke="#5B35B8" stroke-width="1.6" opacity=".8"/>'
        f'<path d="{phases[0]}" fill="url(#scarf)">{wave}</path>'
        f'<path d="M-30 -252C-14 -262 16 -262 32 -250C36 -240 32 -232 26 -230C10 -238 -12 -238 -28 -230C-34 -238 -34 -246 -30 -252Z" fill="#C414A8"/>'
        f'<path d="M-26 -250C-10 -258 14 -258 29 -248" stroke="#FF9BEF" stroke-width="2" fill="none"/>'
        "</g>"
    )


def cat(x, y, k):
    body = (
        "M-13 0C-19 -10 -15 -26 -7 -33C-11 -39 -11 -46 -9 -54L-3 -48H6L12 -54C14 -46 13 -39 9 -33C17 -24 18 -10 14 0Z"
    )
    tail = "M12 -2C28 0 36 -10 30 -22"
    return (
        f'<g transform="translate({x} {y}) scale({k})">'
        f'<path d="{body}" fill="none" stroke="url(#rim)" stroke-width="4"/>'
        f'<g class="tail"><path d="{tail}" fill="none" stroke="{MAGENTA}" stroke-width="8" stroke-linecap="round"/>'
        f'<path d="{tail}" fill="none" stroke="#080318" stroke-width="5.5" stroke-linecap="round"/></g>'
        f'<path d="{body}" fill="#080318"/></g>'
    )


def title():
    s, size, x, y = "AMARESH", 128, 58, 272
    size *= 664 / width(s, size, "title")
    d = outline(s, x, y, size, "title")
    bands = [(y - size * 0.74, 30), (y - size * 0.40, 22), (y - size * 0.16, 14)]
    clips = "".join(f'<clipPath id="b{i}"><rect x="0" y="{n(b)}" width="800" height="{h}"/></clipPath>' for i, (b, h) in enumerate(bands))
    slices = "".join(
        f'<g class="cut c{i}"><g clip-path="url(#b{i})"><rect x="40" y="{n(b)}" width="700" height="{h}" fill="#1A0B45"/>'
        f'<use href="#name" x="-9" fill="{CYAN}"/><use href="#name" x="9" fill="{MAGENTA}"/><use href="#name" fill="#fff"/></g></g>'
        for i, (b, h) in enumerate(bands)
    )
    return (
        f'<path id="name" d="{d}"/>' + clips,
        f'<use href="#name" x="-6" y="3" fill="{CYAN}" opacity=".9"/><use href="#name" x="6" y="-3" fill="{MAGENTA}" opacity=".9"/>'
        f'<use href="#name" fill="{BONE}"/>{slices}',
    )


def build():
    r = rng(5)
    cx, cy, R = MOON
    name_def, name_art = title()
    defs = (
        grad("sky", [(0, "#05030F"), (0.42, "#1A0B45"), (0.72, "#5A1899"), (0.9, "#C41CB4"), (1, "#FF5FD8")])
        + radial("moon", [(0, "#FFFFFF"), (0.4, "#F0E2FF"), (0.75, "#C79BFF"), (1, "#8B4DF0")], 0.42, 0.28, 0.8)
        + radial("halo", [(0, VIOLET, 0.75), (0.45, VIOLET, 0.3), (1, VIOLET, 0)])
        + grad("sea", [(0, "#8A1FA8"), (0.25, "#3A1180"), (1, "#0A0424")])
        + grad("rim", [(0, CYAN), (0.45, VIOLET), (1, MAGENTA)], 0, 0, 1, 0)
        + grad("scarf", [(0, "#6A12B0"), (0.5, MAGENTA), (1, "#C414A8")], 0, 0, 1, 0)
        + grad("beam", [(0, "#EFFFFF", 0.7), (1, CYAN, 0)], 0, 0, 1, 0)
        + grad("shade", [(0, ABYSS, 0.75), (0.7, ABYSS, 0.35), (1, ABYSS, 0)], 0, 0, 1, 0)
        + '<clipPath id="frame"><rect width="1200" height="700"/></clipPath>'
        + name_def
    )
    css = (
        ".ring{transform-origin:872px 292px;animation:turn 90s linear infinite}@keyframes turn{to{transform:rotate(360deg)}}"
        ".beam{transform-origin:176px 399px;animation:sweep 9s ease-in-out infinite alternate}@keyframes sweep{from{transform:rotate(-7deg)}to{transform:rotate(12deg)}}"
        ".pulse{stroke-dasharray:26 260;animation:run 2.6s linear infinite}@keyframes run{from{stroke-dashoffset:286}to{stroke-dashoffset:0}}"
        ".rain{animation:fall .9s linear infinite}@keyframes fall{to{transform:translate(-60px,200px)}}"
        ".cut{opacity:0;animation:cut 6s steps(1) infinite}@keyframes cut{0%,100%{opacity:0;transform:none}4%{opacity:1;transform:translateX(-22px)}6%{transform:translateX(16px)}8%{opacity:0}61%{opacity:1;transform:translateX(12px)}63%{opacity:0}}"
        ".c1{animation-delay:.12s}.c2{animation-delay:.3s}"
        ".flick{animation:flick 7s steps(1) infinite}@keyframes flick{0%,100%{opacity:1}43%{opacity:.25}45%{opacity:1}47%{opacity:.4}50%{opacity:1}}"
        ".tail{transform-origin:12px -2px;animation:tail 3.4s ease-in-out infinite alternate}@keyframes tail{from{transform:rotate(-8deg)}to{transform:rotate(20deg)}}"
        ".glint{animation:glint 4s ease-in-out infinite alternate}@keyframes glint{from{opacity:.35}to{opacity:.95}}"
    )
    stars = "".join(f"M{r.randint(0, W)} {r.randint(0, 330)}h{r.choice([1, 1.5, 2.5])}" for _ in range(120))
    streaks = "".join(
        f'<path d="M{x} {y}h{w}" stroke="#D9B8FF" stroke-width="{s}" stroke-linecap="round" opacity="{o}"/>'
        for x, y, w, s, o in [(730, 392, 190, 5, 0.35), (820, 408, 300, 4, 0.3), (610, 430, 260, 6, 0.18), (980, 372, 170, 3, 0.3), (380, 118, 240, 3, 0.12), (90, 150, 170, 3, 0.1)]
    )
    hill = "M0 548V470C40 462 78 450 118 446C150 442 192 444 222 456C262 470 300 488 344 502C390 518 440 534 500 548Z"
    lighthouse = "M165 448L170 406H182L187 448ZM167 406V392H185V406ZM165 392L176 380L187 392Z"
    glints = "".join(
        f"M{n(x - w / 2)} {y}h{n(w)}" for y in range(SEA + 8, H, 7) for x, w in [(cx + r.gauss(0, 40 + (y - SEA) * 0.35), r.uniform(20, 90))]
    )
    neon_glints = "".join(
        f'<path d="M{r.randint(300, 1180)} {r.randint(SEA + 6, SEA + 60)}h{r.randint(12, 46)}" stroke="{r.choice([CYAN, MAGENTA, ELECTRIC])}" stroke-width="2" opacity=".6"/>'
        for _ in range(46)
    )
    roof_y = 634
    roof = f"M610 700V{roof_y + 16}H640V{roof_y}H1200V700Z"
    rail = "".join(f"M{x} {roof_y}v-42" for x in range(985, 1200, 36)) + f"M985 {roof_y - 42}H1200M985 {roof_y - 22}H1200"
    fx, fy, fk = 868, roof_y + 1, 1.02
    ex, ey = cx + 226, cy + 96
    cable = f"M{fx + 6} {fy - 238}C{fx + 60} {fy - 150} {fx + 150} {fy - 170} {fx + 176} {fy - 212}S{ex + 6} {ey + 24} {ex} {ey}"
    rain = lambda dx: "".join(f"M{r.randint(0, 1260)} {r.randint(-200, 700)}l-6 20" for _ in range(dx))
    body = (
        '<g clip-path="url(#frame)">'
        f'<rect width="{W}" height="{SEA + 4}" fill="url(#sky)"/>'
        f'<path d="{stars}" stroke="#fff" stroke-width="2" opacity=".6"/>'
        f'<circle cx="{cx}" cy="{cy}" r="400" fill="url(#halo)"/>'
        f'<g class="ring">{spike_ring(cx, cy, R + 22, 9, 4, CYAN)}{spike_ring(cx, cy, R + 58, 9, 4, MAGENTA, 40)}</g>'
        f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#moon)"/>'
        f'<g fill="#9A6BEA" opacity=".16"><path d="M742 214C766 176 812 190 836 170C868 158 884 190 862 210C838 230 846 254 814 262C780 268 726 250 742 214Z"/><path d="M930 214C962 200 1004 226 1008 262C1008 288 976 282 962 268C944 252 908 236 930 214Z"/><path d="M726 330C752 318 786 336 778 362C768 380 738 366 726 330Z"/></g>'
        f"{streaks}"
        + skyline(3, 300, 1210, SEA + 2, 60, 150, "#4A1590", ["#FF8FE8", "#B58CFF"], 0.5)
        + f'<path d="{hill}" fill="#1B0A48"/><path d="{hill.split("L")[0].replace("M0 548V", "M0 ").replace("Z", "")}" fill="none" stroke="{VIOLET}" stroke-width="2" opacity=".6"/>'
        + skyline(11, 420, 1210, SEA + 2, 30, 122, "#1D0A4E", [CYAN, "#FFB8F2", "#8FB2FF", "#FFE3A8"], 0.85, True)
        + f'<path d="{lighthouse}" fill="#0E0530" stroke="{CYAN}" stroke-width="1.2"/><circle cx="176" cy="399" r="4" fill="#fff"/><circle cx="176" cy="399" r="13" fill="{CYAN}" opacity=".35"/>'
        + sign(652, 420, 30, 104, "海の街", MAGENTA, cls="flick")
        + sign(1104, 396, 34, 118, "不滅", CYAN)
        + f'<rect y="{SEA}" width="{W}" height="{H - SEA}" fill="url(#sea)"/>'
        f'<path class="glint" d="{glints}" stroke="#EBDCFF" stroke-width="3" stroke-linecap="round"/>{neon_glints}'
        f'<rect width="800" height="{SEA}" fill="url(#shade)" opacity=".55"/>'
        f'<g class="beam" style="transform-origin:176px 399px"><path d="M176 399L720 340V458Z" fill="url(#beam)" opacity=".5"/></g>'
        f'<path d="{roof}" fill="#07031A"/><path d="M610 {roof_y + 16}H640V{roof_y}H1200" fill="none" stroke="{VIOLET}" stroke-width="2.5"/>'
        f'<path d="{rail}" fill="none" stroke="#0B0524" stroke-width="5"/><path d="{rail}" fill="none" stroke="{MAGENTA}" stroke-width="1.2" opacity=".6"/>'
        + glow(cable, CYAN, 3, 0.8, core="#C9FBFF")
        + f'<path class="pulse" d="{cable}" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
        + f'<circle cx="{ex}" cy="{ey}" r="12" fill="{CYAN}" opacity=".3"/><circle cx="{ex}" cy="{ey}" r="5" fill="#fff"/>'
        + figure(fx, fy, fk)
        + cat(736, roof_y + 1, 1.15)
        + f'<path class="rain" d="{rain(110)}" stroke="#BFD4FF" stroke-width="1.2" opacity=".28"/>'
        + name_art
        + text("アマレシュ", 62, 132, 30, "title", CYAN, track=8)
        + text("I build things that learn.", 62, 342, 44, "bold")
        + text("Software engineer and AI developer", 62, 620, 28, "body", "#E3D6FF")
        + text("Visakhapatnam, India", 62, 656, 28, "body", MUTED)
        + "</g>"
    )
    save("opening.svg", W, H, body, defs, css, "Amaresh. I build things that learn. Software engineer and AI developer, Visakhapatnam, India.")


if __name__ == "__main__":
    build()
