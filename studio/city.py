"""Eyecatch, neon street, night train, next-episode preview, and link plates."""
import math

from kit import *
from opening import cat, figure, skyline


def star(cx, cy, r):
    return poly([(cx + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5), cy - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5)) for i in range(10)])


def ranks():
    w, h = 1200, 520
    dots = "".join(
        f"M{x + (y // 22 % 2) * 11} {y}m-{q} 0a{q} {q} 0 1 0 {n(2 * q)} 0a{q} {q} 0 1 0 -{n(2 * q)} 0"
        for y in range(0, h + 22, 22) for x in range(0, 620, 22)
        for q in [round(max(0, 9.5 * (1 - math.hypot(x - 30, y - h) / 620)), 1)] if q > 1
    )
    rows = [
        ("Candidate Master", "Codeforces", CYAN),
        ("Six stars", "CodeChef", "#FFE27A"),
        ("Top 200", "Meta Hacker Cup, final round", MAGENTA),
        ("Winner, twice", "Codewars at Newton School, 2024 and 2025", VIOLET),
    ]
    strips = ""
    for i, (big, small, c) in enumerate(rows):
        y, x = 34 + i * 116, 640 - i * 26
        stars = "".join(f'<path d="{star(x + 326 + k * 44, y + 38, 17)}" fill="#FFE27A"/>' for k in range(6)) if i == 1 else ""
        strips += (
            f'<g class="in" style="animation-delay:{i * 0.12:.2f}s"><path d="M{x + 24} {y}H1260V{y + 100}H{x}Z" fill="#0A0424"/><path d="M{x + 24} {y}h12L{x + 12} {y + 100}h-12Z" fill="{c}"/>'
            + text(big, x + 58, y + 50, 37, "title") + text(small, x + 54, y + 84, 26, "bold", "#D9CCFF") + stars + "</g>"
        )
    one = outline("#1", 44, 330, 300, "title")
    body = (
        f'<g clip-path="url(#f)"><rect width="{w}" height="{h}" fill="url(#hot)"/><path d="{dots}" fill="#5A0FA0" opacity=".55"/>'
        f'<path d="M700 0H1200V520H560Z" fill="#2A0C6B"/><path d="M700 0h16L576 520h-16Z" fill="#fff"/>'
        f'<path d="{one}" fill="{CYAN}" transform="translate(-9 7)"/><path d="{one}" fill="#1A0545" transform="translate(9 9)"/><path class="one" d="{one}" fill="#fff"/>'
        + text("in Visakhapatnam", 50, 408, 46, "title", "#fff") + text("on Codeforces", 50, 456, 34, "bold", "#fff")
        + strips + "</g>"
    )
    css = (
        ".in{animation:in .7s cubic-bezier(.2,.9,.2,1) both}@keyframes in{from{transform:translateX(640px)}}"
        ".one{animation:one 5s steps(1) infinite}@keyframes one{0%,100%{transform:none}50%{transform:translate(-8px,3px)}52%{transform:translate(7px,-3px)}54%{transform:none}}"
    )
    defs = grad("hot", [(0, "#FF2BD6"), (1, "#8B1DE0")], 0, 0, 1, 1) + '<clipPath id="f"><path d="M0 30L1200 0V490L0 520Z"/></clipPath>'
    save("ranks.svg", w, h, body, defs, css, "Ranked #1 in Visakhapatnam on Codeforces. Candidate Master, CodeChef six stars, Meta Hacker Cup top 200.")


