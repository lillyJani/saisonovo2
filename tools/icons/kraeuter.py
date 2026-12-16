# Symbole für frische Kräuter (gehören zu den Produkten im Saisonkalender)
from basis import *

I = {}


def icon(id_):
    def deko(fn):
        I[id_] = fn
        return fn
    return deko


def zweig(x0, y0, x1, y1, farbe='#5a8a3a', w=2.2):
    return line(f"M{x0} {y0} Q{(x0 + x1) / 2 + 3} {(y0 + y1) / 2} {x1} {y1}", farbe, w)


def gezahnt(cx, cy, l, b, w, hell, dunkel):
    pts = []
    for k in range(11):
        t = k / 10
        bb = b * math.sin(math.pi * t) * (1 if k % 2 else 0.8)
        pts.append((t * l, bb))
    rechts = " ".join(f"L{f(bb)} {f(-tt)}" for tt, bb in pts)
    links = " ".join(f"L{f(-bb)} {f(-tt)}" for tt, bb in reversed(pts))
    return (f'<g transform="translate({f(cx)} {f(cy)}) rotate({w})"><path d="M0 0 {rechts} {links}Z" fill="{hell}"/>'
            f'<path d="M0 0 {rechts} L0 {f(-l)}Z" fill="{dunkel}"/>'
            f'<path d="M0 -2 L0 {f(-l + 3)} M0 {f(-l * 0.35)} l{f(b * 0.5)} -4 M0 {f(-l * 0.35)} l{f(-b * 0.5)} -4 M0 {f(-l * 0.6)} l{f(b * 0.4)} -3 M0 {f(-l * 0.6)} l{f(-b * 0.4)} -3" stroke="#c8ecb0" stroke-width="1" fill="none"/></g>')


@icon('petersilie')
def _():
    out = ''
    for w in (-30, 0, 30):
        a = math.radians(w)
        ex, ey = 32 + 22 * math.sin(a), 60 - 22 * math.cos(a)
        out += line(f"M32 60 L{f(ex)} {f(ey)}", '#6aa84f', 2)
        for dw in (-45, 45, 0):
            out += gezahnt(ex, ey, 13 if dw else 15, 6, w + dw, '#2f8a3a', '#1f6e2c')
    return out


@icon('basilikum')
def _():
    out = line("M32 60 L32 20", '#5a9a3a', 2.5)
    for y, l, s in [(48, 17, 1), (38, 15, -1), (28, 13, 1)]:
        out += blatt(32, y, l, 7.5, -60 * s, '#4caf3a', '#36902a') + blatt(32, y, l, 7.5, 60 * s, '#4caf3a', '#36902a')
    out += blatt(32, 22, 12, 6, 0, '#6cc24a', '#4caf3a')
    return out


@icon('schnittlauch')
def _():
    out = ''
    for k in range(7):
        x0 = 26 + k * 2
        x1 = 12 + k * 7
        out += line(f"M{x0} 58 Q{x0} 34 {x1} {14 + abs(k - 3) * 3}", '#3f8f3a' if k % 2 else '#5aa83a', 2.6)
    out += '<rect x="22" y="46" width="20" height="5" rx="2" fill="#c8a46a"/>'
    for x, y in [(12, 23), (47, 20)]:
        out += f'<path d="{stern_d(x, y, 6, 9, 0.55)}" fill="#b56ac8"/><circle cx="{x}" cy="{y}" r="3.2" fill="#cf8ade"/>'
    return out


@icon('dill')
def _():
    out = line("M32 60 L32 14", '#6a9a3a', 2.2)
    for y, l in [(50, 20), (40, 18), (30, 15), (21, 11)]:
        for s in (-1, 1):
            ex, ey = 32 + s * l, y - 10
            out += line(f"M32 {y} Q{32 + s * l * 0.5} {y - 2} {ex} {ey}", '#4f9a3a', 1.4)
            for t in (0.35, 0.6, 0.85):
                px, py = 32 + s * l * t, y - 10 * t * t - 1
                out += line(f"M{f(px)} {f(py)} l{f(s * 3)} -5", '#5aa83a', 1.1) + line(f"M{f(px)} {f(py)} l{f(s * 5)} -1", '#5aa83a', 1.1)
    return out


