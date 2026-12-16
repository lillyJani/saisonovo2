from basis import *

I = {}


def icon(id_):
    def deko(fn):
        I[id_] = fn
        return fn
    return deko


KRAUT, KRAUT_D = '#5fa83f', '#438a2c'


def kraut(cx, cy, n=3, laenge=16, spreiz=22, hell=KRAUT, dunkel=KRAUT_D, breite=4.5):
    out = ''
    for k in range(n):
        w = -spreiz + k * (2 * spreiz / max(1, n - 1)) if n > 1 else 0
        out += blatt(cx, cy, laenge, breite, w, hell, dunkel)
    return out


def fieder(cx, cy, laenge, winkel, farbe='#5fa83f', dunkel='#438a2c'):
    """Gefiedertes Kraut (Möhre, Petersilie): Stiel mit kleinen Blättchen."""
    a = math.radians(winkel)
    ux, uy = math.sin(a), -math.cos(a)
    out = line(f"M{f(cx)} {f(cy)} L{f(cx + ux * laenge)} {f(cy + uy * laenge)}", dunkel, 1.8)
    for t in (0.45, 0.7, 0.95):
        x, y = cx + ux * laenge * t, cy + uy * laenge * t
        out += blatt(x, y, 6, 2.6, winkel - 45, farbe, dunkel) + blatt(x, y, 6, 2.6, winkel + 45, farbe, dunkel)
    return out


# ── Kohl & Köpfe ─────────────────────────────────────────────────────────────
def kopf(cx, cy, r, hell, dunkel, adern, aderfarbe, aussen=None):
    out = ''
    if aussen:
        out += blatt(cx, cy + 4, r + 8, r * 0.7, -70, *aussen) + blatt(cx, cy + 4, r + 8, r * 0.7, 70, *aussen)
    out += two(circle(cx, cy, r), hell, dunkel, r * 0.2, r * 0.15)
    lines = ''
    for k in range(adern):
        a = -60 + k * 120 / max(1, adern - 1)
        rad = math.radians(a)
        lines += line(f"M{f(cx + r * 0.1 * math.sin(rad))} {f(cy + r * 0.95)} Q{f(cx + r * 0.6 * math.sin(rad))} {f(cy)} {f(cx + r * 1.1 * math.sin(rad))} {f(cy - r * 0.9)}", aderfarbe, 1.6)
    out += clip_in(circle(cx, cy, r), lines)
    return out


@icon('weisskohl')
def _():
    return kopf(32, 35, 20, '#c8e39a', '#a4c975', 5, '#eef7dc', ('#8fc35a', '#6fa63d'))


@icon('rotkohl')
def _():
    return kopf(32, 35, 20, '#8a4a9a', '#68307a', 5, '#d3b4dc', ('#7a3a8c', '#5a2470'))


@icon('spitzkohl')
def _():
    d = "M32 8 C42 18 48 32 46 44 C44 53 38 57 32 57 C26 57 20 53 18 44 C16 32 22 18 32 8Z"
    out = blatt(32, 54, 26, 11, -40, '#8fc35a', '#6fa63d') + blatt(32, 54, 26, 11, 40, '#8fc35a', '#6fa63d')
    out += two(path(d), '#cfe7a0', '#a9cd78', 3, 2)
    out += clip_in(path(d), line("M32 56 L32 12", '#eef7dc', 1.6) + line("M32 50 Q24 36 25 20", '#eef7dc', 1.4) + line("M32 50 Q40 36 39 20", '#eef7dc', 1.4))
    return out


@icon('wirsing')
def _():
    out = blatt(32, 40, 26, 14, -70, '#6fae3e', '#528f2c') + blatt(32, 40, 26, 14, 70, '#6fae3e', '#528f2c')
    d = wellenkreis_d(32, 35, 19, 9, 1.4)
    out += two(path(d), '#9cce5c', '#79b23e', 3.5, 2.5)
    kr = ''
    for x, y in [(24, 26), (32, 24), (40, 27), (22, 35), (30, 33), (38, 35), (44, 38), (26, 43), (34, 43), (40, 46)]:
        kr += f'<path d="M{x - 3} {y} q1.5 -2 3 0 q1.5 2 3 0" fill="none" stroke="#5d9a32" stroke-width="1.3" stroke-linecap="round"/>'
    out += clip_in(path(d), kr + line("M32 54 L32 18", '#d9eebf', 1.6))
    return out


@icon('blumenkohl')
def _():
    out = ''
    for w in (-75, -40, 40, 75):
        out += blatt(32, 46, 24, 9, w, '#6aa84f', '#4f8a38')
    pos = [(32, 27), (23, 31), (41, 31), (18, 39), (28, 37), (37, 37), (46, 39), (32, 44), (23, 45), (41, 45)]
    for x, y in pos:
        out += two(circle(x, y, 7.5), '#f7f1df', '#e0d6b8', 2, 1.6)
    return out


@icon('brokkoli')
def _():
    out = flat(path("M27 36 L25 57 L39 57 L37 36Z"), '#7cb342') + flat(path("M32 36 L32 57 L39 57 L37 36Z"), '#5f9a2f')
    out += line("M30 44 L22 38", '#7cb342', 4) + line("M34 46 L42 39", '#5f9a2f', 4)
    for x, y, r in [(32, 18, 9), (21, 24, 9), (43, 24, 9), (16, 33, 7.5), (48, 33, 7.5), (27, 30, 9), (38, 30, 9)]:
        out += two(circle(x, y, r), '#4c9a3a', '#2f7a2a', 2.4, 2)
    return out


@icon('gruenkohl')
def _():
    out = ''
    for w, farbe, dunkel in [(-35, '#3f8a3a', '#2c6a2a'), (35, '#3f8a3a', '#2c6a2a'), (0, '#4f9f42', '#357f30')]:
        a = math.radians(w)
        cx, cy = 32 + 14 * math.sin(a), 40 - 14 * math.cos(a)
        out += (f'<g transform="rotate({w} {f(cx)} {f(cy)})">'
                f'{two(path(zacken_d(cx, cy, 0, 22, 0.16, 0, rx=11, ry=17)), farbe, dunkel, 2.5, 2)}'
                f'{line(f"M{f(cx)} {f(cy + 16)} L{f(cx)} {f(cy - 13)}", "#a8d690", 1.6)}</g>')
    out += line("M32 58 L32 46", '#357f30', 3)
    return out


