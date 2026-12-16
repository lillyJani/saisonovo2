# Bausteine für die flachen Obst- und Gemüse-Symbole (64 × 64).
# Stil: klare Flächen, je Form eine helle und eine dunkle Farbe (harte Kante, kein Verlauf),
# keine Umrisse, keine Glanzeffekte. Kleine helle Striche nur als Lichtkante.
import math

_n = [0]


def uid():
    _n[0] += 1
    return f"k{_n[0]}"


def reset():
    _n[0] = 0


def f(x):
    return f"{x:.1f}".rstrip('0').rstrip('.')


# ── Grundformen (geben eine Funktion fill -> SVG zurück) ─────────────────────
def path(d):
    return lambda fill: f'<path d="{d}" fill="{fill}"/>'


def circle(cx, cy, r):
    return lambda fill: f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"/>'


def ellipse(cx, cy, rx, ry, rot=0):
    t = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ''
    return lambda fill: f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{t}/>'


def flat(shape, fill):
    return shape(fill)


def two(shape, hell, dunkel, dx=4, dy=3):
    """Form mit dunkler Sichel unten rechts (flache Zweifarbigkeit)."""
    i = uid()
    return (f'<clipPath id="{i}">{shape("#000")}</clipPath>{shape(dunkel)}'
            f'<g clip-path="url(#{i})"><g transform="translate({f(-dx)} {f(-dy)})">{shape(hell)}</g></g>')


def half(shape, hell, dunkel, x=32, winkel=0):
    """Form, deren rechte Hälfte (ab x) dunkler ist – für Blätter und Schnittflächen."""
    i = uid()
    rot = f' transform="rotate({f(winkel)} {f(x)} 32)"' if winkel else ''
    return (f'<clipPath id="{i}"><rect x="{f(x)}" y="-40" width="140" height="160"{rot}/></clipPath>'
            f'{shape(hell)}<g clip-path="url(#{i})">{shape(dunkel)}</g>')


def clip_in(shape, inhalt):
    i = uid()
    return f'<clipPath id="{i}">{shape("#000")}</clipPath><g clip-path="url(#{i})">{inhalt}</g>'


def line(d, farbe, w=2.5, cap='round'):
    return f'<path d="{d}" fill="none" stroke="{farbe}" stroke-width="{f(w)}" stroke-linecap="{cap}" stroke-linejoin="round"/>'


def licht(d, farbe='#fff', w=2.2, op=0.55):
    return f'<path d="{d}" fill="none" stroke="{farbe}" stroke-opacity="{op}" stroke-width="{f(w)}" stroke-linecap="round"/>'


def dots(punkte, r, farbe):
    return ''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{farbe}"/>' for x, y in punkte)


def g(inhalt, tx=0, ty=0, rot=0, s=1, cx=32, cy=32):
    t = []
    if tx or ty:
        t.append(f'translate({f(tx)} {f(ty)})')
    if rot:
        t.append(f'rotate({f(rot)} {f(cx)} {f(cy)})')
    if s != 1:
        t.append(f'translate({f(cx)} {f(cy)}) scale({f(s)}) translate({f(-cx)} {f(-cy)})')
    return f'<g transform="{" ".join(t)}">{inhalt}</g>' if t else inhalt


# ── Blätter, Stiele ─────────────────────────────────────────────────────────
def blatt_d(x, y, laenge, breite, winkel):
    """Spitzes Blatt, Ansatz bei (x, y), zeigt in Richtung winkel (Grad, 0 = nach oben)."""
    a = math.radians(winkel)
    ux, uy = math.sin(a), -math.cos(a)        # Richtung
    nx, ny = -uy, ux                           # Normale
    sx, sy = x + ux * laenge, y + uy * laenge
    def pt(t, s):
        return f(x + ux * laenge * t + nx * breite * s), f(y + uy * laenge * t + ny * breite * s)
    a1, a2 = pt(0.25, 1), pt(0.8, 0.85)
    b1, b2 = pt(0.8, -0.85), pt(0.25, -1)
    return (f"M{f(x)} {f(y)} C{a1[0]} {a1[1]} {a2[0]} {a2[1]} {f(sx)} {f(sy)} "
            f"C{b1[0]} {b1[1]} {b2[0]} {b2[1]} {f(x)} {f(y)}Z")


