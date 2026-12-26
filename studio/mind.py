"""Part A: each project is one faculty of a mind under construction."""
import math

from kit import *

SLANT = 30


def panel(name, w, h, art, defs="", css="", title="", left=0, right=0, edge=VIOLET):
    """Manga panel. `left`/`right` lean the sides so neighbouring panels share a diagonal gutter."""
    shape_ = f"M{4 + left} 4H{w - 4}L{w - 4 - right} {h - 4}H4Z"
    save(
        name, w, h,
        f'<g clip-path="url(#panel)">{art}</g><path d="{shape_}" fill="none" stroke="{edge}" stroke-width="3"/>',
        defs + f'<clipPath id="panel"><path d="{shape_}"/></clipPath>', css, title,
    )


def neurocore():
    w, h, top, bottom = 1200, 600, 236, 520
    exc, inh = [], []
    for t, i in spikes():
        x, y = 30 + t * 1.9, bottom - (i / 1000) * (bottom - top)
        (exc if i < 800 else inh).append(f"M{n(x)} {n(y)}h3")
    counts = [0] * 600
    for t, _ in spikes():
        counts[t] += 1
    smooth = [sum(counts[max(0, t - 4):t + 5]) / 9 for t in range(600)]
    peak = max(smooth)
    trace = poly([(30 + t * 1.9, 578 - 44 * smooth[t] / peak) for t in range(0, 600, 3)], close=False)
    r = rng(4)
    nodes = [(784 + c * 47 + r.randint(-17, 17), 44 + q * 50 + r.randint(-17, 17)) for q in range(4) for c in range(9)]
    links = "".join(
        f"M{a[0]} {a[1]}L{b[0]} {b[1]}" for i, a in enumerate(nodes) for b in nodes[i + 1:] if math.dist(a, b) < 66
    )
    cells = "".join(
        f'<circle class="cell" style="animation-delay:-{r.uniform(0, 3):.1f}s" cx="{x}" cy="{y}" r="{r.choice([4, 5, 7])}" fill="{r.choice([CYAN, VIOLET, VIOLET, MAGENTA])}"/>'
        for x, y in nodes
    )
    art = (
        f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
        f'<path d="{links}" stroke="{VIOLET}" stroke-width="1.3" opacity=".55"/>{cells}'
        + neon("NeuroCore", 40, 112, 76, color=VIOLET, spread=0.8)
        + text("1,000 simulated neurons, wired to a local LLM.", 42, 168, 32, "bold")
        + f'<rect x="0" y="{top - 14}" width="{w}" height="{h - top + 14}" fill="#05030F" opacity=".72"/>'
        + f'<path d="{"".join(exc)}" stroke="#A66BFF" stroke-width="2.2"/><path d="{"".join(inh)}" stroke="{MAGENTA}" stroke-width="2.2"/>'
        + glow(trace, CYAN, 2.5, 0.5)
        + f'<g class="scan"><rect x="-1200" y="{top - 14}" width="1200" height="{h - top + 14}" fill="url(#wake)"/><path d="M0 {top - 14}V{h}" stroke="#fff" stroke-width="2.5"/></g>'
    )
    css = (
        ".cell{animation:cell 3s ease-in-out infinite}@keyframes cell{0%,70%,100%{opacity:.45}80%{opacity:1}}"
        ".scan{animation:scan 9s linear infinite}@keyframes scan{from{transform:translateX(30px)}to{transform:translateX(1180px)}}"
    )
    defs = grad("bg", [(0, "#1B0C48"), (1, "#05030F")]) + grad("wake", [(0, VIOLET, 0), (0.7, VIOLET, 0), (1, VIOLET, 0.35)], 0, 0, 1, 0)
    panel("neurocore.svg", w, h, art, defs, css, "NeuroCore: 1,000 simulated neurons, wired to a local LLM.")