@icon('rosenkohl')
def _():
    out = ''
    for x, y, r in [(22, 24, 11), (42, 26, 11), (31, 44, 12)]:
        out += two(circle(x, y, r), '#8cc63f', '#6aa52c', 3, 2.5)
        out += clip_in(circle(x, y, r), line(f"M{x} {y + r} Q{x - r * 0.7} {y} {x - 1} {y - r}", '#c9e79a', 1.5) + line(f"M{x + 2} {y + r} Q{x + r * 0.8} {y} {x + 3} {y - r}", '#5d9a2a', 1.3))
    return out


@icon('kohlrabi')
def _():
    out = ''
    for w in (-30, 0, 30):
        a = math.radians(w)
        ex, ey = 32 + 22 * math.sin(a), 30 - 22 * math.cos(a)
        out += line(f"M32 30 L{f(ex)} {f(ey)}", '#8ec760', 2.5) + blatt(ex, ey + 2, 12, 5, w, '#6aa84f', '#4f8a38')
    out += two(circle(32, 40, 16), '#c9e58f', '#a6cc66', 4, 3)
    out += line("M20 36 L15 31", '#a6cc66', 2.5) + line("M44 37 L49 32", '#a6cc66', 2.5)
    out += line("M32 56 L32 59", '#a08a5a', 2)
    return out


@icon('chinakohl')
def _():
    d = "M32 8 C40 8 46 14 46 24 C46 34 42 46 39 56 L25 56 C22 46 18 34 18 24 C18 14 24 8 32 8Z"
    out = flat(path(d), '#f4f2dc')
    out += clip_in(path(d), '<rect x="38" y="0" width="30" height="64" fill="#e4e0c4"/>')
    out += line("M32 56 L32 18", '#e8e4c8', 2) + line("M27 54 Q24 36 24 22", '#e0dcbc', 1.4) + line("M37 54 Q40 36 40 22", '#e0dcbc', 1.4)
    top = wellenkreis_d(32, 20, 15, 10, 1.3)
    out += flat(path(top), '#bddf86') + clip_in(path(top), '<rect x="38" y="0" width="30" height="64" fill="#a3cd6b"/>')
    return out


@icon('pak_choi')
def _():
    out = ''
    for w in (-28, 28, 0):
        a = math.radians(w)
        bx, by = 32 + 12 * math.sin(a), 56 - 16 * math.cos(a)
        out += line(f"M32 57 Q{f(32 + 6 * math.sin(a))} 50 {f(bx)} {f(by)}", '#f1f5e2', 7)
        out += blatt(bx, by + 3, 26, 11, w, '#3f8f3a', '#2c702c')
        out += line(f"M{f(bx)} {f(by + 2)} L{f(bx + 20 * math.sin(a))} {f(by - 20 * math.cos(a))}", '#cfe8b8', 1.4)
    return out


@icon('artischocke')
def _():
    out = stiel("M32 50 L32 60", '#6b8a4a', 5)
    d = "M32 8 C44 14 50 24 50 34 C50 45 42 53 32 53 C22 53 14 45 14 34 C14 24 20 14 32 8Z"
    out += two(path(d), '#86b85a', '#5f9040', 4, 3)
    schuppen = ''
    for row, y in enumerate([20, 29, 38, 47, 56]):
        for x in range(4 + (row % 2) * 6, 62, 12):
            schuppen += f'<path d="M{x - 6} {y} Q{x - 6} {y - 7} {x} {y - 10} Q{x + 6} {y - 7} {x + 6} {y}" fill="none" stroke="#4f7a32" stroke-width="1.6"/>'
            schuppen += f'<circle cx="{x}" cy="{y - 9}" r="1.5" fill="#8a4f8a"/>'
    out += clip_in(path(d), schuppen)
    return out


# ── Salate ──────────────────────────────────────────────────────────────────
@icon('eisbergsalat')
def _():
    out = blatt(32, 46, 22, 12, -75, '#9fd06a', '#7fb64a') + blatt(32, 46, 22, 12, 75, '#9fd06a', '#7fb64a')
    out += two(circle(32, 35, 19), '#d6eeaa', '#b6da82', 3.5, 2.5)
    adern = line("M32 54 L32 18", '#f3fae4', 1.6) + line("M30 52 Q20 40 18 26", '#f3fae4', 1.3) + line("M34 52 Q44 40 46 26", '#f3fae4', 1.3)
    out += clip_in(circle(32, 35, 19), adern + '<path d="M13 31 Q32 22 51 31" fill="none" stroke="#b6da82" stroke-width="1.5"/>')
    return out


def rosette(blattfarbe, blattdunkel, innen, innendunkel, rand=None):
    out = ''
    for w, r in [(-70, 22), (70, 22), (-35, 24), (35, 24), (0, 24)]:
        a = math.radians(w)
        cx, cy = 32 + r * 0.45 * math.sin(a), 44 - r * 0.45 * math.cos(a)
        if rand:
            out += flat(path(zacken_d(cx, cy, r * 0.53, 18, 0.12)), rand)
        out += two(path(wellenkreis_d(cx, cy, r * 0.5, 9, 1)), blattfarbe, blattdunkel, 2, 2)
    out += two(path(wellenkreis_d(32, 40, 10, 8, 0.8)), innen, innendunkel, 2, 1.5)
    return out


@icon('kopfsalat')
def _():
    return rosette('#79c043', '#5aa22f', '#b6e07a', '#94c85a')


@icon('batavia_salat')
def _():
    return rosette('#8cc84a', '#6daa30', '#c6e48c', '#a4cc66', rand='#b8503a')


@icon('eichblattsalat')
def _():
    out = ''
    for w, farbe, dunkel in [(-50, '#a8413c', '#82302c'), (50, '#a8413c', '#82302c'), (-20, '#7fae3e', '#5f8f2c'), (20, '#7fae3e', '#5f8f2c'), (0, '#9a3f3a', '#7a2e2a')]:
        pts = []
        L, B = 44, 9
        for k in range(9):
            t = k / 8
            bb = B * math.sin(math.pi * t) * (1 if k % 2 == 0 else 0.55)
            pts.append((t * L, bb))
        rechts = " ".join(f"L{f(bb)} {f(-tt)}" for tt, bb in pts)
        links = " ".join(f"L{f(-bb)} {f(-tt)}" for tt, bb in reversed(pts))
        out += (f'<g transform="translate(32 57) rotate({w})"><path d="M0 0 {rechts} {links}Z" fill="{farbe}"/>'
                f'<path d="M0 0 {rechts} L0 -44Z" fill="{dunkel}"/>{line("M0 0 L0 -40", "#e8d9b8", 1.2)}</g>')
    return out


