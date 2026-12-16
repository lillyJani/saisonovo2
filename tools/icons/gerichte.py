# Symbole für Gerichte (id-Präfix „g-“ im Sprite). Die App wählt sie nach Titel und Rezepttyp.
from basis import *

I = {}
TITEL = {}


def icon(id_, titel):
    def deko(fn):
        I[id_] = fn
        TITEL[id_] = titel
        return fn
    return deko


TELLER = '<ellipse cx="32" cy="38" rx="28" ry="20" fill="#e6e1d6"/><ellipse cx="32" cy="36" rx="28" ry="20" fill="#ffffff"/><ellipse cx="32" cy="36" rx="20" ry="13.5" fill="#f4f1ea"/>'
SCHUESSEL_D = "M6 30 L58 30 C58 46 46 56 32 56 C18 56 6 46 6 30Z"


def schuessel(farbe='#ffffff', dunkel='#e2ddd2', rand='#f2eee6'):
    return two(path(SCHUESSEL_D), farbe, dunkel, 5, 0) + f'<ellipse cx="32" cy="30" rx="26" ry="6" fill="{rand}"/>'


def dampf(xs=(24, 32, 40), y=20):
    return ''.join(line(f"M{x} {y} Q{x - 3} {y - 5} {x} {y - 9} Q{x + 3} {y - 13} {x} {y - 16}", '#c8c2b6', 2) for x in xs)


@icon('teller', 'Hauptgericht')
def _():
    out = TELLER
    out += two(ellipse(24, 34, 9, 6), '#e8b860', '#cc9840', 2, 1.5) + two(ellipse(20, 40, 6, 4.5), '#f0c870', '#d4a650', 1.5, 1.2)
    out += two(path("M32 30 C36 26 46 26 48 32 C50 38 44 42 38 42 C33 42 30 36 32 30Z"), '#b8603a', '#94482a', 2, 2)
    for x, y in [(26, 44), (31, 45), (36, 46)]:
        out += f'<circle cx="{x}" cy="{y}" r="3" fill="#5aa83a"/>'
    out += f'<circle cx="44" cy="44" r="3.4" fill="#f8872a"/>'
    return out


@icon('suppe', 'Suppe')
def _():
    out = dampf((24, 32, 40), 22) + schuessel()
    out += '<ellipse cx="32" cy="30" rx="23" ry="4.6" fill="#f2a43a"/>'
    out += dots([(24, 30), (34, 29), (40, 31)], 1.6, '#5aa83a') + '<circle cx="29" cy="31" r="1.8" fill="#f8d070"/>'
    return out


@icon('eintopf', 'Eintopf')
def _():
    out = dampf((24, 32, 40), 16)
    out += line("M6 30 L12 30", '#555c66', 4) + line("M52 30 L58 30", '#555c66', 4)
    out += two(path("M10 24 L54 24 L52 54 Q32 58 12 54Z"), '#7a828c', '#5a626c', 4, 0)
    out += '<ellipse cx="32" cy="24" rx="22" ry="5" fill="#5a626c"/><ellipse cx="32" cy="24" rx="20" ry="3.8" fill="#b8642e"/>'
    out += dots([(24, 24), (30, 23), (38, 24.5)], 1.8, '#f8a040') + dots([(34, 23.5), (42, 24)], 1.5, '#5aa83a')
    return out


@icon('salat', 'Salat')
def _():
    out = schuessel()
    # Inhalt liegt sichtbar in der Schüssel und ragt über den Rand
    innen = ''
    for x, y, w in [(16, 33, -55), (24, 31, -25), (33, 30, 5), (42, 31, 30), (49, 33, 55)]:
        innen += blatt(x, y, 14, 6.5, w, '#6ab84a', '#4f9a36')
    innen += '<circle cx="24" cy="25" r="4.6" fill="#e8402e"/><circle cx="41" cy="24" r="4.2" fill="#e8402e"/><circle cx="40" cy="22.6" r="1.2" fill="#ff9a8a"/>'
    innen += '<ellipse cx="32" cy="22" rx="4.4" ry="2.8" fill="#f2e070"/><ellipse cx="30" cy="27" rx="3" ry="2" fill="#ffffff"/><circle cx="30" cy="27" r="1.2" fill="#f2c02a"/>'
    out += innen
    out += '<path d="M6 30 L58 30 C58 33 57.6 35 57 37 L7 37 C6.4 35 6 33 6 30Z" fill="#ffffff"/>'
    return out