def einstein():
    w, h = 600, 480
    walls = (
        "M300 150H560V400H250V150M250 200H340M390 150V240M340 240H440M290 290H340V350M390 290V400M440 290H510M510 200V340M460 340H510"
    )
    lost = "M275 375L272 330L310 322L306 372L352 378L364 322L362 270L310 266L268 270L266 226L318 222L364 224L366 178L300 176L364 180L362 226"
    found = "M275 375L268 330L264 268L312 262L362 268L414 266L470 262L486 222L484 178L536 176L538 270L538 372"
    art = (
        f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
        + glow(walls, ELECTRIC, 3, 0.6)
        + f'<path class="lost" d="{lost}" fill="none" stroke="{MAGENTA}" stroke-width="4" stroke-linejoin="round" pathLength="100"/>'
        + f'<path class="found" d="{found}" fill="none" stroke="{CYAN}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" pathLength="100"/>'
        + f'<circle cx="275" cy="375" r="8" fill="{BONE}"/><path d="M538 356l6 12 13 2-9 9 2 13-12-6-12 6 2-13-9-9 13-2z" fill="#FFE27A"/>'
        + text("Einstein’s Brain", 42, 78, 49, "title")
        + text("It starts out knowing nothing.", 42, 118, 27, "bold", "#D9CCFF")
        + text("3%", 40, 232, 66, "title", MAGENTA)
        + text("before practice", 40, 264, 24, "bold", "#D9CCFF")
        + neon("97%", 40, 358, 78, color=CYAN, spread=0.7)
        + text("after practice", 40, 394, 24, "bold", "#D9CCFF")
        + text("New rooms solved, no solutions shown.", 40, 446, 26, "bold")
    )
    css = (
        ".lost{stroke-dasharray:100;animation:lost 9s linear infinite}@keyframes lost{0%{stroke-dashoffset:100;opacity:.9}42%{stroke-dashoffset:0;opacity:.9}52%,100%{stroke-dashoffset:0;opacity:.22}}"
        ".found{stroke-dasharray:100;animation:found 9s linear infinite}@keyframes found{0%,52%{stroke-dashoffset:100;opacity:0}53%{opacity:1}72%,96%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
    )
    panel("einstein.svg", w, h, art, grad("bg", [(0, "#0D1C5C"), (1, "#07041C")]), css,
          "Einstein's Brain: solved 3% of new rooms before practice and 97% after.", right=SLANT, edge=ELECTRIC)


def amariq():
    w, h = 600, 480
    r = rng(12)
    cx, cy = 390, 250
    rays = []
    for i in range(70):
        a = i / 70 * math.tau + r.uniform(-0.03, 0.03)
        inner, spread = r.randint(170, 300), r.uniform(0.006, 0.022)
        rays.append(poly([(cx + inner * math.cos(a), cy + inner * math.sin(a)), (cx + 700 * math.cos(a - spread), cy + 700 * math.sin(a - spread)), (cx + 700 * math.cos(a + spread), cy + 700 * math.sin(a + spread))]))
    bolt = "M474 142L352 284L414 278L330 396L520 246L446 252L532 142Z"
    art = (
        f'<rect width="{w}" height="{h}" fill="url(#bg)"/><path d="{"".join(rays)}" fill="{MAGENTA}" opacity=".5"/>'
        f'<circle cx="{cx + 20}" cy="{cy}" r="190" fill="url(#burst)"/>'
        f'<g class="bolt">{glow(bolt, CYAN, 5, 2)}<path d="{bolt}" fill="#fff"/></g>'
        f'<path d="M0 0H600V130H0Z" fill="url(#top)"/><path d="M0 390H600V480H0Z" fill="#07041C" opacity=".85"/>'
        + text("AmarIQ", 58, 78, 52, "title")
        + text("Reflexes for AI agents.", 56, 118, 27, "bold", "#F3D9FF")
        + neon("1 ms", 36, 300, 92, color=MAGENTA, spread=0.6)
        + text("per snap decision", 38, 336, 26, "bold")
        + text("Only the hard calls wake the LLM.", 24, 446, 28, "bold")
    )
    css = ".bolt{animation:bolt 4s steps(1) infinite}@keyframes bolt{0%{opacity:1}5%{opacity:.2}8%{opacity:1}12%{opacity:.45}15%,100%{opacity:1}}"
    defs = (
        grad("bg", [(0, "#3A0B5E"), (1, "#12052E")])
        + radial("burst", [(0, "#FFFFFF", 0.85), (0.35, MAGENTA, 0.5), (1, MAGENTA, 0)])
        + grad("top", [(0, "#12052E", 0.95), (0.75, "#12052E", 0.8), (1, "#12052E", 0)])
    )
    panel("amariq.svg", w, h, art, defs, css, "AmarIQ: reflexes for AI agents. About 1 ms per snap decision.", left=SLANT, edge=MAGENTA)