@icon('lollo_rosso')
def _():
    out = ''
    for w, r in [(-70, 22), (70, 22), (-35, 24), (35, 24), (0, 24)]:
        a = math.radians(w)
        cx, cy = 32 + r * 0.45 * math.sin(a), 44 - r * 0.45 * math.cos(a)
        out += flat(path(wellenkreis_d(cx, cy, r * 0.52, 18, 1.6)), '#7a1f4a')
        out += flat(path(wellenkreis_d(cx + 1, cy + 3, r * 0.38, 12, 1)), '#a8c860')
    out += flat(path(wellenkreis_d(32, 42, 9, 12, 1.2)), '#8a2a58') + flat(path(wellenkreis_d(32, 45, 6, 8, 0.8)), '#b8d470')
    return out


@icon('endiviensalat')
def _():
    out = ''
    for k in range(16):
        out += f'<path d="{blatt_d(32, 40, 22, 3.2, -150 + k * 20)}" fill="#5aa83a"/>'
    for k in range(12):
        out += f'<path d="{blatt_d(32, 40, 16, 3, -140 + k * 280 / 11)}" fill="#8cc85a"/>'
    for k in range(9):
        out += f'<path d="{blatt_d(32, 40, 10, 2.8, -120 + k * 30)}" fill="#dcef9a"/>'
    out += '<circle cx="32" cy="40" r="4" fill="#f4f8c8"/>'
    return out


@icon('feldsalat')
def _():
    out = ''
    for w in range(0, 360, 60):
        out += blatt(32, 34, 20, 8, w, '#4f9a3a', '#387a2a')
    for w in range(30, 360, 60):
        out += blatt(32, 34, 13, 6, w, '#6ab84a', '#4f9a36')
    out += '<circle cx="32" cy="34" r="3" fill="#a9d97a"/>'
    return out


@icon('radicchio')
def _():
    out = blatt(32, 46, 20, 11, -75, '#9a2a4a', '#78203a') + blatt(32, 46, 20, 11, 75, '#9a2a4a', '#78203a')
    out += two(circle(32, 35, 18), '#b02a4f', '#86203c', 3.5, 2.5)
    adern = ''
    for k in range(5):
        rad = math.radians(-60 + k * 30)
        adern += line(f"M{f(32 + 2 * math.sin(rad))} 54 Q{f(32 + 12 * math.sin(rad))} 36 {f(32 + 20 * math.sin(rad))} 18", '#f4e6ea', 1.6)
    out += clip_in(circle(32, 35, 18), adern)
    return out


@icon('romanasalat')
def _():
    out = ''
    for w, l, hell, dunkel in [(-22, 46, '#4f9a3a', '#387a2a'), (22, 46, '#4f9a3a', '#387a2a'), (-10, 50, '#6ab84a', '#4f9a36'), (10, 50, '#6ab84a', '#4f9a36'), (0, 50, '#8fcf5f', '#6fb444')]:
        out += blatt(32, 58, l, 7.5, w, hell, dunkel)
        a = math.radians(w)
        out += line(f"M32 58 L{f(32 + (l - 8) * math.sin(a))} {f(58 - (l - 8) * math.cos(a))}", '#e4f4c8', 1.4)
    return out


def rucola_blatt(hell='#4f9a3a', dunkel='#387a2a'):
    d = ("M32 58 L32 46 C27 46 24 43 25 40 C28 40 30 41 32 42 C27 39 25 34 27 31 C30 32 31 34 32 36 "
         "C28 31 27 24 30 19 C31 14 33 14 34 19 C37 24 36 31 32 36 C33 34 34 32 37 31 C39 34 37 39 32 42 "
         "C34 41 36 40 39 40 C40 43 37 46 32 46Z")
    return flat(path(d), hell) + clip_in(path(d), f'<rect x="32" y="0" width="30" height="64" fill="{dunkel}"/>') + line("M32 58 L32 20", '#cfe8b0', 1.2)


@icon('rucola')
def _():
    return ''.join(g(rucola_blatt(), rot=w, cx=32, cy=58) for w in (-30, 30, 0))


def zahn_blatt():
    return ('<path d="M32 58 L27 52 L21 51 L26 46 L22 40 L28 39 L25 32 L31 33 L30 27 L32 26 L34 27 L33 33 L39 32 L36 39 L42 40 L38 46 L43 51 L37 52Z" fill="#5aa83a"/>'
            '<path d="M32 58 L32 26 L34 27 L33 33 L39 32 L36 39 L42 40 L38 46 L43 51 L37 52Z" fill="#408a2c"/>')


@icon('loewenzahn')
def _():
    out = ''.join(g(zahn_blatt(), rot=w, cx=32, cy=58) for w in (-40, 40, -12, 12))
    out += line("M32 58 L32 18", '#7cb342', 2.5)
    out += f'<path d="{stern_d(32, 15, 10, 16, 0.6)}" fill="#f6c21c"/><circle cx="32" cy="15" r="5" fill="#f9d84a"/>'
    return out


@icon('spinat')
def _():
    out = ''
    for x, y, w, l in [(22, 56, -35, 34), (42, 56, 35, 34), (32, 58, 0, 40)]:
        a = math.radians(w)
        out += line(f"M{x} {y} L{f(x + 10 * math.sin(a))} {f(y - 10 * math.cos(a))}", '#6aa84f', 2.5)
        bx, by = x + 9 * math.sin(a), y - 9 * math.cos(a)
        out += blatt(bx, by, l - 8, 11, w, '#3f8f3a', '#2a6e2a')
        out += line(f"M{f(bx)} {f(by)} L{f(bx + (l - 14) * math.sin(a))} {f(by - (l - 14) * math.cos(a))}", '#8fcf6f', 1.3)
    return out


@icon('mangold')
def _():
    out = ''
    for w, stiel_f in [(-22, '#e23a4a'), (22, '#f5c02a'), (0, '#f2f2e0')]:
        a = math.radians(w)
        out += line(f"M32 58 L{f(32 + 20 * math.sin(a))} {f(58 - 20 * math.cos(a))}", stiel_f, 4.5)
        bx, by = 32 + 18 * math.sin(a), 58 - 18 * math.cos(a)
        out += blatt(bx, by, 30, 11, w, '#3f8f3a', '#2a6e2a')
        out += line(f"M{f(bx)} {f(by)} L{f(bx + 24 * math.sin(a))} {f(by - 24 * math.cos(a))}", stiel_f, 1.6)
    return out


