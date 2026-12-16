from basis import *

BRAUN = '#7a5230'
GRUEN, GRUEN_D = '#6ab04c', '#4a8a33'

I = {}


def icon(id_):
    def deko(fn):
        I[id_] = fn
        return fn
    return deko


APFEL_D = "M32 19 C25 13 11 16 11 32 C11 46 20 57 27 56.5 C29.5 56.3 30.5 55 32 55 C33.5 55 34.5 56.3 37 56.5 C44 57 53 46 53 32 C53 16 39 13 32 19Z"


@icon('apfel')
def _():
    return (stiel("M32 20 Q31 13 34 8") + two(path(APFEL_D), '#e8473c', '#c22f2a', 5, 3)
            + blatt(34, 12, 13, 5, 65) + licht("M18 30 Q18 24 22 21"))


@icon('birne')
def _():
    d = "M32 11 C27 11 26 17 26 23 C26 29 15 33 15 45 C15 53 23 58 32 58 C41 58 49 53 49 45 C49 33 38 29 38 23 C38 17 37 11 32 11Z"
    return (two(path(d), '#c9d84b', '#a6b932', 5, 3) + stiel("M32 12 Q32 7 35 5")
            + blatt(34, 8, 11, 4.5, 70) + licht("M21 42 Q21 37 24 34"))


@icon('quitte')
def _():
    d = "M31 14 C24 14 22 21 22 25 C15 28 12 35 13 43 C14 52 22 58 32 58 C42 58 50 52 51 43 C52 35 48 28 42 25 C42 20 38 14 31 14Z"
    return (two(path(d), '#f2c94c', '#d6a72b', 5, 3) + stiel("M31 15 Q31 10 33 7")
            + blatt(33, 9, 13, 5.5, 75) + blatt(30, 10, 10, 4, -60)
            + kelch(32, 56, 3.2, 5, '#8a6a2a') + licht("M19 40 Q19 34 23 31"))


def steinobst(hell, dunkel, r=20, blattgroesse=12):
    return (two(circle(32, 36, r), hell, dunkel, 5, 3)
            + line(f"M32 {36 - r + 1} Q24 36 30 {36 + r - 2}", dunkel, 2)
            + stiel(f"M32 {36 - r + 1} L33 {36 - r - 5}") + blatt(33, 36 - r - 3, blattgroesse, 5, 60))


@icon('aprikose')
def _():
    return steinobst('#f7a440', '#e07b1e', 19)


@icon('pfirsich')
def _():
    return (two(circle(32, 36, 20), '#f9a26c', '#e86b4a', 5, 3)
            + clip_in(circle(32, 36, 20), '<circle cx="54" cy="46" r="24" fill="#ec6a55"/><circle cx="58" cy="50" r="20" fill="#d9503f"/>')
            + line("M32 17 Q23 36 30 54", '#d8574a', 2) + stiel("M32 17 L33 11") + blatt(33, 13, 14, 6, 60))


@icon('nektarine')
def _():
    return (two(circle(32, 36, 19), '#f5b041', '#d94a2b', 5, 3)
            + clip_in(circle(32, 36, 19), '<circle cx="48" cy="48" r="27" fill="#e2483a"/><circle cx="54" cy="52" r="22" fill="#c4302a"/>')
            + line("M32 18 Q24 36 30 53", '#b83a22', 2) + stiel("M32 18 L33 12") + blatt(33, 14, 12, 5, 60))


@icon('pflaume')
def _():
    sh = ellipse(32, 36, 15, 19, -12)
    return (two(sh, '#7b4bb0', '#55308a', 4, 3) + line("M35 18 Q28 36 32 55", '#4b2a7a', 2)
            + stiel("M35 18 Q36 12 39 9") + licht("M22 30 Q22 25 25 22", '#e3d4f5'))


@icon('mirabelle')
def _():
    return (stiel("M22 26 Q26 14 33 9") + stiel("M42 28 Q40 16 33 9") + blatt(33, 10, 11, 4.5, 55)
            + two(circle(21, 38, 12), '#f6d743', '#e0b421', 3.5, 2.5)
            + two(circle(43, 41, 12), '#f6d743', '#e0b421', 3.5, 2.5)
            + dots([(17, 41), (20, 44), (40, 45), (44, 47)], 1.1, '#e8873a'))