@icon('pasta', 'Nudelgericht')
def _():
    out = TELLER
    nudeln = ''.join(line(f"M{x} 40 Q{x + 6} {30 + k % 3} {x + 12} 38 T{x + 22} 34", '#f6d46a', 2.2) for k, x in enumerate(range(12, 34, 4)))
    out += clip_in(ellipse(32, 36, 20, 13.5), nudeln + ''.join(line(f"M14 {y} Q24 {y - 6} 34 {y} T52 {y}", '#f0c850', 2.2) for y in (30, 36, 42)))
    out += two(path("M22 30 C26 24 38 24 42 30 C44 36 36 38 32 38 C26 38 20 36 22 30Z"), '#d8402e', '#b82a20', 2, 2)
    out += blatt(36, 28, 7, 3.4, 40, '#4f9a3a', '#387a2a')
    return out


@icon('auflauf', 'Auflauf')
def _():
    out = '<rect x="4" y="30" width="56" height="24" rx="8" fill="#5a8ac0"/><rect x="4" y="30" width="56" height="12" rx="6" fill="#6e9ed0"/>'
    out += line("M4 36 L0 36", '#5a8ac0', 4) + line("M60 36 L64 36", '#5a8ac0', 4)
    out += '<rect x="8" y="26" width="48" height="12" rx="5" fill="#e8a43a"/>'
    for x, y in [(14, 30), (22, 28), (32, 31), (42, 28), (50, 31), (27, 33), (46, 34)]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="3.4" ry="2" fill="#c47a1a"/>'
    out += dots([(18, 33), (38, 33)], 1.3, '#5aa83a')
    return out


@icon('pizza', 'Pizza')
def _():
    d = "M32 58 L8 14 C20 8 44 8 56 14Z"
    out = flat(path(d), '#f7c86a')
    out += flat(path("M32 52 L12 16 C22 12 42 12 52 16Z"), '#e8442e')
    out += flat(path("M32 49 L14 18 C24 15 40 15 50 18Z"), '#fbe08a')
    out += flat(path("M8 14 C20 8 44 8 56 14 L54 18 C42 13 22 13 10 18Z"), '#e0a242')
    for x, y in [(26, 24), (38, 22), (32, 34), (24, 30)]:
        out += f'<circle cx="{x}" cy="{y}" r="3.4" fill="#c8323a"/>'
    out += blatt(38, 32, 6, 3, 30, '#4f9a3a', '#387a2a')
    return out


@icon('reis', 'Reisgericht')
def _():
    out = line("M44 4 L36 26", '#a87a4a', 2.4) + line("M52 6 L40 26", '#a87a4a', 2.4)
    out += schuessel('#e8553a', '#c8402a', '#f06a4e')
    out += '<path d="M8 40 L56 40" stroke="#f8b860" stroke-width="2.4"/>'
    out += '<path d="M10 30 C12 20 22 15 32 15 C42 15 52 20 54 30Z" fill="#ffffff"/>'
    for x, y in [(18, 26), (24, 21), (31, 19), (38, 20), (45, 24), (22, 28), (29, 25), (36, 25), (42, 28), (32, 29)]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="1.4" fill="#e8e2d6" transform="rotate({(x * 7) % 50 - 25} {x} {y})"/>'
    return out


@icon('curry', 'Curry')
def _():
    out = schuessel('#ffffff', '#e2ddd2', '#f2eee6')
    out += '<ellipse cx="32" cy="30" rx="23" ry="4.6" fill="#f0a030"/>'
    out += dots([(22, 30), (30, 29), (38, 30.5), (44, 29.5)], 2.2, '#e07a1a') + dots([(26, 29.5), (41, 31)], 1.6, '#5aa83a')
    out += f'<path d="{blatt_d(40, 27, 8, 3, 50)}" fill="#4f9a3a"/>' + dampf((26, 38), 22)
    return out