def blatt(x, y, laenge, breite, winkel, hell='#6ab04c', dunkel='#4a8a33', ader=True):
    d = blatt_d(x, y, laenge, breite, winkel)
    a = math.radians(winkel)
    ux, uy = math.sin(a), -math.cos(a)
    nx, ny = -uy, ux
    # dunkle Hälfte: Dreieck aus Mittellinie + eine Seite
    sx, sy = x + ux * laenge, y + uy * laenge
    hd = (f"M{f(x)} {f(y)} L{f(sx)} {f(sy)} L{f(sx + nx * 40)} {f(sy + ny * 40)} "
          f"L{f(x + nx * 40)} {f(y + ny * 40)}Z")
    i = uid()
    out = (f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{hell}"/>'
           f'<g clip-path="url(#{i})"><path d="{hd}" fill="{dunkel}"/></g>')
    return out


def stiel(d, farbe='#7a5230', w=3):
    return line(d, farbe, w)


def kelch(cx, cy, r, zacken, farbe, dunkel=None, innen=0.35, dreh=0):
    """Sternförmiger Kelch (Tomate, Erdbeere, Kaki)."""
    pts = []
    for k in range(zacken * 2):
        rr = r if k % 2 == 0 else r * innen
        a = math.radians(dreh + k * 180 / zacken)
        pts.append(f"{f(cx + rr * math.sin(a))} {f(cy - rr * math.cos(a))}")
    d = "M" + " L".join(pts) + "Z"
    return f'<path d="{d}" fill="{farbe}" stroke="{farbe}" stroke-width="1.6" stroke-linejoin="round"/>'


def stern_d(cx, cy, r, zacken, innen=0.5, dreh=0):
    pts = []
    for k in range(zacken * 2):
        rr = r if k % 2 == 0 else r * innen
        a = math.radians(dreh + k * 180 / zacken)
        pts.append(f"{f(cx + rr * math.sin(a))} {f(cy - rr * math.cos(a))}")
    return "M" + " L".join(pts) + "Z"


def wellenkreis_d(cx, cy, r, n, tiefe, dreh=0):
    """Kreis mit gewelltem Rand (Salatköpfe, Kohl, Litchi)."""
    pts = []
    schritte = n * 8
    for k in range(schritte + 1):
        a = 2 * math.pi * k / schritte + math.radians(dreh)
        rr = r + tiefe * math.cos(n * a)
        pts.append((cx + rr * math.sin(a), cy - rr * math.cos(a)))
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z"


def zacken_d(cx, cy, r, n, tiefe, dreh=0, rx=None, ry=None):
    """Ausgefranster Rand (Endivie, Grünkohl)."""
    rx = rx or r
    ry = ry or r
    pts = []
    for k in range(n * 2):
        rr = 1 if k % 2 == 0 else 1 - tiefe
        a = 2 * math.pi * k / (n * 2) + math.radians(dreh)
        pts.append((cx + rx * rr * math.sin(a), cy - ry * rr * math.cos(a)))
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z"


def beeren(punkte, r, hell, dunkel, licht_farbe=None):
    out = ''
    for x, y in punkte:
        out += two(circle(x, y, r), hell, dunkel, dx=r * 0.28, dy=r * 0.22)
        if licht_farbe:
            out += f'<circle cx="{f(x - r * 0.38)}" cy="{f(y - r * 0.38)}" r="{f(r * 0.22)}" fill="{licht_farbe}"/>'
    return out