def kirschen(hell, dunkel, drei=False):
    out = stiel("M20 36 Q24 20 36 10", '#6d8a3a', 2.5) + stiel("M44 38 Q42 22 36 10", '#6d8a3a', 2.5)
    out += blatt(36, 11, 14, 5.5, 60)
    pos = [(19, 42), (44, 44)]
    if drei:
        out = stiel("M31 44 Q32 25 36 10", '#6d8a3a', 2.5) + out
        pos = [(18, 42), (31, 48), (46, 43)]
    for x, y in pos:
        out += two(circle(x, y, 10 if drei else 11.5), hell, dunkel, 3, 2.5)
        out += f'<circle cx="{x - 4}" cy="{y - 4}" r="2" fill="#fff" fill-opacity="0.55"/>'
    return out


@icon('kirsche')
def _():
    return kirschen('#e0263a', '#a8162a')


@icon('sauerkirsche')
def _():
    return kirschen('#b5182f', '#7e0f22', drei=True)


@icon('kornelkirsche')
def _():
    out = stiel("M10 14 Q30 18 52 12", '#6b4a2a', 3)
    for x, rot in [(20, -10), (34, 0), (47, 12)]:
        out += stiel(f"M{x} 16 L{x} 26", '#6b4a2a', 1.8)
        out += two(ellipse(x, 38, 7, 12, rot), '#d32432', '#9c1422', 2.2, 2)
    out += blatt(28, 16, 10, 4, -50) + blatt(40, 15, 10, 4, 50)
    return out


@icon('erdbeere')
def _():
    d = "M32 58 C22 52 12 40 13 28 C14 20 22 18 32 21 C42 18 50 20 51 28 C52 40 42 52 32 58Z"
    samen = [(22, 30), (30, 29), (38, 29), (45, 31), (19, 38), (27, 37), (35, 37), (43, 38), (24, 45), (32, 45), (40, 45), (29, 52), (35, 52)]
    out = two(path(d), '#ef3b46', '#c8202f', 4, 3)
    out += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.1" ry="1.7" fill="#ffe08a"/>' for x, y in samen)
    out += f'<path d="{stern_d(32, 21, 12, 6, 0.35)}" fill="#4f9a34"/>' + stiel("M32 19 L32 11", '#4f9a34', 3)
    return out


def drupen(cx, cy, r, ringe, hell, dunkel, rmin=4.2):
    out = ''
    rows = [(cx, cy - r + rmin)]
    pts = []
    for row in range(ringe):
        y = cy - r * 0.62 + row * (2 * r * 0.62 / max(1, ringe - 1))
        breite = math.sqrt(max(0, r * r - (y - cy) ** 2)) - rmin * 0.7
        n = max(2, int(breite * 2 / (rmin * 1.75)) + 1)
        for k in range(n):
            x = cx - breite + k * (2 * breite / (n - 1))
            pts.append((x + (rmin * 0.4 if row % 2 else 0), y))
    for x, y in pts:
        out += two(circle(x, y, rmin), hell, dunkel, rmin * 0.35, rmin * 0.3)
    return out


@icon('himbeere')
def _():
    d = "M32 58 C20 56 13 45 14 34 C15 25 22 20 32 20 C42 20 49 25 50 34 C51 45 44 56 32 58Z"
    out = flat(path(d), '#c81e45')
    out += clip_in(path(d), drupen(32, 39, 19, 5, '#ec4766', '#c81e45', 4.4))
    out += f'<path d="{stern_d(32, 20, 11, 5, 0.38)}" fill="#5aa13a"/>' + stiel("M32 18 L32 10", '#5aa13a', 3)
    return out


@icon('brombeere')
def _():
    d = "M32 58 C21 56 15 46 15 35 C15 26 22 20 32 20 C42 20 49 26 49 35 C49 46 43 56 32 58Z"
    out = flat(path(d), '#2a1638')
    out += clip_in(path(d), drupen(32, 39, 18, 5, '#4b2b63', '#2a1638', 4.3))
    out += ''.join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#b9a6d6"/>' for x, y in [(24, 30), (30, 29), (22, 38), (29, 37), (25, 45)])
    out += f'<path d="{stern_d(32, 20, 10, 5, 0.38)}" fill="#5aa13a"/>' + stiel("M32 18 L32 10", '#5aa13a', 3)
    return out