@icon('kuchen', 'Kuchen')
def _():
    out = '<ellipse cx="32" cy="52" rx="26" ry="6" fill="#e6e1d6"/>'
    out += flat(path("M8 30 L40 16 L56 28 L56 48 L8 48Z"), '#e8b86a')
    out += flat(path("M8 30 L56 28 L56 48 L8 48Z"), '#f2d08a') + flat(path("M40 28 L56 28 L56 48 L40 48Z"), '#d8a456')
    out += flat(path("M8 37 L56 37 L56 41 L8 41Z"), '#e84a6a')
    out += flat(path("M8 30 L40 16 L56 28 L56 30 L8 32Z"), '#fbe8d6')
    out += '<circle cx="38" cy="16" r="4.6" fill="#d8283e"/>' + line("M38 12 Q40 6 44 5", '#4f9a3a', 1.6)
    return out


@icon('plaetzchen', 'Plätzchen')
def _():
    out = f'<path d="{stern_d(22, 26, 16, 5, 0.5, 0)}" fill="#e0a456" stroke="#e0a456" stroke-width="3" stroke-linejoin="round"/>'
    out += f'<path d="{stern_d(22, 26, 11, 5, 0.5, 0)}" fill="#f2c47a"/>'
    out += two(circle(42, 42, 14), '#c8823a', '#a8662a', 3, 2.5)
    out += dots([(38, 36), (46, 38), (40, 46), (48, 46), (36, 42)], 1.8, '#5a3420')
    out += dots([(20, 22), (24, 28), (18, 30)], 1.2, '#ffffff')
    return out


@icon('brot', 'Brot')
def _():
    d = "M6 38 C6 26 18 18 32 18 C46 18 58 26 58 38 C58 46 52 50 44 50 L20 50 C12 50 6 46 6 38Z"
    out = two(path(d), '#d8954a', '#b8742e', 4, 3)
    for x in (18, 28, 38, 48):
        out += line(f"M{x - 4} 34 L{x + 3} 26", '#f2c68a', 2.6)
    return out


@icon('pfannkuchen', 'Pfannkuchen')
def _():
    out = '<ellipse cx="32" cy="52" rx="28" ry="7" fill="#e6e1d6"/>'
    for y in (46, 39, 32):
        out += f'<ellipse cx="32" cy="{y}" rx="24" ry="7" fill="#c8823a"/><ellipse cx="32" cy="{y - 2}" rx="24" ry="6.5" fill="#f2c47a"/>'
    out += '<path d="M14 30 C20 26 44 26 50 30 C48 34 46 36 44 42 C42 36 36 34 30 35 C24 36 20 34 18 36 C17 34 15 32 14 30Z" fill="#a85a1a"/>'
    out += '<rect x="26" y="22" width="12" height="7" rx="1.5" fill="#fff3a8"/><rect x="32" y="22" width="6" height="7" fill="#f2dc72"/>'
    return out


@icon('knoedel', 'Knödel')
def _():
    out = TELLER
    out += '<path d="M12 40 C20 48 44 48 52 40 C46 44 18 44 12 40Z" fill="#a85a2a"/>'
    out += '<ellipse cx="32" cy="40" rx="20" ry="6" fill="#b8682e"/>'
    out += two(circle(23, 32, 9), '#f4ead2', '#dccca8', 2.5, 2) + two(circle(41, 32, 9), '#f4ead2', '#dccca8', 2.5, 2)
    out += dots([(20, 29), (25, 34), (39, 29), (44, 34)], 1, '#5aa83a')
    return out


@icon('quiche', 'Quiche & Tarte')
def _():
    out = '<ellipse cx="32" cy="42" rx="28" ry="14" fill="#c8823a"/>'
    out += wellen_rand()
    out += '<ellipse cx="32" cy="38" rx="23" ry="10.5" fill="#f6d46a"/>'
    out += dots([(24, 36), (36, 34), (40, 40), (28, 41)], 2.2, '#4f9a3a') + dots([(32, 37), (20, 40), (44, 36)], 2, '#e8553a')
    return out


def wellen_rand():
    return f'<path d="{wellenkreis_d(32, 38, 26, 16, 1.2)}" fill="#e0a456" transform="translate(0 0) scale(1 0.52) translate(0 35)"/>'


