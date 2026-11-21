"""Generates the animated SVGs for the musticevik GitHub profile README.
Run: python build.py <out_dir>
"""
import sys, os
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)

BG = "#0d1117"
CARD = "#10161e"
BORDER = "#222b36"
TEXT = "#e6edf3"
MUTED = "#8b949e"
DIM = "#3a4552"
ACC = "#2ECC71"
TEAL = "#2CB1BC"
RED = "#f87171"
SANS = "-apple-system, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def save(name, body):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body)


def chip(x, y, label, size=15):
    w = int(len(label) * size * 0.62) + 28
    return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="9" fill="none" stroke="{ACC}" stroke-opacity=".55"/>'
            f'<text x="{x+14}" y="{y+22}" font-family="{MONO}" font-size="{size}" fill="{ACC}" '
            f'textLength="{len(label)*size*0.6:.1f}" lengthAdjust="spacingAndGlyphs">{esc(label)}</text>', w)


def chips(x, y, labels):
    out, cx = [], x
    for l in labels:
        s, w = chip(cx, y, l)
        out.append(s)
        cx += w + 12
    return "".join(out)


def para(x, y, lines, size=19, color=MUTED, lh=29):
    return "".join(f'<text x="{x}" y="{y+i*lh}" font-family="{SANS}" font-size="{size}" fill="{color}">{esc(l)}</text>'
                   for i, l in enumerate(lines))