def heidel(x, y, r):
    return (two(circle(x, y, r), '#5677d6', '#3a54a8', r * 0.28, r * 0.22)
            + f'<path d="{stern_d(x + r * 0.15, y - r * 0.15, r * 0.36, 5, 0.45)}" fill="#2c3f7c"/>')


@icon('heidelbeere')
def _():
    return heidel(22, 25, 12) + heidel(42, 31, 12) + heidel(28, 45, 13) + blatt(44, 50, 13, 5, 60)


@icon('johannisbeere')
def _():
    out = stiel("M14 10 Q26 18 30 28 Q34 40 40 50", '#6d8a3a', 2.2)
    for x, y in [(19, 19), (28, 26), (22, 33), (33, 36), (27, 44), (40, 45), (35, 54)]:
        out += two(circle(x, y, 5.6), '#ea2d42', '#b81a2c', 1.6, 1.4)
        out += f'<circle cx="{x - 1.8}" cy="{y - 1.8}" r="1.3" fill="#fff" fill-opacity="0.7"/>'
    out += blatt(30, 22, 16, 7, 70)
    return out


def stachel(x, y, rx, ry, rot):
    out = two(ellipse(x, y, rx, ry, rot), '#a6d46a', '#7fb145', 2.5, 2)
    a = math.radians(rot)
    for k in (-0.5, 0, 0.5):
        out += clip_in(ellipse(x, y, rx, ry, rot), line(
            f"M{f(x + k * rx * math.cos(a) - ry * math.sin(a))} {f(y + k * rx * math.sin(a) + ry * math.cos(a) * -1 + 0)} "
            f"Q{f(x + k * rx * 1.6 * math.cos(a))} {f(y + k * rx * 1.6 * math.sin(a))} "
            f"{f(x + k * rx * math.cos(a) + ry * math.sin(a))} {f(y + k * rx * math.sin(a) + ry * math.cos(a))}", '#e4f3c8', 1.2))
    return out


@icon('stachelbeere')
def _():
    return (stachel(23, 37, 12, 15, -15) + stachel(42, 40, 12, 15, 12)
            + stiel("M25 22 Q28 13 33 9", '#6b4a2a', 2) + stiel("M41 25 Q39 14 33 9", '#6b4a2a', 2))


@icon('tafeltraube')
def _():
    pos = [(20, 24), (31, 23), (42, 24), (25, 33), (36, 33), (47, 32), (19, 34), (30, 42), (41, 42), (35, 51), (24, 43)]
    pos = [(20, 24), (31, 23), (42, 24), (25, 33.5), (36, 33.5), (47, 33), (30, 43), (41, 43), (35, 52), (19, 34)]
    out = stiel("M31 16 Q31 10 35 6", BRAUN, 3) + blatt(34, 12, 15, 7, 70)
    out += beeren(pos, 6.3, '#a9d15c', '#84ad3a')
    return out


@icon('cranberry')
def _():
    out = ''
    for x, y, rx, ry, rot in [(21, 26, 10, 12, -20), (43, 30, 10, 12, 18), (30, 46, 11, 12, 5)]:
        out += two(ellipse(x, y, rx, ry, rot), '#c4182f', '#8d0f21', 3, 2.5)
        out += f'<circle cx="{x + 1}" cy="{y + ry - 3}" r="1.6" fill="#5a0a15"/>'
        out += f'<circle cx="{x - 4}" cy="{y - 4}" r="2" fill="#fff" fill-opacity="0.45"/>'
    return out


@icon('preiselbeere')
def _():
    out = stiel("M12 52 Q30 40 50 12", '#6b4a2a', 2.5)
    for x, y, w in [(18, 47, -40), (30, 37, 40), (37, 27, -40), (46, 18, 30)]:
        out += blatt(x, y, 11, 4.5, w, '#3f7d32', '#2c5d23')
    out += beeren([(24, 30), (34, 44), (44, 36), (28, 52), (40, 50)], 5.3, '#e02a3c', '#a9182a', '#ffb3bd')
    return out