@icon('burger', 'Burger')
def _():
    out = '<path d="M8 28 C8 14 20 8 32 8 C44 8 56 14 56 28Z" fill="#e0943a"/><path d="M8 28 C8 22 12 18 16 16 C14 20 14 24 16 28Z" fill="#f2b05a"/>'
    out += dots([(22, 16), (32, 13), (42, 17), (28, 21), (38, 22)], 1.2, '#fbe8c0')
    out += '<path d="M6 30 Q12 26 18 31 T30 31 T42 31 T58 30 L58 33 L6 33Z" fill="#6ab84a"/>'
    out += '<rect x="7" y="33" width="50" height="5" rx="2" fill="#e8402e"/>'
    out += '<path d="M8 38 L56 38 L50 44 L14 44Z" fill="#fbc531"/>'
    out += '<rect x="6" y="40" width="52" height="8" rx="4" fill="#7a4428"/>'
    out += '<path d="M8 49 L56 49 C56 54 50 57 44 57 L20 57 C14 57 8 54 8 49Z" fill="#e0943a"/>'
    return out


@icon('fleischgericht', 'Fleischgericht')
def _():
    out = TELLER
    d = "M14 36 C12 28 22 24 32 26 C40 24 50 28 48 36 C46 44 34 46 26 44 C18 44 15 40 14 36Z"
    out += two(path(d), '#d88a3a', '#b86a28', 2.5, 2)
    out += dots([(22, 32), (30, 30), (38, 31), (26, 38), (36, 38), (42, 35)], 1.2, '#f2b86a')
    out += '<circle cx="46" cy="28" r="6" fill="#f8e04a"/><circle cx="46" cy="28" r="4.6" fill="#fff3a0"/>' + line("M46 23.4 L46 32.6", '#f8e04a', 1) + line("M41.4 28 L50.6 28", '#f8e04a', 1)
    return out


@icon('fischgericht', 'Fischgericht')
def _():
    out = TELLER
    d = "M12 36 C14 28 30 26 44 30 C48 32 50 36 48 40 C36 44 20 44 12 36Z"
    out += two(path(d), '#f8f0e4', '#e2d4bc', 2, 2)
    out += clip_in(path(d), ''.join(line(f"M{x} 26 Q{x - 3} 34 {x} 44", '#e8dcc6', 1.4) for x in (20, 28, 36, 44)))
    out += '<path d="M42 24 L50 22 L52 30Z" fill="#f8e04a"/><circle cx="48" cy="40" r="2.6" fill="#4f9a3a"/><circle cx="16" cy="42" r="2.4" fill="#4f9a3a"/>'
    return out


@icon('muesli', 'Müsli & Porridge')
def _():
    out = schuessel('#f2d8a8', '#dcbc84', '#fbf6ea')
    out += '<ellipse cx="32" cy="30" rx="23" ry="4.8" fill="#ffffff"/>'
    for x, y, f_ in [(18, 29, '#d8a45a'), (24, 27, '#e8b86a'), (31, 28, '#c89040'), (38, 27, '#e8b86a'), (45, 29, '#d8a45a'), (28, 31, '#f0c87a'), (36, 31, '#d8a45a')]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="3.6" ry="2.2" fill="{f_}"/>'
    out += '<circle cx="24" cy="25" r="3.4" fill="#d8283e"/><circle cx="34" cy="24" r="3" fill="#4a64c0"/><circle cx="40" cy="26" r="3.2" fill="#4a64c0"/>'
    out += '<circle cx="23" cy="24" r="1" fill="#ff8a9a"/>'
    return out


@icon('dessert', 'Dessert')
def _():
    out = '<path d="M16 14 L48 14 L44 50 L20 50Z" fill="#eaf2f6"/>'
    out += '<path d="M18 36 L46 36 L44 50 L20 50Z" fill="#7a3a2a"/><path d="M17 26 L47 26 L46 36 L18 36Z" fill="#f6e6c8"/><path d="M16.4 20 L47.6 20 L47 26 L17 26Z" fill="#e84a6a"/>'
    out += '<path d="M16 14 L48 14 L47.6 20 L16.4 20Z" fill="#ffffff"/>'
    out += '<rect x="22" y="50" width="20" height="4" fill="#dfe8ee"/><rect x="18" y="54" width="28" height="4" rx="2" fill="#cfdae2"/>'
    out += '<circle cx="34" cy="10" r="4.4" fill="#d8283e"/>' + licht("M21 18 L22 46", '#ffffff', 2, 0.6)
    return out