def street():
    w, h, ground = 1200, 760, 566
    r = rng(17)

    def board(s, x, y, size, color, name="title", flick=False, solid=False):
        tw = width(s, size, name)
        bw, bh = tw + size * 0.9, size * 1.65
        d = f"M{n(x)} {n(y)}h{n(bw)}v{n(bh)}h{n(-bw)}z"
        label = (
            text(s, x + bw / 2, y + bh * 0.68, size, name, "#0A0424", "middle") if solid
            else neon(s, x + bw / 2, y + bh * 0.68, size, name, color, "middle", spread=0.45)
        )
        back = f'<path d="{d}" fill="{color if solid else "#0A0424"}"/>' + glow(d, color, 2.5, 0.9)
        return f'<g class="{"flick" if flick else ""}" style="animation-delay:-{r.uniform(0, 6):.1f}s">{back}{label}</g>'

    left = [("PyTorch", 26, 176, 50, "#FF6A3D"), ("LangChain", 40, 286, 38, CYAN, "title", False, True), ("TensorFlow", 22, 372, 34, "#FFB45E"),
            ("Stable Diffusion", 60, 450, 26, MAGENTA, "title", True), ("OpenCV", 330, 200, 26, VIOLET), ("CUDA", 392, 270, 24, "#7CFF6B", "title", False, True), ("OpenAI API", 360, 366, 20, CYAN)]
    right = [("React", 958, 172, 50, CYAN), ("Node.js", 916, 284, 42, "#7CFF6B", "title", True), ("AWS", 1030, 378, 42, "#FFB45E", "title", False, True),
             ("MongoDB", 850, 470, 28, "#7CFF6B"), ("MySQL", 1076, 482, 21, ELECTRIC), ("Express", 762, 214, 25, MAGENTA), ("Linux", 760, 286, 24, "#FFE27A", "title", False, True), ("Git", 768, 372, 22, "#FF6A3D")]
    banners = [("Python", 252, 62, 44, "#FFE27A"), ("Java", 494, 46, 34, "#FF6A3D"), ("C++", 640, 52, 34, ELECTRIC), ("JavaScript", 756, 72, 30, "#FFE27A"), ("TypeScript", 992, 50, 24, CYAN)]

    def banner(s, x, y, size, c):
        tw = width(s, size, "title") + size * 0.8
        bh = size * 1.6
        return (
            f'<path d="M{n(x + 10)} {y - 26}V{y}M{n(x + tw - 10)} {y - 26}V{y}" stroke="#3A1A80" stroke-width="2"/>'
            f'<path d="M{x} {y}h{n(tw)}v{n(bh)}h{n(-tw)}z" fill="{c}"/>' + text(s, x + tw / 2, y + bh * 0.68, size, "title", "#0A0424", "middle")
        )

    signs = "".join(board(*a) for a in left + right)
    facade = lambda pts, c: f'<path d="{poly(pts)}" fill="{c}"/>'
    walls = (
        facade([(0, 0), (330, 0), (330, ground), (0, h)], "#130737") + facade([(330, 60), (486, 130), (486, ground), (330, ground)], "#1C0B4D")
        + facade([(1200, 0), (880, 0), (880, ground), (1200, h)], "#130737") + facade([(880, 60), (724, 130), (724, ground), (880, ground)], "#1C0B4D")
    )
    panes = "".join(
        f'<path d="M{x} {y}h24v34h-24z" fill="{r.choice(["#FFB8F2", "#8FB2FF", "#FFE3A8", "#5B35B8"])}" opacity="{r.choice([0.25, 0.5, 0.75])}"/>'
        for x in list(range(20, 300, 46)) + list(range(900, 1180, 46)) for y in range(30, 540, 62) if r.random() < 0.5
    )
    shops = (
        f'<path d="M330 500H470V{ground}H330Z" fill="#FF9BEF" opacity=".55"/><path d="M318 492H482L470 512H330Z" fill="{MAGENTA}"/>'
        f'<path d="M740 500H880V{ground}H740Z" fill="#8FF4FF" opacity=".5"/><path d="M728 492H892L880 512H740Z" fill="{ELECTRIC}"/>'
    )
    wx, wy = 604, ground + 96
    canopy = f"M{wx} {wy - 232}C{wx - 58} {wy - 230} {wx - 104} {wy - 200} {wx - 116} {wy - 162}C{wx - 98} {wy - 172} {wx - 78} {wy - 172} {wx - 60} {wy - 162}C{wx - 42} {wy - 172} {wx - 18} {wy - 172} {wx} {wy - 162}C{wx + 18} {wy - 172} {wx + 42} {wy - 172} {wx + 60} {wy - 162}C{wx + 78} {wy - 172} {wx + 98} {wy - 172} {wx + 116} {wy - 162}C{wx + 104} {wy - 200} {wx + 58} {wy - 230} {wx} {wy - 232}Z"
    ribs = f"M{wx} {wy - 232}C{wx - 30} {wy - 214} {wx - 54} {wy - 192} {wx - 60} {wy - 162}M{wx} {wy - 232}C{wx + 30} {wy - 214} {wx + 54} {wy - 192} {wx + 60} {wy - 162}M{wx} {wy - 244}V{wy - 162}"
    walker = (
        f'<path d="M{wx + 34} {wy - 168}V{wy - 70}" stroke="#D9CCFF" stroke-width="3"/>' + figure(wx, wy, 0.5)
        + glow(canopy, CYAN, 2, 0.8) + f'<path d="{canopy}" fill="#1FB9D6"/><path d="{ribs}" stroke="#0A4A6E" stroke-width="2.5" fill="none"/>'
    )
    rain = "".join(f"M{r.randint(0, 1260)} {r.randint(-200, h)}l-5 24" for _ in range(130))
    body = (
        '<g clip-path="url(#f)">'
        f'<rect width="{w}" height="{h}" fill="url(#sky)"/><circle cx="605" cy="330" r="250" fill="url(#far)"/>'
        + skyline(9, 470, 740, ground, 90, 260, "#3A1180", ["#FFB8F2", CYAN], 0.6)
        + walls + panes + shops
        + f'<path d="M0 {h}L330 {ground}H880L1200 {h}Z" fill="url(#road)"/>'
        + f'<path d="M0 34Q600 96 1200 30M0 60Q600 10 1200 74" stroke="#3A1A80" stroke-width="2.5" fill="none"/>'
        + "".join(banner(*b) for b in banners) + f'<g id="signs">{signs}</g>'
        + f'<g clip-path="url(#wet)"><use href="#signs" transform="translate(0 {ground * 1.5 + 58}) scale(1 -.5)" opacity=".34"/>'
        + "".join(f'<rect y="{y}" width="{w}" height="4" fill="#0A0424" opacity=".55"/>' for y in range(ground + 6, h, 13))
        + "</g>" + walker + cat(722, ground + 96, 0.95)
        + f'<path class="rain" d="{rain}" stroke="#BFD4FF" stroke-width="1.3" opacity=".3"/></g>'
    )
    css = (
        ".flick{animation:flick 6s steps(1) infinite}@keyframes flick{0%,100%{opacity:1}30%{opacity:.3}32%{opacity:1}34%{opacity:.45}37%{opacity:1}}"
        ".rain{animation:fall .8s linear infinite}@keyframes fall{to{transform:translate(-42px,200px)}}"
        ".tail{transform-origin:12px -2px;animation:tail 3.4s ease-in-out infinite alternate}@keyframes tail{from{transform:rotate(-8deg)}to{transform:rotate(20deg)}}"
    )
    defs = (
        grad("sky", [(0, "#07052A"), (0.45, "#4A1590"), (0.75, MAGENTA)]) + radial("far", [(0, "#FFC4F4", 0.9), (0.4, MAGENTA, 0.45), (1, MAGENTA, 0)])
        + grad("road", [(0, "#5A1899"), (0.4, "#1D0A4E"), (1, "#0A0424")]) + grad("rim", [(0, CYAN), (1, MAGENTA)], 0, 0, 1, 0) + grad("scarf", [(0, "#6A12B0"), (0.5, MAGENTA), (1, "#C414A8")], 0, 0, 1, 0)
        + f'<clipPath id="wet"><path d="M0 {h}V{ground + 60}L330 {ground}H880L1200 {ground + 60}V{h}Z"/></clipPath><clipPath id="f"><path d="M0 0L1200 26V760L0 734Z"/></clipPath>'
    )
    save("street.svg", w, h, body, defs, css, "Neon street signs naming the tools Amaresh works with.")