@icon('holunderbeere')
def _():
    out = ''
    for zx, zy in [(14, 36), (22, 26), (32, 22), (42, 26), (50, 36), (32, 34), (22, 40), (42, 40)]:
        out += line(f"M32 58 Q32 44 {zx} {zy}", '#a0395f', 1.6)
    pos = [(10, 34), (14, 30), (18, 36), (19, 24), (24, 22), (25, 28), (29, 18), (34, 19), (32, 25), (38, 22),
           (40, 28), (44, 24), (47, 31), (52, 34), (49, 38), (29, 31), (34, 31), (31, 37), (19, 42), (24, 39),
           (40, 37), (45, 42), (37, 41), (14, 39), (27, 44)]
    out += beeren(pos, 3.2, '#3d2a5c', '#221535')
    return out


@icon('eberesche')
def _():
    out = ''
    for k in range(5):
        out += blatt(34 + k * 3.2, 42 - k * 5, 8, 2.8, 80, '#5c9c3c', '#467a2d') + blatt(34 + k * 3.2, 42 - k * 5, 8, 2.8, -10, '#5c9c3c', '#467a2d')
    out += line("M32 44 L50 20", '#5c7a30', 1.8)
    for zx, zy in [(16, 26), (24, 20), (12, 36), (22, 34)]:
        out += line(f"M30 50 Q24 40 {zx} {zy}", '#8a5a2a', 1.6)
    pos = [(12, 26), (17, 22), (22, 17), (27, 21), (14, 31), (20, 28), (25, 27), (9, 36), (15, 37), (21, 35), (26, 33), (18, 42), (24, 40)]
    out += beeren(pos, 3.8, '#f2622d', '#cf3e16')
    return out


@icon('sanddorn')
def _():
    out = stiel("M10 56 L54 8", '#7a6a5a', 3)
    for k in range(5):
        x, y = 14 + k * 9, 52 - k * 10
        out += blatt(x, y, 13, 2.6, -70, '#9fb39b', '#7c917a') if k % 2 else blatt(x, y, 13, 2.6, 20, '#9fb39b', '#7c917a')
    pos = []
    for k in range(7):
        x, y = 16 + k * 5.6, 48 - k * 6.2
        pos += [(x - 4, y - 1.5), (x + 4, y + 1.5)]
    for x, y in pos:
        out += two(ellipse(x, y, 3.4, 4.2, -40), '#f9a21b', '#e07a06', 1, 1)
    return out


@icon('schlehe')
def _():
    out = stiel("M8 18 Q32 22 56 14", '#4a3a3a', 3) + line("M20 20 L17 12", '#4a3a3a', 2) + line("M44 18 L48 11", '#4a3a3a', 2)
    for x, y, r in [(22, 34, 9), (40, 36, 10), (31, 49, 9)]:
        out += stiel(f"M{x} 20 L{x} {y - r + 1}", '#4a3a3a', 1.6)
        out += two(circle(x, y, r), '#5d64a8', '#3c4180', 2.5, 2.2)
        out += clip_in(circle(x, y, r), f'<circle cx="{x - 3}" cy="{y - 4}" r="{r * 0.55}" fill="#8f97cc"/>')
    return out


@icon('hagebutte')
def _():
    d = "M32 54 C22 54 18 44 18 36 C18 27 24 21 32 21 C40 21 46 27 46 36 C46 44 42 54 32 54Z"
    out = two(path(d), '#e8452c', '#bf2c17', 4, 3)
    out += licht("M24 33 Q24 28 27 26", '#ffd2c6', 2, 0.8)
    for w in (-60, -25, 0, 25, 60):
        out += blatt(32, 22, 11, 1.8, w, '#4a3a2a', '#3a2a1a')
    out += stiel("M32 22 L32 12", '#6b4a2a', 2.5) + line("M32 54 L32 57", '#3a2a1a', 2)
    return out


@icon('dattel')
def _():
    out = ''
    for x, y, rot in [(23, 32, -30), (40, 34, 25)]:
        out += two(ellipse(x, y, 9, 19, rot), '#9a5420', '#6d3611', 3, 2)
        a = math.radians(rot)
        for k in (-8, 0, 8):
            cx, cy = x - k * math.sin(a), y + k * math.cos(a)
            out += clip_in(ellipse(x, y, 9, 19, rot), line(
                f"M{f(cx - 6 * math.cos(a))} {f(cy - 6 * math.sin(a))} q3 2 6 {f(1)}", '#c27a3e', 1.4))
        out += f'<circle cx="{f(x + 17 * math.sin(a))}" cy="{f(y - 17 * math.cos(a))}" r="2" fill="#d8b46a"/>'
    return out