@icon('aufstrich', 'Aufstrich & Dip')
def _():
    out = '<path d="M36 40 L60 22 L62 26 L40 46Z" fill="#e8b86a"/>'
    out += two(path("M6 34 L46 34 C46 46 38 54 26 54 C14 54 6 46 6 34Z"), '#c86a3a', '#a8502a', 4, 0)
    out += '<ellipse cx="26" cy="34" rx="20" ry="5" fill="#a8502a"/><ellipse cx="26" cy="33.5" rx="18" ry="4" fill="#f0d8a0"/>'
    out += '<path d="M14 33 Q20 28 26 32 Q32 27 38 33" fill="#f0d8a0"/>' + dots([(22, 32), (30, 33)], 1.2, '#c8823a')
    out += f'<path d="{blatt_d(32, 31, 7, 3, 60)}" fill="#4f9a3a"/>'
    return out


@icon('pfanne', 'Pfannengericht')
def _():
    out = line("M48 36 L62 28", '#3a3f46', 5)
    out += '<ellipse cx="28" cy="40" rx="24" ry="12" fill="#3a3f46"/><ellipse cx="28" cy="37" rx="24" ry="11" fill="#555c66"/><ellipse cx="28" cy="37" rx="20" ry="8.4" fill="#2e3238"/>'
    for x, y, fc in [(18, 36, '#f8872a'), (24, 33, '#5aa83a'), (32, 34, '#e8402e'), (38, 37, '#f8d04a'), (28, 39, '#5aa83a'), (20, 40, '#e8402e'), (34, 41, '#f8872a')]:
        out += f'<rect x="{x - 3}" y="{y - 2.4}" width="6" height="4.8" rx="1.6" fill="{fc}"/>'
    return out


@icon('glas', 'Getränk')
def _():
    out = two(path("M16 14 L48 14 L44 56 L20 56Z"), '#f2f6f8', '#dce6ec', 3, 0)
    out += '<path d="M17.6 26 L46.4 26 L44 54 L20 54Z" fill="#f28a3a"/><path d="M38 26 L46.4 26 L44 54 L36.4 54Z" fill="#e06a1e"/>'
    out += line("M36 4 L30 40", '#e84a6a', 2.6) + '<circle cx="46" cy="16" r="6" fill="#f8d04a"/><circle cx="46" cy="16" r="4.4" fill="#fff0a0"/>'
    return out


@icon('glas_vorrat', 'Marmelade & Eingemachtes')
def _():
    out = '<rect x="16" y="10" width="32" height="10" rx="2.5" fill="#d8283e"/>' + dots([(22, 14), (30, 16), (38, 13), (43, 16)], 1.4, '#ffffff')
    out += two(path("M14 20 L50 20 C52 20 54 24 54 28 L54 52 C54 56 50 58 46 58 L18 58 C14 58 10 56 10 52 L10 28 C10 24 12 20 14 20Z"), '#e8f0f4', '#d0dce4', 3, 0)
    out += '<path d="M12 28 L52 28 L52 52 C52 55 49 56 46 56 L18 56 C15 56 12 55 12 52Z" fill="#c8324a"/><path d="M40 28 L52 28 L52 52 C52 55 49 56 46 56 L40 56Z" fill="#a8243a"/>'
    out += '<rect x="18" y="36" width="28" height="12" rx="2" fill="#fbf4e4"/>'
    return out


@icon('beilage', 'Beilage')
def _():
    out = TELLER
    for x, y in [(22, 32), (32, 30), (42, 33), (27, 39), (38, 40)]:
        out += two(ellipse(x, y, 6.5, 5), '#f0c870', '#d4a650', 1.8, 1.4)
    out += dots([(26, 33), (36, 34), (31, 41)], 1, '#5aa83a')
    return out