@icon('wasserspinat')
def _():
    out = ''
    for w in (-30, 30, 0):
        a = math.radians(w)
        bx, by = 32 + 24 * math.sin(a), 60 - 24 * math.cos(a)
        out += line(f"M32 60 L{f(bx)} {f(by)}", '#8fc86a', 3)
        out += (f'<g transform="rotate({w} {f(bx)} {f(by)})">'
                f'<path d="M{f(bx)} {f(by + 2)} L{f(bx - 7)} {f(by + 5)} L{f(bx - 4)} {f(by - 10)} L{f(bx)} {f(by - 24)} L{f(bx + 4)} {f(by - 10)} L{f(bx + 7)} {f(by + 5)}Z" fill="#4f9a3a" stroke="#4f9a3a" stroke-width="2" stroke-linejoin="round"/>'
                f'<path d="M{f(bx)} {f(by + 2)} L{f(bx)} {f(by - 24)} L{f(bx + 4)} {f(by - 10)} L{f(bx + 7)} {f(by + 5)}Z" fill="#387a2a"/></g>')
    return out


@icon('portulak')
def _():
    out = line("M32 58 Q30 40 22 24", '#b85a4a', 2.5) + line("M32 58 Q36 40 44 26", '#b85a4a', 2.5) + line("M32 58 L32 16", '#b85a4a', 2.5)
    for x, y, w in [(22, 24, -30), (26, 36, -80), (19, 32, -60), (44, 26, 30), (40, 38, 80), (46, 34, 60), (32, 16, 0), (32, 28, -70), (32, 30, 70)]:
        out += two(ellipse(x + 5 * math.sin(math.radians(w)), y - 5 * math.cos(math.radians(w)), 3.6, 6, w), '#7cc04a', '#5aa232', 1, 1)
    return out


@icon('gartenkresse')
def _():
    out = ''
    for k in range(9):
        x = 14 + k * 4.5
        h = 26 + (k % 3) * 4
        tx = x + (k % 2) * 2 - 1
        out += line(f"M{x} 44 L{tx} {44 - h + 8}", '#e8f3d0', 1.6)
        out += blatt(tx, 44 - h + 9, 6, 3.2, -50, '#7cc04a', '#5aa232') + blatt(tx, 44 - h + 9, 6, 3.2, 50, '#7cc04a', '#5aa232')
    out += two(path("M10 42 L54 42 L50 58 L14 58Z"), '#f2e2c4', '#d8c39c', 2, 0)
    out += '<rect x="9" y="40" width="46" height="4" rx="1.5" fill="#e0caa0"/>'
    return out


@icon('brunnenkresse')
def _():
    out = line("M32 58 L32 30", '#7cb342', 2.2) + line("M32 46 L20 32", '#7cb342', 2) + line("M32 42 L44 28", '#7cb342', 2)
    for x, y, r in [(32, 22, 7), (20, 26, 5.5), (44, 22, 5.5), (24, 38, 4.5), (40, 36, 4.5), (14, 32, 4), (50, 30, 4)]:
        out += two(circle(x, y, r), '#4f9a3a', '#387a2a', 1.4, 1.2)
    return out


@icon('chicoree')
def _():
    d = "M32 6 C38 10 41 20 41 32 C41 44 38 54 32 58 C26 54 23 44 23 32 C23 20 26 10 32 6Z"
    out = two(path(d), '#f8f4dc', '#e4dcb6', 2.5, 1.5)
    out += clip_in(path(d), '<path d="M20 0 L44 0 L44 16 Q32 24 20 16Z" fill="#e8ec8a"/><path d="M32 0 L44 0 L44 16 Q38 20 32 20Z" fill="#d6dc6a"/>')
    out += line("M32 56 L32 18", '#e8e2c0', 1.4) + line("M28 54 Q25 36 28 14", '#e8e2c0', 1.2) + line("M36 54 Q39 36 36 14", '#e8e2c0', 1.2)
    return out


# ── Wurzeln & Knollen ───────────────────────────────────────────────────────
def ruebe_lang(hell, dunkel, rillen, kraut_fn=None, laenge=1.0, breit=1.0):
    d = (f"M{f(32 - 9 * breit)} 20 C{f(32 - 10 * breit)} 30 {f(32 - 4 * breit)} {f(46 * laenge)} 32 {f(20 + 40 * laenge)} "
         f"C{f(32 + 4 * breit)} {f(46 * laenge)} {f(32 + 10 * breit)} 30 {f(32 + 9 * breit)} 20 "
         f"C{f(32 + 6 * breit)} 17 {f(32 - 6 * breit)} 17 {f(32 - 9 * breit)} 20Z")
    out = (kraut_fn() if kraut_fn else '') + two(path(d), hell, dunkel, 3, 1)
    for y, s in [(28, 1), (36, -1), (44, 1)][:rillen]:
        out += clip_in(path(d), line(f"M{f(32 + s * 9)} {y} l{f(-s * 6)} 1.2", dunkel, 1.4))
    return out


@icon('moehre')
def _():
    return g(ruebe_lang('#f8872a', '#df6510', 3, lambda: fieder(32, 19, 14, -25) + fieder(32, 19, 16, 0) + fieder(32, 19, 14, 25)), rot=-30, cx=32, cy=36, s=0.9)


@icon('pastinake')
def _():
    return g(ruebe_lang('#f2e3b8', '#d6c08a', 3, lambda: kraut(32, 19, 3, 13, 25, breite=4), breit=1.15), rot=-30, cx=32, cy=36, s=0.9)


@icon('wurzelpetersilie')
def _():
    return g(ruebe_lang('#f4ead0', '#dccb9c', 3, lambda: fieder(32, 19, 15, -25, '#4f9a3a', '#387a2a') + fieder(32, 19, 17, 0, '#4f9a3a', '#387a2a') + fieder(32, 19, 15, 25, '#4f9a3a', '#387a2a'), breit=0.8), rot=-30, cx=32, cy=36, s=0.9)


@icon('schwarzwurzel')
def _():
    out = ''
    for x, rot in [(22, -14), (32, -4), (42, 6)]:
        out += g(two(path(f"M{x - 3} 8 L{x + 3} 8 L{x + 2} 54 Q{x} 60 {x - 2} 54Z"), '#3a2e2a', '#241c18', 1.5, 0)
                 + f'<rect x="{x - 3}" y="6" width="6" height="4" rx="1" fill="#f4ead0"/>', rot=rot, cx=x, cy=32)
    out += '<rect x="14" y="28" width="36" height="6" rx="2" fill="#c8a46a"/>'
    return out


@icon('rettich')
def _():
    return g(ruebe_lang('#f6f6ee', '#dcdccc', 2, lambda: kraut(32, 19, 3, 16, 25, breite=5.5), laenge=1.05, breit=1.25), rot=-30, cx=32, cy=36, s=0.9)