@icon('feige')
def _():
    ganz = "M24 14 C24 22 12 28 12 41 C12 50 18 56 26 56 C34 56 40 50 40 41 C40 28 28 22 28 14Z"
    halb = "M42 22 C42 28 31 32 31 43 C31 51 36 57 43 57 C50 57 56 51 56 43 C56 32 46 28 46 22Z"
    out = two(path(ganz), '#7d3a72', '#5a2552', 4, 3) + stiel("M26 15 L26 9", '#6b8a3a', 3)
    out += flat(path(halb), '#6d3366')
    inner = "M44 25 C44 30 34.5 34 34.5 43.5 C34.5 49.5 38 54 44 54 C50 54 53.5 49.5 53.5 43.5 C53.5 34 44 30 44 25Z"
    out += flat(path(inner), '#f2a3a8')
    out += flat(path("M44 31 C44 35 38.5 38 38.5 44 C38.5 48.5 41 51 44 51 C47 51 49.5 48.5 49.5 44 C49.5 38 44 35 44 31Z"), '#e5536e')
    out += dots([(42, 40), (46, 42), (43, 46), (47, 47), (41, 49), (45, 37)], 0.9, '#ffe2a8')
    return out


@icon('kaki')
def _():
    d = "M32 23 C45 23 53 30 53 40 C53 50 44 56 32 56 C20 56 11 50 11 40 C11 30 19 23 32 23Z"
    out = two(path(d), '#f8862a', '#dc5f0c', 5, 3)
    out += f'<path d="{stern_d(32, 25, 13, 4, 0.32, 45)}" fill="#71823a" stroke="#71823a" stroke-width="2" stroke-linejoin="round"/>'
    out += stiel("M32 24 L32 16", '#5a4a2a', 3) + licht("M17 38 Q18 32 22 30", '#ffd6a8', 2.2, 0.9)
    return out


@icon('granatapfel')
def _():
    d = "M26 17 L28 12 L30 16 L32 11 L34 16 L36 12 L38 17 C47 19 53 27 53 37 C53 49 44 57 32 57 C20 57 11 49 11 37 C11 27 17 19 26 17Z"
    out = two(path(d), '#d8233c', '#a4162b', 5, 3)
    out += licht("M18 34 Q19 27 24 24", '#ffc2c9', 2.4, 0.9)
    return out


@icon('passionsfrucht')
def _():
    out = two(circle(24, 28, 16), '#6a3270', '#4a1f50', 4, 3)
    out += ''.join(f'<circle cx="{x}" cy="{y}" r="1" fill="#9a6aa0"/>' for x, y in [(16, 22), (22, 18), (28, 24), (18, 32), (26, 34)])
    out += f'<circle cx="41" cy="41" r="16" fill="#5a2a60"/><circle cx="41" cy="41" r="13.5" fill="#f7f0e0"/><circle cx="41" cy="41" r="11.5" fill="#f5c51c"/>'
    out += dots([(36, 36), (42, 35), (47, 39), (37, 43), (43, 42), (46, 46), (40, 48), (35, 47.5)], 1.6, '#3a2a1a')
    return out


@icon('papaya')
def _():
    d = "M32 6 C42 6 48 18 48 34 C48 49 41 58 32 58 C23 58 16 49 16 34 C16 18 22 6 32 6Z"
    out = flat(path(d), '#86b83c')
    out += flat(path("M32 9 C40 9 45 19 45 34 C45 47 39 55 32 55 C25 55 19 47 19 34 C19 19 24 9 32 9Z"), '#f88b3a')
    out += flat(path("M32 22 C36 22 38 28 38 36 C38 44 35 48 32 48 C29 48 26 44 26 36 C26 28 28 22 32 22Z"), '#e8622a')
    out += dots([(30, 27), (34, 28), (31, 32), (35, 34), (29, 37), (33, 39), (31, 43), (35, 43)], 1.8, '#2a1a14')
    return out


@icon('physalis')
def _():
    out = ''
    for w, farbe in [(-70, '#e8d39e'), (70, '#d8bf80'), (-35, '#eedcae'), (35, '#e0c88e')]:
        out += f'<path d="{blatt_d(32, 30, 26, 10, w + 180)}" fill="{farbe}"/>'
    out += two(circle(32, 34, 12), '#f9a51e', '#e37d08', 3, 2.5)
    out += f'<circle cx="28" cy="30" r="2.4" fill="#ffd890"/>' + stiel("M32 22 Q33 12 38 8", '#a08a5a', 2.5)
    return out