def train():
    w, h, sea = 1200, 600, 392
    r = rng(31)
    stops = [
        ("Sept 2023", "VIIT", "B.Tech in IT", "CGPA 8.96"), ("Oct 2024", "AWS", "Cloud and data", "virtual intern"),
        ("Jan 2025", "Google", "AI and ML", "virtual intern"), ("June 2026", "Candela", "SDE intern", "on board now"),
        ("July 2027", "Graduation", "End of the line,", "start of the next"),
    ]
    here = 3
    sx = lambda i: 128 + i * 236
    route = f"M{sx(0)} 138H{sx(4)}"
    marks = ""
    for i, (date, name, a, b) in enumerate(stops):
        c = MAGENTA if i == here else CYAN if i < here else "#8E7CC4"
        ring = f'<circle class="ping" cx="{sx(i)}" cy="138" r="22" fill="{MAGENTA}" opacity=".35"/>' if i == here else ""
        marks += (
            ring + f'<circle cx="{sx(i)}" cy="138" r="13" fill="#0A0424" stroke="{c}" stroke-width="6"/>'
            + text(date, sx(i), 106, 23, "bold", c if i != 4 else "#C6B8F0", "middle") + text(name, sx(i), 194, 29, "title", BONE, "middle")
            + text(a, sx(i), 228, 25, "bold", "#D9CCFF", "middle") + (text(b, sx(i), 258, 25, "bold", "#D9CCFF", "middle") if b else "")
        )
    car = lambda x, front: (
        (f'<path d="M{x} 316H{x + 214}C{x + 262} 316 {x + 292} 340 {x + 304} 378H{x}Z" fill="#241060" stroke="{VIOLET}" stroke-width="2.5"/>'
         f'<path d="M{x + 222} 326C{x + 250} 328 {x + 272} 338 {x + 283} 354H{x + 222}Z" fill="{CYAN}" opacity=".85"/><circle cx="{x + 292}" cy="368" r="5" fill="#fff"/>' if front
         else f'<path d="M{x} 316H{x + 264}V378H{x}Z" fill="#241060" stroke="{VIOLET}" stroke-width="2.5"/>')
        + "".join(f'<path d="M{x + 18 + k * 40} 328h28v24h-28z" fill="#FFE9B0"/>' for k in range(5 if front else 6))
        + f'<path d="M{x} 364H{x + (296 if front else 264)}" stroke="{MAGENTA}" stroke-width="5"/>'
    )
    cars = car(20, False) + car(290, False) + car(560, True)
    glints = "".join(f"M{r.randint(20, 860)} {y}h{r.randint(14, 60)}" for y in range(sea + 34, 512, 8) for _ in range(9))
    ticker = "Now arriving: Candela Technologies. Python automation for Wi-Fi testing, LLM systems for internal tools."
    tw = width(ticker, 34, "led") + 160
    led = text(ticker, 0, 568, 34, "led", "#FFB03B")
    body = (
        f'<g clip-path="url(#f)"><rect width="{w}" height="{h}" fill="url(#sky)"/>'
        f'<path d="{"".join(f"M{r.randint(0, w)} {r.randint(0, 300)}h2" for _ in range(110))}" stroke="#fff" stroke-width="2" opacity=".45"/>'
        + skyline(23, 0, 1210, sea, 14, 74, "#22105A", ["#FFB8F2", CYAN, "#FFE3A8"], 0.4)
        + f'<rect y="{sea}" width="{w}" height="140" fill="url(#sea)"/>'
        + glow(route, ELECTRIC, 5, 0.8) + marks
        + f'<path class="shine" d="{glints}" stroke="#FFE9B0" stroke-width="3" stroke-linecap="round" opacity=".5"/>'
        + f'<g class="train">{cars}<path d="M868 368L1200 322V378H868Z" fill="url(#lamp)"/></g>'
        + f'<path d="M0 384H1200" stroke="#0A0424" stroke-width="12"/><path d="M0 379H1200" stroke="{VIOLET}" stroke-width="2"/>'
        + f'<path d="{"".join(f"M{x} 384v34" for x in range(40, 1200, 96))}" stroke="#0A0424" stroke-width="12"/>'
        + f'<rect y="522" width="{w}" height="78" fill="#050208"/><path d="M0 522H1200" stroke="#3A2A10" stroke-width="3"/>'
        + f'<g class="led">{led}<g transform="translate({n(tw)} 0)">{led}</g></g></g>'
    )
    css = (
        ".train{animation:arrive 5s cubic-bezier(.1,.7,.2,1) both}@keyframes arrive{from{transform:translateX(-960px)}}"
        ".ping{transform-origin:836px 138px;animation:ping 2s ease-out infinite}@keyframes ping{from{transform:scale(.7);opacity:.7}to{transform:scale(1.9);opacity:0}}"
        f".led{{animation:led 24s linear infinite;transform:translateX(30px)}}@keyframes led{{from{{transform:translateX(30px)}}to{{transform:translateX({n(30 - tw)}px)}}}}"
        ".shine{animation:shine 3s ease-in-out infinite alternate}@keyframes shine{from{opacity:.2}to{opacity:.6}}"
    )
    defs = (
        grad("sky", [(0, "#06042A"), (0.45, "#1D0E5C"), (0.66, "#7A2AA8")]) + grad("sea", [(0, "#4A1A90"), (1, "#0D0530")])
        + grad("lamp", [(0, "#FFF6D0", 0.7), (1, "#FFF6D0", 0)], 0, 0, 1, 0) + f'<clipPath id="f"><rect width="{w}" height="{h}" rx="14"/></clipPath>'
    )
    save("train.svg", w, h, body, defs, css, "Career line: Vignan's Institute of Information Technology, AWS, Google, Candela Technologies (current stop), graduation in July 2027.")