def ruebe_rund(cx, cy, r, oben, unten, grenze=None, kraut_farbe=(KRAUT, KRAUT_D), stielfarbe=None, kraut_n=3, wurzel='#b8a080'):
    out = ''
    for k in range(kraut_n):
        w = -30 + k * 60 / max(1, kraut_n - 1)
        a = math.radians(w)
        if stielfarbe:
            out += line(f"M{cx} {cy - r + 2} L{f(cx + 12 * math.sin(a))} {f(cy - r - 10 * math.cos(a))}", stielfarbe, 2.4)
            out += blatt(cx + 10 * math.sin(a), cy - r - 7 * math.cos(a), 15, 6, w, *kraut_farbe)
        else:
            out += blatt(cx, cy - r + 2, 17, 6, w, *kraut_farbe)
    d = (f"M{cx} {cy + r + 7} C{cx - 2} {cy + r + 2} {cx - r} {cy + r * 0.7} {cx - r} {cy} "
         f"C{cx - r} {cy - r * 0.7} {cx - r * 0.5} {cy - r} {cx} {cy - r} C{cx + r * 0.5} {cy - r} {cx + r} {cy - r * 0.7} {cx + r} {cy} "
         f"C{cx + r} {cy + r * 0.7} {cx + 2} {cy + r + 2} {cx} {cy + r + 7}Z")
    if grenze is None:
        out += two(path(d), oben, unten, 4, 3)
    else:
        out += flat(path(d), unten) + clip_in(path(d), f'<path d="M0 0 L64 0 L64 {grenze - 3} Q{cx} {grenze + 4} 0 {grenze - 3}Z" fill="{oben}"/>')
    out += line(f"M{cx} {cy + r + 6} L{cx} {cy + r + 10}", wurzel, 1.4)
    return out


@icon('radieschen')
def _():
    return ruebe_rund(32, 38, 15, '#e8325a', '#f6eef0', grenze=46)


@icon('rote_bete')
def _():
    return ruebe_rund(32, 38, 16, '#9a1e45', '#741234', kraut_farbe=('#4f9a3a', '#387a2a'), stielfarbe='#b01e4a') + licht("M22 34 Q22 29 26 26", '#e06a8a', 2.2, 0.9)


@icon('steckruebe')
def _():
    return ruebe_rund(32, 38, 18, '#8a5a8e', '#f0d27a', grenze=32, kraut_n=2)


@icon('herbstruebe')
def _():
    return ruebe_rund(32, 39, 17, '#a64a9a', '#f6f2e8', grenze=34)


@icon('mairuebe')
def _():
    return ruebe_rund(32, 39, 15, '#f6f2e8', '#ddd6c4')


@icon('butterruebe')
def _():
    return ruebe_rund(32, 39, 16, '#f4d660', '#dcb83a')


@icon('teltower_ruebchen')
def _():
    out = ''
    for x, rot in [(20, -20), (32, 0), (44, 20)]:
        d = f"M{x - 6} 26 C{x - 7} 34 {x - 2} 44 {x} 54 C{x + 2} 44 {x + 7} 34 {x + 6} 26 C{x + 4} 23 {x - 4} 23 {x - 6} 26Z"
        out += g(blatt(x, 24, 10, 3.5, -15) + blatt(x, 24, 10, 3.5, 15) + two(path(d), '#efe8dc', '#cfc4b0', 2, 1), rot=rot, cx=x, cy=40)
    return out


@icon('kerbelruebe')
def _():
    out = fieder(32, 28, 16, -10, '#4f9a3a', '#387a2a')
    for x, rot, s in [(20, -15, 0.9), (44, 20, 0.9), (32, 5, 1)]:
        d = f"M{x - 8} 30 C{x - 9} 38 {x - 3} 46 {x} 54 C{x + 3} 46 {x + 9} 38 {x + 8} 30 C{x + 5} 25 {x - 5} 25 {x - 8} 30Z"
        out += g(two(path(d), '#6b5a52', '#4a3c36', 2.5, 1) + f'<circle cx="{x}" cy="27.5" r="2.5" fill="#d8cfc0"/>', rot=rot, cx=x, cy=40, s=s)
    return out


@icon('sellerie_knolle')
def _():
    out = ''
    for w in (-25, 0, 25):
        a = math.radians(w)
        out += line(f"M32 26 L{f(32 + 16 * math.sin(a))} {f(26 - 16 * math.cos(a))}", '#8fc86a', 3)
        out += blatt(32 + 16 * math.sin(a), 26 - 16 * math.cos(a), 8, 4, w, '#4f9a3a', '#387a2a')
    for x in (20, 26, 32, 38, 44):
        out += line(f"M{x} 50 Q{x + 2} 56 {x - 1} 60", '#b8a080', 1.4)
    d = "M14 38 C13 28 22 24 32 24 C43 24 51 28 50 38 C50 48 42 54 32 54 C22 54 15 48 14 38Z"
    out += two(path(d), '#e8dcb8', '#c9b88a', 4, 3)
    out += dots([(22, 34), (30, 31), (40, 34), (25, 44), (38, 45)], 1.4, '#c9b88a')
    return out


@icon('kartoffel')
def _():
    d = "M14 38 C11 28 18 18 30 17 C43 16 54 24 52 36 C51 47 42 54 30 53 C20 52 16 46 14 38Z"
    out = two(path(d), '#d8b16a', '#b98f48', 4, 3)
    for x, y in [(24, 27), (37, 25), (44, 36), (28, 41), (20, 35)]:
        out += f'<path d="M{x - 2} {y} q2 -1.6 4 0" fill="none" stroke="#9c7434" stroke-width="1.5" stroke-linecap="round"/>'
    return out


@icon('suesskartoffel')
def _():
    d = "M8 40 C10 32 20 24 34 22 C46 20 56 24 57 30 C58 36 50 42 36 45 C24 48 12 48 8 40Z"
    out = two(path(d), '#c8603a', '#a2442a', 3, 3)
    out += line("M8 41 L4 44", '#a2442a', 1.6) + line("M57 30 L61 28", '#a2442a', 1.6)
    out += clip_in(path(d), line("M20 34 q3 -1 6 0", '#e88a5a', 1.4) + line("M36 30 q3 -1 6 0", '#e88a5a', 1.4) + line("M28 41 q3 -1 6 0", '#e88a5a', 1.4))
    return out