@icon('cherimoya')
def _():
    d = "M32 58 C18 52 12 40 13 30 C14 20 22 15 32 18 C42 15 50 20 51 30 C52 40 46 52 32 58Z"
    out = two(path(d), '#a2cf6a', '#7db04a', 4, 3)
    sc = ''
    for row, y in enumerate(range(24, 56, 7)):
        for x in range(14 + (row % 2) * 4, 52, 8):
            sc += line(f"M{x - 3.5} {y} Q{x} {y + 4} {x + 3.5} {y}", '#5d9036', 1.4)
    out += clip_in(path(d), sc) + stiel("M32 18 L32 10", '#6b4a2a', 3)
    return out


@icon('kaktusfeige')
def _():
    d = "M32 10 C41 10 47 20 47 34 C47 48 41 57 32 57 C23 57 17 48 17 34 C17 20 23 10 32 10Z"
    out = two(path(d), '#d63a6c', '#a8204e', 4, 3)
    out += clip_in(path(d), '<rect x="0" y="0" width="64" height="16" fill="#7aa64a"/>')
    for x, y in [(25, 20), (37, 22), (30, 29), (40, 33), (24, 36), (33, 40), (27, 47), (38, 48)]:
        out += f'<circle cx="{x}" cy="{y}" r="1.6" fill="#f6d36a"/>'
    return out


@icon('litchi')
def _():
    out = two(path(wellenkreis_d(24, 30, 17, 14, 1.2)), '#d8343c', '#a91f2a', 4, 3)
    sc = ''
    for x, y in [(16, 24), (24, 20), (32, 24), (14, 33), (22, 30), (30, 32), (18, 40), (26, 39)]:
        sc += f'<path d="{stern_d(x, y, 3, 3, 0.4, 10)}" fill="#b52430"/>'
    out += clip_in(path(wellenkreis_d(24, 30, 17, 14, 1.2)), sc)
    out += two(ellipse(43, 44, 12, 13), '#f6f2e6', '#ddd6c2', 3, 2.5)
    out += stiel("M24 13 L25 7", '#6b4a2a', 2.5)
    return out


@icon('pitahaya')
def _():
    d = "M32 12 C43 12 50 22 50 36 C50 49 42 57 32 57 C22 57 14 49 14 36 C14 22 21 12 32 12Z"
    out = ''
    for x, y, w in [(20, 22, -50), (44, 22, 50), (14, 38, -80), (50, 38, 80), (22, 50, -130), (42, 50, 130), (32, 13, 0)]:
        out += blatt(x, y, 11, 4, w, '#8bc34a', '#689f38')
    out += two(path(d), '#e8336f', '#bd1d55', 4, 3)
    for x, y, w in [(26, 26, -30), (38, 26, 30), (22, 38, -60), (42, 38, 60), (32, 44, 0)]:
        out += f'<path d="{blatt_d(x, y, 9, 3.5, w)}" fill="#f8a0bd"/>'
        out += f'<path d="{blatt_d(x + 4 * math.sin(math.radians(w)), y - 4 * math.cos(math.radians(w)), 5, 2.2, w)}" fill="#8bc34a"/>'
    return out


@icon('kiwano')
def _():
    d = "M32 12 C43 12 51 21 51 34 C51 47 43 56 32 56 C21 56 13 47 13 34 C13 21 21 12 32 12Z"
    out = ''
    for k in range(14):
        a = 2 * math.pi * k / 14
        x, y = 32 + 20 * math.sin(a), 34 - 23 * math.cos(a)
        x2, y2 = 32 + 26 * math.sin(a), 34 - 29 * math.cos(a)
        out += f'<path d="M{f(x - 3 * math.cos(a))} {f(y - 3 * math.sin(a))} L{f(x2)} {f(y2)} L{f(x + 3 * math.cos(a))} {f(y + 3 * math.sin(a))}Z" fill="#e2861c"/>'
    out += two(path(d), '#f7a82a', '#e07e0e', 4, 3)
    for x, y in [(24, 24), (38, 23), (31, 32), (22, 38), (41, 37), (30, 46)]:
        out += f'<path d="M{x} {y + 3} L{x + 1.5} {y - 3} L{x + 3} {y + 3}Z" fill="#c96a08"/>'
    return out