def smruti():
    w, h, sea = 1200, 560, 420
    r = rng(21)
    # Ten lanterns, one per remembered year; the climb past the dashed line is the drift no single report shows.
    pts = [(120 + i * 108, y) for i, y in enumerate([352, 346, 354, 338, 342, 322, 306, 282, 246, 200])]
    limit = 262

    def lantern(x, y, i, hot):
        c, core = (MAGENTA, "#FFD9F6") if hot else ("#FFB45E", "#FFF1CF")
        return (
            f'<g class="bob" style="animation-delay:-{i * 0.7:.1f}s"><circle cx="{x}" cy="{y}" r="58" fill="url(#{"hot" if hot else "warm"})"/>'
            f'<path d="M{x - 17} {y - 21}Q{x - 25} {y} {x - 17} {y + 21}H{x + 17}Q{x + 25} {y} {x + 17} {y - 21}Z" fill="{c}"/>'
            f'<path d="M{x - 9} {y - 21}Q{x - 13} {y} {x - 9} {y + 21}H{x + 9}Q{x + 13} {y} {x + 9} {y - 21}Z" fill="{core}"/>'
            f'<path d="M{x - 13} {y - 25}h26v5h-26zM{x - 13} {y + 20}h26v5h-26z" fill="#1A0B30"/></g>'
        )

    line = poly(pts, close=False)
    ripples = "".join(
        f"M{n(x - q / 2)} {y}h{n(q)}" for y in range(sea + 12, sea + 62, 9) for x, _ in pts for q in [r.uniform(6, 46)] if r.random() < 0.75
    )
    mountains = f"M0 {sea}L90 366L190 396L320 330L450 392L560 352L700 402L860 344L980 392L1100 350L1200 388V{sea}Z"
    stars = "".join(f"M{r.randint(0, w)} {r.randint(0, 300)}h2" for _ in range(80))
    art = (
        f'<rect width="{w}" height="{h}" fill="url(#bg)"/><path d="{stars}" stroke="#fff" stroke-width="2" opacity=".5"/>'
        f'<path d="{mountains}" fill="#150A3E"/><rect y="{sea}" width="{w}" height="{h - sea}" fill="url(#water)"/>'
        f'<path class="ripple" d="{ripples}" stroke="#FFC98A" stroke-width="3" stroke-linecap="round" opacity=".5"/>'
        f'<path d="M60 {limit}H1160" stroke="{CYAN}" stroke-width="2.5" stroke-dasharray="4 12" stroke-linecap="round"/>'
        + glow(line, "#FFB45E", 3, 0.6)
        + "".join(lantern(x, y, i, y < limit) for i, (x, y) in enumerate(pts))
        + neon("స్మృతి", 40, 116, 92, "telugu", "#FF8A3D", spread=0.6, core="#FFF4DC")
        + text("SMRUTI", 226, 108, 64, "title")
        + text("Ten years of health reports, remembered as one story.", 44, 194, 32, "bold")
        + text("It warns you when the trend drifts. No single report could.", 600, 520, 32, "bold", anchor="middle")
    )
    css = (
        ".bob{animation:bob 5s ease-in-out infinite alternate}@keyframes bob{from{transform:translateY(-4px)}to{transform:translateY(5px)}}"
        ".ripple{animation:rip 4s ease-in-out infinite alternate}@keyframes rip{from{opacity:.25}to{opacity:.65}}"
    )
    defs = (
        grad("bg", [(0, "#07052A"), (0.6, "#24105E"), (0.76, "#7A2A8E")])
        + grad("water", [(0, "#4A1A78"), (0.4, "#1A0B45"), (1, "#080420")])
        + radial("warm", [(0, "#FFB45E", 0.55), (1, "#FFB45E", 0)]) + radial("hot", [(0, MAGENTA, 0.7), (1, MAGENTA, 0)])
    )
    panel("smruti.svg", w, h, art, defs, css, "SMRUTI: ten years of health reports, remembered as one story.", edge="#FF8A3D")