@icon('maniok')
def _():
    d = "M8 46 C14 34 30 22 46 17 C52 15 57 18 56 23 C54 28 40 36 24 46 C17 50 10 52 8 46Z"
    out = two(path(d), '#8a5a3a', '#6a4028', 2, 3)
    out += clip_in(path(d), line("M22 40 l3 4", '#a8764e', 1.4) + line("M34 31 l3 4", '#a8764e', 1.4) + line("M44 24 l3 4", '#a8764e', 1.4))
    out += '<ellipse cx="52" cy="20" rx="4.6" ry="5.6" fill="#f6f0e0" transform="rotate(-55 52 20)"/><ellipse cx="52" cy="20" rx="2.2" ry="2.8" fill="#e8dcc0" transform="rotate(-55 52 20)"/>'
    return out


@icon('topinambur')
def _():
    d = "M16 30 C14 24 20 20 25 22 C27 16 35 15 38 20 C43 17 50 21 48 28 C53 31 52 40 46 41 C46 48 38 52 32 48 C26 53 17 49 18 42 C12 40 11 33 16 30Z"
    out = two(path(d), '#d6a68a', '#b8846a', 3.5, 3)
    for x, y in [(24, 29), (36, 26), (41, 36), (28, 41)]:
        out += f'<path d="M{x - 2} {y} q2 -1.6 4 0" fill="none" stroke="#9a6a52" stroke-width="1.4" stroke-linecap="round"/>'
    return out


# ── Zwiebeln ────────────────────────────────────────────────────────────────
def zwiebel(cx, cy, r, hell, dunkel, linie, spitze=10, laenglich=1.0):
    ry = r * laenglich
    d = (f"M{cx} {cy - ry - spitze} C{cx + 2} {cy - ry - 2} {cx + r} {cy - ry * 0.6} {cx + r} {cy + ry * 0.1} "
         f"C{cx + r} {cy + ry * 0.8} {cx + r * 0.5} {cy + ry} {cx} {cy + ry} C{cx - r * 0.5} {cy + ry} {cx - r} {cy + ry * 0.8} {cx - r} {cy + ry * 0.1} "
         f"C{cx - r} {cy - ry * 0.6} {cx - 2} {cy - ry - 2} {cx} {cy - ry - spitze}Z")
    out = two(path(d), hell, dunkel, r * 0.2, r * 0.12)
    out += clip_in(path(d), line(f"M{cx} {cy - ry - spitze + 2} Q{cx - r * 0.8} {cy} {cx - 2} {cy + ry}", linie, 1.4) + line(f"M{cx} {cy - ry - spitze + 2} Q{cx + r * 0.8} {cy} {cx + 2} {cy + ry}", linie, 1.4))
    for k in (-3, 0, 3):
        out += line(f"M{cx + k * 0.6} {cy + ry - 1} L{cx + k} {cy + ry + 4}", '#b89a70', 1.3)
    return out


@icon('zwiebel')
def _():
    return zwiebel(32, 38, 18, '#d89a3e', '#b87422', '#a8661a', 12)


@icon('schalotte')
def _():
    return zwiebel(23, 38, 11, '#c87a5a', '#a45a40', '#8e4a32', 10, 1.4) + zwiebel(42, 40, 11, '#d08866', '#a45a40', '#8e4a32', 9, 1.3)


@icon('knoblauch')
def _():
    d = "M32 10 C34 18 50 24 50 38 C50 50 42 56 32 56 C22 56 14 50 14 38 C14 24 30 18 32 10Z"
    out = two(path(d), '#f6f2e8', '#ddd4c2', 4, 3)
    out += clip_in(path(d), line("M32 14 Q22 34 26 56", '#d8cdb8', 1.5) + line("M32 14 Q42 34 38 56", '#d8cdb8', 1.5) + line("M32 14 Q14 34 18 54", '#c9a8c0', 1.3) + line("M32 14 Q50 34 46 54", '#c9a8c0', 1.3))
    for k in (-4, 0, 4):
        out += line(f"M{32 + k * 0.5} 55 L{32 + k} 59", '#b8a080', 1.3)
    return out


@icon('lauch')
def _():
    return g(
        blatt(32, 26, 26, 6.5, -18, '#3f8f3a', '#2c702c') + blatt(32, 26, 28, 6.5, 14, '#4f9a3a', '#387a2a') + blatt(32, 26, 22, 6, 0, '#6ab84a', '#4f9a36')
        + two(path("M27 26 L37 26 L37 54 Q32 58 27 54Z"), '#f4f4e6', '#dcdcc8', 2, 0)
        + flat(path("M27 26 L37 26 L37 36 L27 36Z"), '#c6e08a') + flat(path("M32 26 L37 26 L37 36 L32 36Z"), '#a8cc6a')
        + ''.join(line(f"M{32 + k} 56 L{32 + k * 1.6} 60", '#b8a080', 1.2) for k in (-3, 0, 3)),
        rot=35, cx=32, cy=36, s=1.12)


@icon('fruehlingszwiebel')
def _():
    out = ''
    for x, rot in [(24, -12), (34, 0), (44, 12)]:
        out += g(line(f"M{x} 40 L{x} 8", '#4f9a3a', 4.5) + line(f"M{x + 1} 40 L{x + 1} 8", '#3f8a2e', 1.5)
                 + two(path(f"M{x - 4} 38 L{x + 4} 38 L{x + 4} 50 Q{x + 4} 56 {x} 56 Q{x - 4} 56 {x - 4} 50Z"), '#f6f6ec', '#dcdcc8', 1.5, 0)
                 + ''.join(line(f"M{x + k} 56 L{x + k * 1.6} 60", '#b8a080', 1.1) for k in (-2, 0, 2)), rot=rot, cx=x, cy=40)
    return out


# ── Fruchtgemüse ────────────────────────────────────────────────────────────
@icon('tomate')
def _():
    d = "M32 20 C46 20 54 28 54 38 C54 49 44 56 32 56 C20 56 10 49 10 38 C10 28 18 20 32 20Z"
    out = two(path(d), '#ec4135', '#c42a22', 5, 3)
    out += f'<path d="{stern_d(32, 22, 12, 5, 0.3)}" fill="#3f8f3a" stroke="#3f8f3a" stroke-width="1.6" stroke-linejoin="round"/>'
    out += stiel("M32 21 L33 14", '#3f8f3a', 3) + licht("M17 34 Q18 29 22 27", '#ffc4bd', 2.4, 0.9)
    return out