@icon('rosmarin')
def _():
    out = ''
    for x0, x1, rot in [(26, 20, -12), (38, 44, 12)]:
        out += line(f"M{x0} 60 L{x1} 8", '#7a6a4a', 2.2)
        for k in range(9):
            t = 0.12 + k * 0.1
            px, py = x0 + (x1 - x0) * t, 60 - 52 * t
            out += f'<path d="{blatt_d(px, py, 9, 1.6, rot - 55)}" fill="#3f6e3a"/><path d="{blatt_d(px, py, 9, 1.6, rot + 55)}" fill="#55884a"/>'
    return out


@icon('thymian')
def _():
    out = ''
    for x0, x1, y1 in [(32, 18, 14), (32, 32, 8), (32, 46, 14)]:
        out += line(f"M{x0} 60 Q{(x0 + x1) / 2} 36 {x1} {y1}", '#7a5a3a', 1.6)
        for t in (0.3, 0.45, 0.6, 0.75, 0.9):
            px = x0 + (x1 - x0) * t * t
            py = 60 - (60 - y1) * t
            out += f'<ellipse cx="{f(px - 2.6)}" cy="{f(py)}" rx="2.2" ry="1.5" fill="#6a9a5a"/><ellipse cx="{f(px + 2.6)}" cy="{f(py)}" rx="2.2" ry="1.5" fill="#557f48"/>'
    return out


@icon('salbei')
def _():
    out = line("M32 60 L32 30", '#7a8a6a', 2.4)
    for w, l in [(-50, 24), (50, 24), (-18, 28), (18, 28)]:
        out += blatt(32, 44 if abs(w) > 30 else 34, l, 8, w, '#9aae8e', '#7d9372')
    for w, l in [(-50, 24), (50, 24), (-18, 28), (18, 28)]:
        a = math.radians(w)
        y = 44 if abs(w) > 30 else 34
        out += line(f"M32 {y} L{f(32 + (l - 4) * math.sin(a))} {f(y - (l - 4) * math.cos(a))}", '#c8d6be', 1.2)
    return out


@icon('oregano')
def _():
    out = ''
    for x1, y1 in [(20, 16), (32, 10), (44, 16)]:
        out += line(f"M32 60 Q{(32 + x1) / 2} 40 {x1} {y1}", '#6a5a3a', 1.6)
        for t in (0.35, 0.55, 0.75):
            px, py = 32 + (x1 - 32) * t, 60 - (60 - y1) * t
            out += two(circle(px - 3.4, py, 3.2), '#6aa84f', '#4f8a38', 1, 0.8) + two(circle(px + 3.4, py, 3.2), '#6aa84f', '#4f8a38', 1, 0.8)
        out += f'<circle cx="{x1}" cy="{y1}" r="3.2" fill="#d48ac0"/><circle cx="{x1 - 1}" cy="{y1 - 1}" r="1.4" fill="#ecb8de"/>'
    return out


@icon('minze')
def _():
    out = line("M32 60 L32 22", '#5a9a3a', 2.4)
    out += gezahnt(32, 48, 20, 8, -60, '#46b04a', '#30923a') + gezahnt(32, 48, 20, 8, 60, '#46b04a', '#30923a')
    out += gezahnt(32, 36, 17, 7, -45, '#56c058', '#3aa040') + gezahnt(32, 36, 17, 7, 45, '#56c058', '#3aa040')
    out += gezahnt(32, 26, 16, 7, 0, '#6cd06a', '#4cb04e')
    return out