def card(w, h, eyebrow, title, lines, chip_labels, stack, visual, extra_style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>{extra_style}</style>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{CARD}" stroke="{BORDER}"/>
<text x="44" y="62" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{ACC}">{esc(eyebrow)}</text>
<text x="44" y="112" font-family="{SANS}" font-size="40" font-weight="700" fill="{TEXT}">{esc(title)}</text>
{para(44, 152, lines)}
{chips(44, 152 + len(lines)*29 + 6, chip_labels)}
<text x="44" y="{h-34}" font-family="{MONO}" font-size="15" fill="{MUTED}">{esc(stack)}</text>
<path d="M{w-62} 40 l18 0 l0 18 M{w-44} 40 l-20 20" stroke="{MUTED}" stroke-width="2" fill="none"/>
{visual}
</svg>'''


# ---------------------------------------------------------------- hero
def typing_hero():
    W, H = 1200, 440
    roles = [
        "shipping Neurofast on Google Play",
        "building Switch!, a two-world runner",
        "gating risky npm & PyPI packages",
        "turning ML models into products",
    ]
    fs, cw = 24, 24 * 0.6
    x0, y0 = 74, 270
    slot = 4.5
    T = slot * len(roles)
    type_dt, erase_dt = 0.055, 0.02

    def timeline(i):
        n = len(roles[i])
        pts = [(0.0, 0)]
        s = i * slot
        for k in range(1, n + 1):
            pts.append((s + k * type_dt, k))
        hold_end = s + slot - n * erase_dt - 0.15
        for k in range(n - 1, -1, -1):
            pts.append((hold_end + (n - k) * erase_dt, k))
        pts.append((T, 0))
        return pts

    defs, texts, cur_pts = [], [], []
    for i, r in enumerate(roles):
        pts = timeline(i)
        cur_pts.extend(pts[1:-1])
        kt = ";".join(f"{t/T:.5f}" for t, _ in pts)
        vals = ";".join(f"{(k*cw + (2 if k else 0)):.1f}" for _, k in pts)
        defs.append(f'<clipPath id="c{i}"><rect x="{x0+28}" y="{y0-30}" height="40" width="0">'
                    f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" dur="{T}s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
        texts.append(f'<text x="{x0+28}" y="{y0}" clip-path="url(#c{i})" font-family="{MONO}" font-size="{fs}" fill="{TEXT}" '
                     f'textLength="{len(r)*cw:.1f}" lengthAdjust="spacingAndGlyphs">{esc(r)}</text>')
    cur_pts = sorted(cur_pts)
    cur_pts = [(0.0, 0)] + cur_pts + [(T, 0)]
    kt = ";".join(f"{t/T:.5f}" for t, _ in cur_pts)
    vals = ";".join(f"{x0+30+k*cw:.1f}" for _, k in cur_pts)
    cursor = (f'<rect class="blink" x="{x0+30}" y="{y0-21}" width="12" height="26" rx="2" fill="{ACC}">'
              f'<animate attributeName="x" values="{vals}" keyTimes="{kt}" dur="{T}s" calcMode="discrete" repeatCount="indefinite"/></rect>')

    # phone mock with real Neurofast week (minutes/day)
    week = [300, 325, 610, 285, 245, 430, 210]
    px, py, pw, ph = 880, 46, 214, 360
    bars = []
    bw, gap, base, maxh = 16, 9, py + 318, 84
    bx0 = px + (pw - (7 * bw + 6 * gap)) / 2
    for i, m in enumerate(week):
        h = m / max(week) * maxh
        col = ACC if i == 6 else "#2a3a33"
        bars.append(f'<rect class="bar" style="animation-delay:{0.15*i:.2f}s" x="{bx0+i*(bw+gap):.1f}" y="{base-h:.1f}" width="{bw}" height="{h:.1f}" rx="4" fill="{col}"/>')
    r = 58
    circ = 2 * 3.14159 * r
    ring_cx, ring_cy = px + pw / 2, py + 150

    dots = []
    for gx in range(0, 8):
        for gy in range(0, 6):
            x, y = 760 + gx * 52, 40 + gy * 70
            d = ((gx * 7 + gy * 3) % 10) * 0.4
            dots.append(f'<circle class="dot" style="animation-delay:{d:.1f}s" cx="{x}" cy="{y}" r="1.6" fill="{ACC}"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{ACC}" stop-opacity=".30"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>
<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".35" stop-color="{BG}" stop-opacity="0"/></linearGradient>
{"".join(defs)}
</defs>
<style>
.blink{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.dot{{opacity:.15;animation:tw 4s ease-in-out infinite}}
@keyframes tw{{50%{{opacity:.7}}}}
.glow{{transform-box:fill-box;transform-origin:center;animation:breathe 5s ease-in-out infinite}}
@keyframes breathe{{50%{{transform:scale(1.12);opacity:.7}}}}
.ring{{animation:ring 9s cubic-bezier(.3,.7,.2,1) infinite}}
@keyframes ring{{0%{{stroke-dashoffset:{circ:.1f}}}35%,85%{{stroke-dashoffset:{circ*(1-0.72):.1f}}}100%{{stroke-dashoffset:{circ:.1f}}}}}
.bar{{transform-box:fill-box;transform-origin:50% 100%;animation:grow 9s cubic-bezier(.3,.7,.2,1) infinite both}}
@keyframes grow{{0%{{transform:scaleY(0)}}30%,85%{{transform:scaleY(1)}}100%{{transform:scaleY(0)}}}}
.score{{animation:fadein 9s ease infinite}}
@keyframes fadein{{0%,20%{{opacity:0}}35%,85%{{opacity:1}}100%{{opacity:0}}}}
.scan{{animation:scan 6s linear infinite}}
@keyframes scan{{0%{{transform:translateY(0)}}100%{{transform:translateY(340px)}}}}
</style>
<rect width="{W}" height="{H}" rx="18" fill="{BG}"/>
{"".join(dots)}
<rect width="{W}" height="{H}" fill="url(#fadeL)"/>
<ellipse class="glow" cx="{ring_cx}" cy="{py+180}" rx="230" ry="210" fill="url(#glow)"/>

<text x="{x0}" y="96" font-family="{MONO}" font-size="16" letter-spacing="4" fill="{MUTED}">MOBILE · MACHINE LEARNING · COMPUTER ENGINEERING</text>
<text x="{x0-4}" y="190" font-family="{SANS}" font-size="84" font-weight="800" fill="{TEXT}" letter-spacing="-2">Mustafa Çevik</text>
<text x="{x0}" y="{y0}" font-family="{MONO}" font-size="{fs}" fill="{ACC}">&gt;</text>
{"".join(texts)}
{cursor}
<text x="{x0}" y="342" font-family="{SANS}" font-size="20" fill="{MUTED}">Computer Engineering · TOBB University of Economics and Technology</text>
<text x="{x0}" y="372" font-family="{SANS}" font-size="20" fill="{MUTED}">Independent mobile developer · Ankara, Türkiye</text>

<g>
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="34" fill="#0b0f14" stroke="#2b3542" stroke-width="2"/>
<rect x="{px+pw/2-30}" y="{py+12}" width="60" height="8" rx="4" fill="#1d2630"/>
<text x="{px+22}" y="{py+52}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MUTED}">DOPAMINE SCORE</text>
<circle cx="{ring_cx}" cy="{ring_cy}" r="{r}" fill="none" stroke="#1c2530" stroke-width="10"/>
<circle class="ring" cx="{ring_cx}" cy="{ring_cy}" r="{r}" fill="none" stroke="{ACC}" stroke-width="10" stroke-linecap="round"
 stroke-dasharray="{circ:.1f}" stroke-dashoffset="{circ:.1f}" transform="rotate(-90 {ring_cx} {ring_cy})"/>
<text class="score" x="{ring_cx}" y="{ring_cy+14}" text-anchor="middle" font-family="{SANS}" font-size="40" font-weight="800" fill="{TEXT}">72</text>
<text x="{px+22}" y="{py+236}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MUTED}">THIS WEEK · MIN/DAY</text>
{"".join(bars)}
</g>
</svg>'''


save("hero.svg", typing_hero())


# ---------------------------------------------------------------- Neurofast card
def neurofast():
    W, H = 1200, 360
    week = [300, 325, 610, 285, 245, 430, 210]
    labels = ["Fri", "Sat", "Sun", "Mon", "Tue", "Wed", "Thu"]
    vx, base, maxh, bw, gap = 790, 290, 170, 34, 18
    avg = sum(week) / 7
    s = []
    for i, m in enumerate(week):
        h = m / max(week) * maxh
        x = vx + i * (bw + gap)
        col = ACC if i == 6 else "#25362d"
        s.append(f'<rect class="b" style="animation-delay:{.12*i:.2f}s" x="{x}" y="{base-h:.1f}" width="{bw}" height="{h:.1f}" rx="6" fill="{col}"/>')
        s.append(f'<text x="{x+bw/2}" y="{base+24}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">{labels[i]}</text>')
    ay = base - avg / max(week) * maxh
    s.append(f'<line class="avg" x1="{vx-6}" x2="{vx+7*(bw+gap)-gap+6}" y1="{ay:.1f}" y2="{ay:.1f}" stroke="{TEAL}" stroke-width="2" stroke-dasharray="6 6"/>')
    s.append(f'<text class="avg" x="{vx-6}" y="{ay-8:.1f}" text-anchor="start" font-family="{MONO}" font-size="13" fill="{TEAL}">avg {int(avg)} min</text>')
    s.append(f'<text x="{vx}" y="78" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">ONE REAL WEEK IN THE APP</text>')
    s.append(f'<text class="avg" x="{vx+6*(bw+gap)+bw/2}" y="{base-210/610*maxh-12:.1f}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{ACC}">today</text>')
    style = ('.b{transform-box:fill-box;transform-origin:50% 100%;animation:g 8s cubic-bezier(.3,.7,.2,1) infinite both}'
             '@keyframes g{0%{transform:scaleY(0)}25%,88%{transform:scaleY(1)}100%{transform:scaleY(0)}}'
             '.avg{animation:f 8s ease infinite}@keyframes f{0%,22%{opacity:0}35%,85%{opacity:1}100%{opacity:0}}')
    return card(W, H, "LIVE ON GOOGLE PLAY · DIGITAL WELLBEING", "Neurofast",
                ["Screen-time tracker and app blocker for Android. Per-app usage,",
                 "a daily dopamine score, per-app limits, full-day blocks, focus",
                 "sessions and streaks. Usage data never leaves the phone."],
                ["Shipped solo", "EN + TR", "Free blocking · Pro"],
                "React Native · Expo · TypeScript · Supabase · RevenueCat · PostHog",
                "".join(s), style)


save("neurofast.svg", neurofast())


# ---------------------------------------------------------------- Switch! card
def switch():
    W, H = 1200, 360
    vx, vy, vw, vh = 760, 70, 380, 230
    mid = vy + vh / 2
    # obstacles: top world sparse, bottom world dense
    obs = []
    top = [(60, 34), (250, 46)]
    bot = [(20, 28), (120, 40), (190, 24), (290, 36), (350, 30)]
    for ox, oh in top:
        obs.append(f'<rect x="{ox}" y="{mid-oh}" width="18" height="{oh}" rx="3" fill="#0b0f14"/>')
    for ox, oh in bot:
        obs.append(f'<rect x="{ox}" y="{mid}" width="18" height="{oh}" rx="3" fill="#e6edf3"/>')
    for ox, oy in [(90, 30), (170, 18), (320, 40)]:
        obs.append(f'<circle cx="{ox}" cy="{mid+oy+40}" r="5" fill="{ACC}"/>')
    track = "".join(obs)
    style = ('.scroll{animation:sc 4s linear infinite}@keyframes sc{from{transform:translateX(0)}to{transform:translateX(-380px)}}'
             '.p{animation:sw 4s cubic-bezier(.7,0,.3,1) infinite}'
             '@keyframes sw{0%,18%{transform:translateY(0)}24%,52%{transform:translateY(26px)}58%,78%{transform:translateY(0)}84%,100%{transform:translateY(26px)}}'
             '.tap{transform-box:fill-box;transform-origin:center;animation:tp 4s ease-out infinite}'
             '@keyframes tp{0%,17%{opacity:0;transform:scale(.4)}20%{opacity:.8}30%{opacity:0;transform:scale(1.6)}55%{opacity:0;transform:scale(.4)}58%{opacity:.8}68%,100%{opacity:0;transform:scale(1.6)}}')
    vis = f'''<defs><clipPath id="vp"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="14"/></clipPath></defs>
<g clip-path="url(#vp)">
<rect x="{vx}" y="{vy}" width="{vw}" height="{vh/2}" fill="#e6edf3"/>
<rect x="{vx}" y="{mid}" width="{vw}" height="{vh/2}" fill="#06080b"/>
<g transform="translate({vx} 0)"><g class="scroll">{track}<g transform="translate(380 0)">{track}</g></g></g>
<g class="p"><rect x="{vx+70}" y="{mid-26}" width="26" height="26" rx="4" fill="{ACC}"/></g>
</g>
<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="14" fill="none" stroke="{BORDER}"/>
<circle class="tap" cx="{vx+vw-40}" cy="{vy+vh-36}" r="16" fill="none" stroke="{ACC}" stroke-width="3"/>
<text x="{vx}" y="{vy-18}" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">CALM WORLD  /  CHAOS WORLD · ONE TAP</text>'''
    return card(W, H, "MOBILE GAME · iOS & ANDROID", "Switch!",
                ["A minimalist arcade runner on two parallel worlds: a white",
                 "top and a black bottom. One tap switches sides. The worlds play",
                 "by different rules, so every switch is a risk-or-reward call."],
                ["One-tap control", "Two-world design", "No accounts"],
                "Mobile game · Game design · iOS & Android",
                vis, style)


save("switch.svg", switch())


# ---------------------------------------------------------------- SupplyGate card
def supplygate():
    W, H = 1200, 360
    vx, vy = 740, 70
    rows = [("requests 2.32.3", True), ("reqeusts 0.0.1", False), ("lodash 4.17.21", True),
            ("colors-js 9.9.9", False), ("numpy 2.1.2", True)]
    gate_x = vx + 250
    items = []
    n = len(rows)
    T = 10
    for i, (name, ok) in enumerate(rows):
        d = i * T / n
        col = ACC if ok else RED
        verdict = "PASS" if ok else "BLOCK"
        items.append(
            f'<g class="pk {"ok" if ok else "bad"}" style="animation-delay:{d:.1f}s">'
            f'<rect x="0" y="-16" width="200" height="32" rx="8" fill="#0b0f14" stroke="{DIM}"/>'
            f'<text x="14" y="5" font-family="{MONO}" font-size="14" fill="{TEXT}">{esc(name)}</text>'
            f'<g class="v"><rect x="210" y="-14" width="{60 if ok else 64}" height="28" rx="7" fill="{col}" fill-opacity=".14" stroke="{col}"/>'
            f'<text x="{240 if ok else 242}" y="5" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{col}">{verdict}</text></g></g>')
    style = (f'.pk{{opacity:0;animation:{T}s linear infinite both}}'
             f'.ok{{animation-name:ok}}.bad{{animation-name:bad}}'
             f'@keyframes ok{{0%{{opacity:0;transform:translate({vx}px,{vy+60}px)}}4%{{opacity:1}}'
             f'16%{{transform:translate({vx+120}px,{vy+60}px)}}20%{{transform:translate({vx+120}px,{vy+60}px)}}'
             f'32%{{opacity:1;transform:translate({vx+120}px,{vy+210}px)}}38%,100%{{opacity:0;transform:translate({vx+120}px,{vy+230}px)}}}}'
             f'@keyframes bad{{0%{{opacity:0;transform:translate({vx}px,{vy+60}px)}}4%{{opacity:1}}'
             f'16%{{transform:translate({vx+120}px,{vy+60}px)}}24%{{opacity:1;transform:translate({vx+120}px,{vy+60}px) rotate(0)}}'
             f'34%,100%{{opacity:0;transform:translate({vx+170}px,{vy+90}px) rotate(14deg)}}}}'
             '.v{opacity:0;animation:inherit;animation-name:v}'
             '@keyframes v{0%,14%{opacity:0}18%,30%{opacity:1}36%,100%{opacity:0}}'
             '.scanl{animation:sl 2s ease-in-out infinite alternate}@keyframes sl{from{transform:translateX(0)}to{transform:translateX(200px)}}')
    vis = f'''<text x="{vx}" y="{vy+8}" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">PIP / NPM INSTALL  →  RISK GATE</text>
<rect x="{vx+110}" y="{vy+34}" width="290" height="54" rx="12" fill="none" stroke="{ACC}" stroke-opacity=".35" stroke-dasharray="4 6"/>
<rect class="scanl" x="{vx+116}" y="{vy+38}" width="3" height="46" fill="{ACC}" opacity=".5"/>
<line x1="{vx+250}" y1="{vy+100}" x2="{vx+250}" y2="{vy+250}" stroke="{DIM}" stroke-dasharray="3 6"/>
<text x="{vx+262}" y="{vy+262}" font-family="{MONO}" font-size="13" fill="{ACC}">→ project</text>
{"".join(items)}'''
    return card(W, H, "SECURITY · SOFTWARE SUPPLY CHAIN · ML", "SupplyGate",
                ["A risk gate for npm and PyPI dependencies. Scores packages",
                 "before they enter a project, combining static signals with a",
                 "decision-model layer and a vulnerability-likelihood classifier."],
                ["npm + PyPI", "Typosquat-aware", "In development"],
                "Python · ML · Security research (BİL 420)",
                vis, style)


save("supplygate.svg", supplygate())


# ---------------------------------------------------------------- CV pipeline card
def cvpipe():
    W, H = 1200, 360
    stages = [("Parse", "OCR"), ("Anonymize", "name·age·photo"), ("Skills", "extract"),
              ("Match", "job fit"), ("Score", "Strategy"), ("Explain", "Memento")]
    vx, vy = 760, 82
    out = [f'<text x="{vx}" y="{vy-12}" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">PIPELINE · EVERY SCORE HAS A WHY</text>']
    T = 7.2
    for i, (a, b) in enumerate(stages):
        col, row = i % 2, i // 2
        x = vx + col * 200
        y = vy + 10 + row * 72
        d = i * T / 8
        out.append(f'<g class="st" style="animation-delay:{d:.2f}s">'
                   f'<rect x="{x}" y="{y}" width="176" height="52" rx="10" fill="#0b0f14" stroke="{DIM}"/>'
                   f'<rect class="hl" style="animation-delay:{d:.2f}s" x="{x}" y="{y}" width="176" height="52" rx="10" fill="{ACC}" fill-opacity=".10" stroke="{ACC}"/>'
                   f'<text x="{x+16}" y="{y+23}" font-family="{SANS}" font-size="17" font-weight="700" fill="{TEXT}">{i+1:02d} {esc(a)}</text>'
                   f'<text x="{x+16}" y="{y+42}" font-family="{MONO}" font-size="12" fill="{MUTED}">{esc(b)}</text></g>')
        if col == 0:
            out.append(f'<path d="M{x+178} {y+26} h18" stroke="{DIM}" stroke-width="2" marker-end="url(#ar)"/>')
        elif i < 5:
            out.append(f'<path d="M{x+88} {y+54} L{x-112} {y+70}" stroke="{DIM}" stroke-width="2" fill="none" marker-end="url(#ar)"/>')
    style = (f'.hl{{opacity:0;animation:h {T}s ease infinite}}'
             f'@keyframes h{{0%{{opacity:0}}4%,14%{{opacity:1}}24%,100%{{opacity:0}}}}')
    defs = f'<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8z" fill="{DIM}"/></marker></defs>'
    return card(W, H, "TEAM PROJECT · DESIGN PATTERNS · JAVA 21", "Explainable CV Screening",
                ["A pipeline that parses CVs, anonymizes name, age, gender and",
                 "photo, extracts skills, matches them to a job and scores the",
                 "candidate, then explains why. Template Method, Strategy, Memento."],
                ["Team Singleton · 4", "Java 21", "LLM + OCR"],
                "Java 21 · LLM API · OCR · OOP design patterns",
                defs + "".join(out), style)


save("cv-screening.svg", cvpipe())


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 120
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>.ln{{animation:ln 6s ease-in-out infinite}}@keyframes ln{{0%{{stroke-dashoffset:1100}}50%,80%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-1100}}}}</style>
<line class="ln" x1="50" y1="30" x2="1150" y2="30" stroke="{ACC}" stroke-width="2" stroke-dasharray="1100" stroke-dashoffset="1100" stroke-linecap="round"/>
<text x="600" y="84" text-anchor="middle" font-family="{SANS}" font-size="22" fill="{MUTED}">Building small products people actually keep on their phones.</text>
</svg>'''


save("footer.svg", footer())
print("ok")