@icon('paprika')
def _():
    d = "M20 22 C14 22 11 30 12 38 C13 48 18 56 24 56 C27 56 29 54 32 54 C35 54 37 56 40 56 C46 56 51 48 52 38 C53 30 50 22 44 22 C40 22 37 24 32 24 C27 24 24 22 20 22Z"
    out = two(path(d), '#e8352c', '#c01e1a', 5, 3)
    out += clip_in(path(d), line("M32 26 Q29 40 32 54", '#c01e1a', 1.8))
    out += stiel("M32 24 Q32 16 37 12", '#3f8f3a', 3.5) + '<path d="M24 24 Q32 18 40 24 Q32 27 24 24Z" fill="#3f8f3a"/>'
    out += licht("M18 32 Q18 27 21 25", '#ffb8b0', 2.4, 0.9)
    return out


@icon('gurke')
def _():
    d = "M10 47 C8 43 11 39 16 36 L44 19 C49 16 54 17 56 21 C58 25 55 29 50 32 L22 49 C17 52 12 51 10 47Z"
    out = two(path(d), '#4fa23a', '#36822a', 2, 3)
    out += dots([(18, 42), (26, 37), (34, 32), (42, 27), (49, 23), (22, 45), (30, 40), (38, 35), (46, 30)], 1.1, '#a6d68a')
    out += '<ellipse cx="54" cy="22" rx="2.4" ry="3" fill="#7a6a2a" transform="rotate(-30 54 22)"/>'
    return out


@icon('zucchini')
def _():
    d = "M8 50 C6 46 9 42 14 40 L40 24 C44 21 46 16 50 14 L56 10 C58 11 59 13 58 15 L54 21 C52 25 50 28 46 32 L20 50 C15 53 10 54 8 50Z"
    out = two(path(d), '#2f7a2a', '#20601e', 2, 3)
    out += clip_in(path(d), line("M10 46 L46 24", '#5aa83a', 1.6) + line("M14 50 L48 28", '#5aa83a', 1.3) + '<circle cx="12" cy="48" r="5" fill="#e8e070"/>')
    out += line("M54 12 L59 8", '#5a7a2a', 3.5)
    return out


@icon('aubergine')
def _():
    d = "M44 16 C52 20 53 30 46 40 C40 49 30 57 20 56 C12 55 9 48 13 41 C17 34 24 32 29 27 C34 22 37 13 44 16Z"
    out = two(path(d), '#6e2f8f', '#4c1c68', 4, 3)
    out += '<path d="M36 18 C38 12 44 10 50 12 C52 16 52 20 48 24 C46 20 42 18 36 18Z" fill="#4f9a3a"/>'
    out += stiel("M47 13 L52 7", '#4f9a3a', 3.5) + licht("M18 46 Q22 40 28 37", '#b88ad0', 2.4, 0.8)
    return out


@icon('kuerbis')
def _():
    out = ''
    for x, rx in [(20, 13), (44, 13), (26, 12), (38, 12), (32, 12)]:
        out += two(ellipse(x, 39, rx, 17), '#f8862a' if x == 32 else '#f07a1e', '#d45e0c', 2.5, 2)
    out += stiel("M32 23 Q31 15 35 11", '#6a7a3a', 4) + blatt(34, 16, 12, 5, 70)
    return out


@icon('zuckermais')
def _():
    d = "M32 8 C39 8 42 18 42 32 C42 44 38 54 32 56 C26 54 22 44 22 32 C22 18 25 8 32 8Z"
    out = flat(path(d), '#f8cf3a')
    koerner = ''.join(f'<rect x="{x}" y="{y}" width="4.2" height="4.2" rx="1.6" fill="#fbe070"/>' for y in range(10, 56, 5) for x in range(23, 43, 5))
    out += clip_in(path(d), koerner + '<rect x="33" y="0" width="12" height="64" fill="#e0a81a" fill-opacity="0.45"/>')
    out += blatt(32, 60, 34, 10, -22, '#7cc04a', '#5aa232') + blatt(32, 60, 34, 10, 22, '#6ab03c', '#4f9a2c')
    return out


@icon('champignon')
def _():
    out = two(path("M25 34 L39 34 L40 54 Q32 58 24 54Z"), '#f4ece0', '#d8ccb6', 2, 0)
    d = "M8 34 C8 20 19 12 32 12 C45 12 56 20 56 34 C56 37 52 38 48 37 C38 35 26 35 16 37 C12 38 8 37 8 34Z"
    out += two(path(d), '#e8dcc8', '#c9b89a', 4, 3)
    out += dots([(22, 22), (34, 19), (42, 26), (28, 28)], 1.6, '#d6c8ae')
    return out


@icon('okra')
def _():
    out = ''
    for x, rot in [(24, -18), (40, 14)]:
        d = f"M{x - 6} 18 L{x + 6} 18 C{x + 7} 30 {x + 3} 46 {x} 58 C{x - 3} 46 {x - 7} 30 {x - 6} 18Z"
        out += g(two(path(d), '#6aa83a', '#4f8a2a', 2.5, 0)
                 + clip_in(path(d), line(f"M{x - 3} 18 L{x - 1} 54", '#9ccc6a', 1.3) + line(f"M{x + 3} 18 L{x + 1} 54", '#4f8a2a', 1.3))
                 + f'<path d="M{x - 6} 19 L{x - 4} 12 L{x + 4} 12 L{x + 6} 19Z" fill="#8a9a4a"/>' + line(f"M{x} 12 L{x} 7", '#8a9a4a', 2.5), rot=rot, cx=x, cy=36)
    return out


# ── Hülsenfrüchte ───────────────────────────────────────────────────────────
@icon('bohne')
def _():
    out = ''
    for dy, hell, dunkel in [(-7, '#7cc04a', '#5aa232'), (7, '#5aa83a', '#408a2a')]:
        d = f"M8 {28 + dy} C16 {34 + dy} 30 {38 + dy} 50 {34 + dy} C54 {33 + dy} 57 {35 + dy} 56 {38 + dy} C54 {42 + dy} 44 {45 + dy} 32 {45 + dy} C20 {45 + dy} 11 {40 + dy} 7 {33 + dy} C6 {30 + dy} 7 {28 + dy} 8 {28 + dy}Z"
        out += two(path(d), hell, dunkel, 0, 2.5)
        out += clip_in(path(d), line(f"M10 {32 + dy} Q30 {41 + dy} 54 {37 + dy}", dunkel, 1.2))
        out += line(f"M8 {28 + dy} L4 {24 + dy}", '#5a7a2a', 2) + line(f"M56 {37 + dy} L60 {38 + dy}", '#5a7a2a', 1.4)
    return out