def preview():
    w, h, sea = 1200, 560, 400
    r = rng(44)
    sun = (842, 330)
    slats = "".join(f'<rect x="600" y="{y}" width="500" height="{t}" fill="#E03AA8"/>' for y, t in [(330, 3), (352, 5), (374, 8)])
    glints = "".join(f"M{n(sun[0] - q / 2 + r.gauss(0, 24 + (y - sea) * 0.4))} {y}h{n(q)}" for y in range(sea + 8, 500, 8) for q in [r.uniform(30, 150)])
    body = (
        f'<g clip-path="url(#f)"><rect width="{w}" height="{h}" fill="url(#sky)"/><circle cx="{sun[0]}" cy="{sun[1]}" r="360" fill="url(#aura)"/>'
        f'<g clip-path="url(#up)"><circle cx="{sun[0]}" cy="{sun[1]}" r="172" fill="url(#sun)"/></g>'
        + skyline(13, 0, 620, sea, 20, 90, "#4A1590", ["#FFE3A8", "#FFB8F2"], 0.4) + skyline(29, 1010, 1210, sea, 20, 110, "#4A1590", ["#FFE3A8", "#FFB8F2"], 0.4)
        + f'<rect y="{sea}" width="{w}" height="{h - sea}" fill="url(#sea)"/><path class="shine" d="{glints}" stroke="#FFE9B0" stroke-width="4" stroke-linecap="round"/>'
        + f'<path d="M0 560V506H1200V560Z" fill="#0A0424"/><path d="M0 506H1200" stroke="#FFC98A" stroke-width="2.5"/>'
        + figure(842, 507, 0.92) + cat(948, 507, 1)
        + '<rect width="720" height="560" fill="url(#shade)"/>'
        + f'<rect x="44" y="44" width="62" height="272" fill="{MAGENTA}"/>' + vertical("次回予告", 75, 54, 56, "title", "#fff", 1.1)
        + text("Next episode", 140, 90, 46, "title") + text("I graduate in 2027.", 140, 164, 46, "bold")
        + text("Whose team do I join?", 140, 218, 46, "bold")
        + text("Open to software engineer", 140, 280, 31, "bold", "#FFE3F8") + text("and AI/ML engineer roles.", 140, 318, 31, "bold", "#FFE3F8")
        + text("つづく", 1164, 72, 40, "title", "#fff", "end") + "</g>"
    )
    css = (
        ".shine{animation:shine 3s ease-in-out infinite alternate}@keyframes shine{from{opacity:.45}to{opacity:.95}}"
        ".tail{transform-origin:12px -2px;animation:tail 3.4s ease-in-out infinite alternate}@keyframes tail{from{transform:rotate(-8deg)}to{transform:rotate(20deg)}}"
    )
    defs = (
        grad("sky", [(0, "#1D0E5C"), (0.4, "#8A1FA8"), (0.72, "#FF6FA8")]) + grad("sea", [(0, "#C42A9C"), (0.5, "#4A1590"), (1, "#1D0A4E")])
        + grad("sun", [(0, "#FFF9D8"), (0.6, "#FFC46B"), (1, "#FF5FA0")]) + radial("aura", [(0, "#FFD9A0", 0.8), (1, "#FF6FA8", 0)])
        + grad("rim", [(0, "#FFE9B0"), (1, MAGENTA)], 0, 0, 1, 0) + grad("scarf", [(0, "#6A12B0"), (0.5, MAGENTA), (1, "#C414A8")], 0, 0, 1, 0)
        + grad("shade", [(0, "#0A0424", 0.8), (0.7, "#0A0424", 0.55), (1, "#0A0424", 0)], 0, 0, 1, 0)
        + f'<clipPath id="up"><rect width="{w}" height="{sea}"/></clipPath><clipPath id="f"><path d="M0 0H1200V534L0 560Z"/></clipPath>'
    )
    save("preview.svg", w, h, body, defs, css, "Next episode: I graduate in 2027. Whose team do I join?")


def plates():
    for name, label, c in [("link-linkedin", "LinkedIn", CYAN), ("link-portfolio", "Portfolio", MAGENTA), ("link-github", "All repositories", VIOLET)]:
        w, h = 400, 104
        d = f"M24 8H{w - 8}L{w - 24} {h - 8}H8Z"
        body = f'<path d="{d}" fill="#0A0424"/>{glow(d, c, 3, 0.8)}' + neon(label, w / 2, 65, 35, "title", c, "middle", spread=0.4)
        save(name + ".svg", w, h, body, title=label)


def build():
    ranks(), street(), train(), preview(), plates()


if __name__ == "__main__":
    build()