@icon('kiwi')
def _():
    out = two(ellipse(25, 28, 17, 14, -20), '#a67c4e', '#7d5a34', 4, 3)
    out += f'<circle cx="41" cy="41" r="16" fill="#7d5a34"/><circle cx="41" cy="41" r="14" fill="#8cc63f"/><circle cx="41" cy="41" r="5" fill="#eef6d6"/>'
    for k in range(10):
        a = 2 * math.pi * k / 10
        out += f'<ellipse cx="{f(41 + 8 * math.sin(a))}" cy="{f(41 - 8 * math.cos(a))}" rx="0.9" ry="1.8" fill="#2a2a1a" transform="rotate({f(math.degrees(a))} {f(41 + 8 * math.sin(a))} {f(41 - 8 * math.cos(a))})"/>'
    return out


@icon('avocado')
def _():
    d = "M32 6 C39 6 42 14 44 22 C47 30 52 36 52 44 C52 53 43 59 32 59 C21 59 12 53 12 44 C12 36 17 30 20 22 C22 14 25 6 32 6Z"
    out = flat(path(d), '#2f6b2a')
    inner = "M32 10 C37 10 39 16 41 23 C44 31 48.5 37 48.5 44 C48.5 51 41 55.5 32 55.5 C23 55.5 15.5 51 15.5 44 C15.5 37 20 31 23 23 C25 16 27 10 32 10Z"
    out += flat(path(inner), '#d9e98a') + clip_in(path(inner), '<rect x="0" y="0" width="64" height="64" fill="#bcd86a"/><circle cx="31" cy="44" r="14" fill="#d9e98a"/>')
    out += two(circle(32, 42, 9.5), '#9a5a2a', '#6f3c18', 3, 2.5) + '<circle cx="29" cy="39" r="2.4" fill="#c58550"/>'
    return out


@icon('banane')
def _():
    d = "M12 18 C10 34 20 50 40 52 C47 52.6 53 50 55 46 C49 47 42 46 35 42 C24 35 19 26 19 16 C18 13 13 13 12 18Z"
    out = two(path(d), '#f8d540', '#e2b318', -3, 3)
    out += line("M14 16 Q22 40 44 48", '#eab92a', 1.6)
    out += f'<path d="M13 19 L12 11 L17 10 L18 16Z" fill="#6b5a2a"/><circle cx="54.5" cy="46.5" r="1.8" fill="#4a3a1a"/>'
    return out


@icon('ananas')
def _():
    out = ''
    for w, l in [(-40, 16), (40, 16), (-15, 21), (15, 21), (0, 24)]:
        out += blatt(32, 24, l, 4.2, w, '#5aa13a', '#3f7d2a')
    d = "M32 22 C43 22 49 31 49 41 C49 52 42 59 32 59 C22 59 15 52 15 41 C15 31 21 22 32 22Z"
    out += two(path(d), '#f7b82a', '#e0911a', 4, 3)
    gitter = ''
    for k in range(-30, 40, 7):
        gitter += line(f"M{14 + k} 20 L{14 + k + 40} 62", '#c97a10', 1.4) + line(f"M{50 - k} 20 L{50 - k - 40} 62", '#c97a10', 1.4)
    out += clip_in(path(d), gitter)
    return out


@icon('mango')
def _():
    d = "M40 10 C52 14 56 30 50 43 C45 53 33 59 22 55 C12 51 9 40 15 32 C20 25 28 26 31 20 C33 15 35 9 40 10Z"
    out = flat(path(d), '#fbb33a') + clip_in(path(d), '<circle cx="54" cy="18" r="22" fill="#e8562e"/><circle cx="47" cy="24" r="12" fill="#f07a30"/>')
    out += stiel("M40 11 Q41 7 44 6", '#6b4a2a', 2.5) + blatt(42, 8, 14, 5, -60)
    return out


def zitrus(cx, cy, r, hell, dunkel, poren):
    out = two(circle(cx, cy, r), hell, dunkel, r * 0.24, r * 0.18)
    out += dots([(cx - r * 0.4, cy - r * 0.3), (cx + r * 0.1, cy - r * 0.5), (cx - r * 0.55, cy + r * 0.2), (cx + r * 0.3, cy + r * 0.1), (cx - r * 0.1, cy + r * 0.5)], 0.9, poren)
    return out