@icon('erbse')
def _():
    d = "M8 42 C14 30 30 20 50 18 C56 18 58 22 54 26 C44 38 26 48 14 50 C9 51 6 47 8 42Z"
    out = flat(path(d), '#5aa83a')
    out += flat(path("M12 42 C18 33 32 25 50 22 C46 30 30 42 14 46Z"), '#cfe8a8')
    out += beeren([(16, 42), (24, 37), (32, 32), (40, 27), (47, 23)], 4.4, '#8cd04a', '#6ab030')
    out += flat(path("M8 44 C20 46 40 36 54 26 C56 28 55 30 52 32 C40 42 24 50 13 51 C9 51 7 48 8 44Z"), '#408a2a')
    out += line("M54 21 L59 16", '#5a7a2a', 2.5)
    return out


@icon('zuckerschote')
def _():
    out = ''
    for dx, dy, hell, dunkel in [(-4, -8, '#b6e07a', '#94c85a'), (4, 6, '#a2d466', '#80b844')]:
        d = (f"M{8 + dx} {44 + dy} C{12 + dx} {34 + dy} {30 + dx} {22 + dy} {50 + dx} {20 + dy} C{56 + dx} {20 + dy} {56 + dx} {25 + dy} {52 + dx} {27 + dy} "
             f"C{40 + dx} {36 + dy} {24 + dx} {46 + dy} {12 + dx} {48 + dy} C{9 + dx} {48 + dy} {8 + dx} {46 + dy} {8 + dx} {44 + dy}Z")
        out += two(path(d), hell, dunkel, 0, 2)
        for t in (0.3, 0.5, 0.7):
            x, y = 8 + dx + 44 * t, 44 + dy - 22 * t - 2
            out += f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="3.4" ry="2.6" fill="{dunkel}" transform="rotate(-28 {f(x)} {f(y)})"/>'
        out += f'<path d="M{50 + dx} {20 + dy} l4 -3 l2 3 l3 -1 l-3 4Z" fill="#5a9a3a"/>'
    return out


@icon('kichererbse')
def _():
    out = ''
    for x, y, r in [(22, 26, 10), (42, 28, 10), (32, 44, 11), (16, 44, 8), (48, 46, 8)]:
        d = f"M{x} {y - r} C{x + r} {y - r} {x + r} {y + r} {x} {y + r} C{x - r} {y + r} {x - r * 1.05} {y - r * 0.3} {x - r * 0.4} {y - r * 0.6} L{x - r * 0.1} {y - r * 1.25}Z"
        out += two(path(d), '#ecc88e', '#d0a462', r * 0.3, r * 0.25)
        out += line(f"M{x - r * 0.2} {y - r * 0.9} Q{x - r * 0.5} {y + r * 0.2} {x + r * 0.1} {y + r * 0.8}", '#d6b070', 1.2)
    return out


# ── Stängel ─────────────────────────────────────────────────────────────────
@icon('spargel')
def _():
    out = ''
    for x, rot in [(22, -12), (42, 12), (32, 0)]:
        st = two(path(f"M{x - 4} 18 L{x + 4} 18 L{x + 4} 56 Q{x} 59 {x - 4} 56Z"), '#7cbf44', '#5aa02e', 1.5, 0)
        spitze = f'<path d="M{x - 4.5} 19 Q{x - 4.5} 8 {x} 6 Q{x + 4.5} 8 {x + 4.5} 19Z" fill="#5a8a3a"/><path d="M{x} 6 Q{x + 4.5} 8 {x + 4.5} 19 L{x} 19Z" fill="#4a7a2e"/>'
        schuppen = ''.join(f'<path d="M{x - 3} {y} l3 -3 l3 3" fill="none" stroke="#4f8a2e" stroke-width="1.2"/>' for y in (28, 38, 47))
        out += g(st + spitze + schuppen, rot=rot, cx=32, cy=54)
    out += '<rect x="16" y="40" width="32" height="6" rx="2" fill="#a8432f"/>'
    return out


@icon('sellerie_stange')
def _():
    out = ''
    for x, rot, hell, dunkel in [(24, -14, '#a6d46a', '#86b84a'), (40, 14, '#a6d46a', '#86b84a'), (32, 0, '#b8e07c', '#94c85a')]:
        out += g(blatt(x, 20, 13, 5, -35, '#5aa83a', '#408a2a') + blatt(x, 20, 13, 5, 35, '#5aa83a', '#408a2a') + blatt(x, 20, 15, 5, 0, '#6ab84a', '#4f9a36')
                 + two(path(f"M{x - 5} 20 L{x + 5} 20 L{x + 4} 58 L{x - 4} 58Z"), hell, dunkel, 2, 0)
                 + line(f"M{x - 2} 22 L{x - 1.5} 56", '#d4ecb0', 1.2), rot=rot, cx=32, cy=58)
    return out


@icon('rhabarber')
def _():
    out = ''
    for x, rot in [(24, -14), (40, 14)]:
        out += g(two(path(f"M{x - 4.5} 30 L{x + 4.5} 30 L{x + 4} 58 L{x - 4} 58Z"), '#e03a5a', '#b82242', 2, 0)
                 + line(f"M{x - 1} 32 L{x - 1} 56", '#f48aa0', 1.2), rot=rot, cx=32, cy=58)
    out += two(path(wellenkreis_d(32, 22, 17, 7, 1.6)), '#5aa83a', '#408a2a', 3, 2.5)
    out += line("M32 38 L32 12", '#b82242', 1.6) + line("M32 30 L22 18", '#b82242', 1.3) + line("M32 30 L42 18", '#b82242', 1.3)
    return out


@icon('fenchel')
def _():
    out = ''
    for x, w in [(26, -20), (32, 0), (38, 20)]:
        a = math.radians(w)
        ex, ey = 32 + 22 * math.sin(a), 30 - 22 * math.cos(a)
        out += line(f"M{x} 34 L{f(ex)} {f(ey)}", '#9ccc6a', 3.5)
        for k in range(5):
            ww = math.radians(w - 60 + k * 30)
            out += line(f"M{f(ex)} {f(ey)} l{f(6 * math.sin(ww))} {f(-6 * math.cos(ww))}", '#5aa83a', 1.4)
    d = "M20 36 C16 42 16 52 24 56 C28 58 36 58 40 56 C48 52 48 42 44 36 C40 32 24 32 20 36Z"
    out += two(path(d), '#f2f4dc', '#d6dcb8', 3, 2)
    out += clip_in(path(d), line("M26 34 Q20 46 28 57", '#d6dcb8', 1.5) + line("M38 34 Q44 46 36 57", '#d6dcb8', 1.5))
    return out