def amarart():
    w, h = 600, 480
    r = rng(33)
    x0, y0, cell = 40, 140, 26
    cols, rows = 19, 10
    noise = "".join(
        f'<rect class="px" style="animation-delay:{(c * 0.05 + r.uniform(0, 1.6)):.2f}s" x="{x0 + c * cell}" y="{y0 + q * cell}" width="{cell}" height="{cell}" fill="{r.choice([CYAN, MAGENTA, VIOLET, ELECTRIC, "#12062E", "#F2ECFF", "#4A1590"])}"/>'
        for q in range(rows) for c in range(cols)
    )
    scene = (
        '<g clip-path="url(#canvas)"><rect x="40" y="140" width="494" height="260" fill="url(#dusk)"/>'
        '<circle cx="372" cy="246" r="70" fill="url(#sun)"/>'
        '<path d="M40 352L190 216L214 236L236 212L390 352Z" fill="#2A1070"/><path d="M190 216L214 236L236 212L272 246L250 256L232 240L212 262L190 244L160 258L152 250Z" fill="#F2ECFF"/>'
        '<path d="M40 344C160 330 300 352 534 338V400H40Z" fill="#12062E"/>'
        f'<path d="M404 356V262M470 356V262" stroke="#FF2E63" stroke-width="10"/><path d="M382 252C420 262 454 262 492 252V264C454 272 420 272 382 264ZM394 282H480V290H394Z" fill="#FF2E63"/>'
        '<path d="M96 344C98 316 90 300 74 286M88 312C96 300 108 294 118 294" stroke="#07031A" stroke-width="5" fill="none"/>'
        '<g fill="#FF8FD8"><circle cx="70" cy="284" r="19"/><circle cx="94" cy="272" r="21"/><circle cx="120" cy="290" r="17"/><circle cx="52" cy="298" r="12"/></g></g>'
    )
    art = (
        f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
        + text("Amar Art", 42, 78, 52, "title")
        + text("Say it. See it.", 42, 118, 27, "bold", "#D9CCFF")
        + scene + noise
        + f'<rect x="40" y="140" width="494" height="260" fill="none" stroke="{CYAN}" stroke-width="2.5"/>'
        + text("A sentence goes in, a picture comes out.", 40, 446, 26, "bold")
    )
    css = ".px{opacity:0;animation:px 9s ease-in-out infinite both}@keyframes px{0%,8%{opacity:1}30%,82%{opacity:0}96%,100%{opacity:1}}"
    defs = (
        grad("bg", [(0, "#0A2A5E"), (1, "#07041C")]) + grad("dusk", [(0, "#2A1070"), (0.6, "#C41CB4"), (1, "#FF8A6B")])
        + grad("sun", [(0, "#FFF4C2"), (1, "#FF5FB0")]) + '<clipPath id="canvas"><rect x="40" y="140" width="494" height="260"/></clipPath>'
    )
    panel("amarart.svg", w, h, art, defs, css, "Amar Art: a sentence goes in, a picture comes out.", right=SLANT, edge=CYAN)


def agent():
    w, h = 600, 480
    steps = ["Split the task into steps", "Write the code", "Debug it", "Optimize it"]
    rows = "".join(
        f'<g class="step s{i}"><path d="M74 {216 + i * 46}l7 8 14-17" fill="none" stroke="{CYAN}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + text(s, 112, 226 + i * 46, 27, "bold") + "</g>"
        for i, s in enumerate(steps)
    )
    art = (
        f'<rect width="{w}" height="{h}" fill="url(#bg)"/>'
        + text("Coding agent", 58, 78, 46, "title")
        + text("LLMs and LangChain, on a mission.", 54, 118, 27, "bold", "#D9CCFF")
        + f'<rect x="44" y="146" width="516" height="256" rx="10" fill="#05030F" opacity=".9"/><rect x="44" y="146" width="516" height="256" rx="10" fill="none" stroke="{VIOLET}" stroke-width="2.5"/>'
        + f'<circle cx="66" cy="166" r="6" fill="{MAGENTA}"/><circle cx="86" cy="166" r="6" fill="{VIOLET}"/><circle cx="106" cy="166" r="6" fill="{CYAN}"/>'
        + rows
        + f'<rect class="caret" x="74" y="376" width="14" height="4" fill="{CYAN}"/>'
        + text("Made developers 25% more productive.", 30, 446, 27, "bold")
    )
    css = (
        ".step{animation:step 10s steps(1) infinite both}@keyframes step{0%{opacity:.25}8%,94%{opacity:1}95%,100%{opacity:.25}}"
        ".s1{animation-delay:1s}.s2{animation-delay:2s}.s3{animation-delay:3s}.caret{animation:caret 1s steps(1) infinite}@keyframes caret{50%{opacity:0}}"
    )
    panel("agent.svg", w, h, art, grad("bg", [(0, "#2B0E6B"), (1, "#0A0424")]), css,
          "Coding agent: splits a task into steps, writes the code, debugs it and optimizes it.", left=SLANT, edge=VIOLET)


def build():
    neurocore(), einstein(), amariq(), smruti(), amarart(), agent()


if __name__ == "__main__":
    build()