@icon('melisse')
def _():
    out = line("M32 60 L32 22", '#6a9a3a', 2.4)
    out += gezahnt(32, 48, 19, 9, -62, '#9ccc4a', '#7cb032') + gezahnt(32, 48, 19, 9, 62, '#9ccc4a', '#7cb032')
    out += gezahnt(32, 34, 17, 8, -40, '#a8d65a', '#88ba3c') + gezahnt(32, 34, 17, 8, 40, '#a8d65a', '#88ba3c')
    out += '<circle cx="46" cy="16" r="9" fill="#f2cf3a"/><circle cx="46" cy="16" r="7.4" fill="#fff0a0"/>'
    out += ''.join(line(f"M46 16 L{f(46 + 7 * math.sin(math.radians(a)))} {f(16 - 7 * math.cos(math.radians(a)))}", '#f2cf3a', 1) for a in range(0, 360, 60))
    return out


@icon('koriander')
def _():
    out = ''
    for w in (-30, 0, 30):
        a = math.radians(w)
        ex, ey = 32 + 24 * math.sin(a), 58 - 24 * math.cos(a)
        out += line(f"M32 58 L{f(ex)} {f(ey)}", '#7ab85a', 1.8)
        for dw, r in [(-55, 5.6), (0, 6.6), (55, 5.6)]:
            b = math.radians(w + dw)
            cx, cy = ex + 5 * math.sin(b), ey - 5 * math.cos(b)
            out += two(path(wellenkreis_d(cx, cy, r, 5, 1.2, w + dw)), '#5ab43e', '#40962e', 1.2, 1)
    return out


@icon('baerlauch')
def _():
    out = ''
    for w, l in [(-28, 44), (28, 44), (-8, 50), (10, 48)]:
        out += blatt(32, 60, l, 7.5, w, '#3f9a3a', '#2c7a2c')
        a = math.radians(w)
        out += line(f"M32 60 L{f(32 + (l - 6) * math.sin(a))} {f(60 - (l - 6) * math.cos(a))}", '#a8dc90', 1.1)
    for x, y in [(44, 14), (50, 20), (42, 22)]:
        out += f'<path d="{stern_d(x, y, 4.2, 6, 0.45)}" fill="#ffffff" stroke="#e8f0e0" stroke-width="0.6"/><circle cx="{x}" cy="{y}" r="1.1" fill="#f2e070"/>'
    return out


@icon('bohnenkraut')
def _():
    out = ''
    for x1, y1 in [(22, 10), (42, 12)]:
        out += line(f"M32 60 L{x1} {y1}", '#6a5a3a', 1.8)
        for t in (0.25, 0.4, 0.55, 0.7, 0.85):
            px, py = 32 + (x1 - 32) * t, 60 - (60 - y1) * t
            out += f'<path d="{blatt_d(px, py, 10, 1.8, -40)}" fill="#4f8a3a"/><path d="{blatt_d(px, py, 10, 1.8, 40)}" fill="#6aa04f"/>'
        out += f'<circle cx="{x1}" cy="{y1}" r="2.4" fill="#c8a0d8"/>'
    return out


@icon('sauerampfer')
def _():
    out = ''
    for w, l in [(-25, 40), (25, 40), (0, 46)]:
        a = math.radians(w)
        out += line(f"M32 60 L{f(32 + 10 * math.sin(a))} {f(60 - 10 * math.cos(a))}", '#b8504a', 2.6)
        bx, by = 32 + 9 * math.sin(a), 60 - 9 * math.cos(a)
        d = f"M0 0 L-6 4 L-7 -6 C-8 -18 -4 -28 0 {-(l - 10)} C4 -28 8 -18 7 -6 L6 4Z"
        out += f'<g transform="translate({f(bx)} {f(by)}) rotate({w})"><path d="{d}" fill="#4f9a3a"/><path d="M0 0 L0 {-(l - 10)} C4 -28 8 -18 7 -6 L6 4Z" fill="#387a2a"/><path d="M0 2 L0 {-(l - 14)}" stroke="#d07a6a" stroke-width="1.2"/></g>'
    return out