@icon('orange')
def _():
    return zitrus(32, 36, 20, '#fb9426', '#e8700a', '#d86a10') + stiel("M32 16 L32 12", '#6b8a3a', 2.5) + blatt(33, 14, 13, 5, 60) + '<circle cx="32" cy="16.5" r="1.6" fill="#6b8a3a"/>'


@icon('mandarine')
def _():
    out = two(ellipse(32, 38, 21, 17), '#fc8a1a', '#e3650a', 5, 3)
    out += dots([(23, 34), (30, 30), (39, 33), (25, 42), (36, 41)], 0.9, '#d65f0a')
    out += blatt(32, 22, 14, 5.5, 55) + blatt(32, 22, 12, 4.5, -45) + '<circle cx="32" cy="22" r="1.8" fill="#6b8a3a"/>'
    return out


@icon('grapefruit')
def _():
    out = two(circle(22, 26, 15), '#f7b23a', '#e08a2a', 4, 3)
    out += '<circle cx="40" cy="40" r="18" fill="#f2a43a"/><circle cx="40" cy="40" r="15.8" fill="#fff3e0"/><circle cx="40" cy="40" r="14" fill="#f2566b"/>'
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        out += line(f"M40 40 L{f(40 + 14 * math.sin(a))} {f(40 - 14 * math.cos(a))}", '#fff3e0', 1.4)
    out += '<circle cx="40" cy="40" r="2" fill="#fff3e0"/>'
    return out


@icon('zitrone')
def _():
    d = "M8 34 C9 31 12 30 14 29 C18 20 26 16 34 16 C44 16 50 22 52 29 C54 30 56 32 56 34 C56 36 54 38 52 39 C50 46 43 52 33 52 C24 52 17 47 14 39 C12 38 8 37 8 34Z"
    return (two(path(d), '#fbe04a', '#e6c21a', 4, 3) + dots([(22, 28), (30, 24), (40, 26), (24, 40), (36, 42)], 0.9, '#d9b412')
            + blatt(38, 17, 13, 5, 50) + licht("M18 32 Q20 26 25 23", '#fff6c0', 2.2, 0.9))


@icon('limette')
def _():
    out = two(ellipse(24, 30, 17, 15, -10), '#7cbf3a', '#5a9a24', 4, 3)
    out += dots([(17, 26), (24, 22), (20, 34), (29, 30)], 0.9, '#4f8a1c')
    out += '<circle cx="42" cy="42" r="15" fill="#5a9a24"/><circle cx="42" cy="42" r="13" fill="#e6f5c0"/><circle cx="42" cy="42" r="11.5" fill="#a8d85a"/>'
    for k in range(8):
        a = 2 * math.pi * k / 8
        out += line(f"M42 42 L{f(42 + 11.5 * math.sin(a))} {f(42 - 11.5 * math.cos(a))}", '#e6f5c0', 1.3)
    return out


@icon('melone')
def _():
    d = "M6 30 C6 46 18 56 32 56 C46 56 58 46 58 30Z"
    out = flat(path(d), '#8cbf4a')
    out += flat(path("M10 30 C10 43 20 52 32 52 C44 52 54 43 54 30Z"), '#f2f0c8')
    out += flat(path("M12 30 C12 42 21 50 32 50 C43 50 52 42 52 30Z"), '#fba553')
    out += flat(path("M20 30 C20 37 25 41 32 41 C39 41 44 37 44 30Z"), '#f58a2e')
    out += dots([(24, 33), (29, 35), (35, 35), (40, 33), (32, 32)], 1.4, '#f8dca0')
    return out


@icon('wassermelone')
def _():
    d = "M6 22 C6 40 18 54 32 54 C46 54 58 40 58 22Z"
    out = flat(path(d), '#3f8f3a')
    out += flat(path("M9 22 C9 38 20 50 32 50 C44 50 55 38 55 22Z"), '#e9f5c9')
    out += flat(path("M11 22 C11 37 21 48 32 48 C43 48 53 37 53 22Z"), '#f2464f')
    for x, y in [(20, 28), (28, 31), (36, 31), (44, 28), (24, 37), (32, 40), (40, 37)]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="1.3" ry="2.1" fill="#2a1a1a"/>'
    return out
