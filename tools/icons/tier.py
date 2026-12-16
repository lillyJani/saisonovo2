# Symbole für Milchprodukte, Eier, Fleisch, Wurst und Fisch (id-Präfix „t-“ im Sprite)
from basis import *

I = {}
TITEL = {}


def icon(id_, titel):
    def deko(fn):
        I[id_] = fn
        TITEL[id_] = titel
        return fn
    return deko


# ── Käse & Milchprodukte ────────────────────────────────────────────────────
@icon('kaese', 'Käse')
def _():
    oben = "M8 30 L40 14 L56 30Z"
    vorne = "M8 30 L56 30 L56 50 L8 50Z"
    out = flat(path(oben), '#ffe066') + flat(path("M40 14 L56 30 L48 30Z"), '#f7cf3a')
    out += flat(path(vorne), '#fbc531') + flat(path("M44 30 L56 30 L56 50 L44 50Z"), '#e8a91a')
    for x, y, r in [(16, 38, 3.4), (28, 44, 2.6), (34, 35, 3.8), (48, 41, 3), (22, 46, 1.8)]:
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e2a012"/>'
    for x, y, rx, ry in [(30, 25, 3.2, 1.6), (44, 26, 2.4, 1.2)]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f2c02a"/>'
    return out


@icon('mozzarella', 'Mozzarella')
def _():
    out = '<ellipse cx="32" cy="50" rx="24" ry="6" fill="#e4dccb"/>'
    out += two(circle(24, 36, 13), '#fbf8f0', '#e2dccb', 3, 3) + two(circle(42, 40, 11), '#fbf8f0', '#e2dccb', 3, 3)
    out += blatt(40, 28, 13, 6, 40, '#4f9a3a', '#387a2a') + blatt(40, 28, 11, 5, -20, '#5fa83f', '#438a2c')
    return out


@icon('feta', 'Feta')
def _():
    out = flat(path("M10 26 L26 16 L54 22 L38 32Z"), '#ffffff') + flat(path("M10 26 L38 32 L38 52 L10 46Z"), '#f2efe6') + flat(path("M38 32 L54 22 L54 42 L38 52Z"), '#dcd6c6')
    out += dots([(18, 34), (26, 40), (20, 42), (30, 36), (44, 36), (48, 30)], 1.3, '#d0c8b4')
    return out


@icon('butter', 'Butter')
def _():
    out = '<ellipse cx="32" cy="48" rx="26" ry="8" fill="#d9e6ef"/><ellipse cx="32" cy="46" rx="26" ry="8" fill="#eef4f8"/>'
    out += flat(path("M12 34 L28 26 L52 32 L36 40Z"), '#fff3a8') + flat(path("M12 34 L36 40 L36 48 L12 42Z"), '#ffe680') + flat(path("M36 40 L52 32 L52 40 L36 48Z"), '#f2cf52')
    out += line("M20 33 L42 38", '#f6dc6a', 1.4)
    return out


@icon('milch', 'Milch')
def _():
    out = flat(path("M18 22 L32 14 L46 22Z"), '#e3edf6')
    out += flat(path("M32 14 L46 22 L46 30Z"), '#c8d8e6')
    out += two(path("M18 22 L46 22 L46 58 L18 58Z"), '#ffffff', '#dfe8f0', 5, 0)
    out += '<rect x="28" y="6" width="8" height="8" rx="1.5" fill="#3a86c8"/>'
    out += flat(path("M18 36 L46 36 L46 50 L18 50Z"), '#3a86c8') + flat(path("M18 36 C24 40 30 32 36 38 C40 42 44 38 46 36 L46 40 L18 40Z"), '#5aa0da')
    out += '<path d="M24 44 h12" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'
    return out


@icon('sahne', 'Sahne')
def _():
    out = two(path("M16 34 L48 34 L44 58 L20 58Z"), '#5aa0da', '#3a86c8', 4, 0)
    out += '<rect x="20" y="42" width="24" height="7" fill="#ffffff"/>'
    for x, y, r in [(22, 32, 8), (42, 32, 8), (32, 30, 10), (30, 21, 7), (34, 13, 4)]:
        out += two(circle(x, y, r), '#ffffff', '#e4ecf2', 2, 1.5)
    return out


@icon('joghurt', 'Joghurt')
def _():
    out = two(path("M14 24 L50 24 L45 56 L19 56Z"), '#ffffff', '#e4ecf2', 4, 0)
    out += flat(path("M15.5 34 L48.5 34 L46.8 45 L17.2 45Z"), '#e85a7a')
    out += '<circle cx="32" cy="39.5" r="3.4" fill="#ffffff"/><circle cx="25" cy="39.5" r="2" fill="#ffffff"/><circle cx="39" cy="39.5" r="2" fill="#ffffff"/>'
    out += '<ellipse cx="32" cy="24" rx="19" ry="5" fill="#d8e2ea"/><ellipse cx="32" cy="23" rx="17" ry="4" fill="#f6f8fa"/>'
    out += line("M40 22 L50 6", '#b8c4cc', 3.5)
    return out


@icon('quark', 'Quark')
def _():
    out = two(path("M10 28 L54 28 L50 52 Q32 56 14 52Z"), '#7ab8e2', '#5a9ccc', 4, 0)
    out += '<ellipse cx="32" cy="28" rx="22" ry="7" fill="#5a9ccc"/><ellipse cx="32" cy="27" rx="20" ry="5.5" fill="#fbf8f0"/>'
    out += '<path d="M20 27 Q26 20 32 25 Q38 19 44 26" fill="#fbf8f0"/>'
    out += '<rect x="22" y="38" width="20" height="6" rx="1.5" fill="#ffffff"/>'
    return out


@icon('ei', 'Eier')
def _():
    out = two(ellipse(24, 36, 13, 17, -10), '#e8b884', '#cc9862', 3, 3)
    out += two(ellipse(42, 40, 12, 15.5, 12), '#f8efe0', '#e2d4bc', 3, 3)
    out += '<ellipse cx="19" cy="29" rx="2.4" ry="4" fill="#f4d4ac" transform="rotate(-10 19 29)"/>'
    return out


# ── Fleisch & Wurst ─────────────────────────────────────────────────────────
@icon('haehnchen', 'Hähnchen')
def _():
    out = line("M40 40 L52 52", '#f4ead8', 6) + '<circle cx="54" cy="50" r="4" fill="#f4ead8"/><circle cx="50" cy="54" r="4" fill="#f4ead8"/>'
    d = "M14 22 C10 32 16 44 28 46 C34 47 40 44 42 40 C44 36 42 30 38 24 C32 14 18 12 14 22Z"
    out += two(path(d), '#d98a3a', '#b8682a', 3, 3)
    out += licht("M18 24 Q20 19 26 18", '#f6c48a', 2.6, 1)
    return out


@icon('pute', 'Pute')
def _():
    out = '<ellipse cx="32" cy="50" rx="27" ry="7" fill="#e2e8ec"/>'
    d = "M10 40 C8 28 20 18 34 18 C46 18 56 26 56 36 C56 44 48 48 34 48 C20 48 11 46 10 40Z"
    out += two(path(d), '#d98a3a', '#b8682a', 3, 3)
    for x, s in [(16, -1), (50, 1)]:
        out += line(f"M{x} 26 L{x + s * 6} 16", '#c87a32', 5) + f'<circle cx="{x + s * 7}" cy="14" r="3.2" fill="#f4ead8"/>'
    out += licht("M20 28 Q26 22 34 22", '#f6c48a', 2.6, 1)
    return out


@icon('rind', 'Rindfleisch')
def _():
    d = "M10 30 C10 20 22 14 34 16 C46 18 56 24 54 36 C52 46 42 52 30 50 C18 48 10 42 10 30Z"
    out = flat(path(d), '#f6efe6')
    inner = "M14 30 C14 22 24 18 34 20 C44 22 51 27 50 36 C49 44 40 47 30 46 C20 45 14 40 14 30Z"
    out += two(path(inner), '#d6404a', '#b02a36', 3, 2)
    out += clip_in(path(inner), line("M20 28 Q28 32 26 40", '#f2a8a8', 1.6) + line("M36 26 Q40 34 44 36", '#f2a8a8', 1.4) + line("M30 38 L38 42", '#f2a8a8', 1.2))
    return out


@icon('schwein', 'Schweinefleisch')
def _():
    d = "M14 26 C18 16 34 14 44 20 C54 26 54 40 46 46 C38 52 24 52 16 46 C8 40 10 32 14 26Z"
    out = flat(path(d), '#fbf2ea')
    inner = "M18 28 C21 20 33 18 42 23 C50 28 50 39 44 43 C37 48 26 48 19 43 C13 39 15 33 18 28Z"
    out += two(path(inner), '#f2a2a0', '#de8482', 3, 2)
    out += line("M14 36 L4 40", '#f4ead8', 5) + '<circle cx="4" cy="40" r="3.4" fill="#f4ead8"/>'
    return out


@icon('lamm', 'Lamm')
def _():
    out = ''
    for x, rot in [(22, -10), (40, 10)]:
        out += g(line(f"M{x} 32 L{x} 8", '#f4ead8', 5) + f'<circle cx="{x}" cy="8" r="3" fill="#f4ead8"/>'
                 + two(path(f"M{x - 11} 40 C{x - 12} 30 {x - 4} 26 {x} 28 C{x + 4} 26 {x + 12} 30 {x + 11} 40 C{x + 10} 50 {x - 10} 50 {x - 11} 40Z"), '#c8504e', '#a8383a', 2.5, 2.5)
                 + f'<path d="M{x - 11} 40 C{x - 10} 50 {x + 10} 50 {x + 11} 40 C{x + 8} 46 {x - 8} 46 {x - 11} 40Z" fill="#f6efe6"/>', rot=rot, cx=x, cy=40)
    return out


@icon('hackfleisch', 'Hackfleisch')
def _():
    out = '<rect x="6" y="40" width="52" height="14" rx="4" fill="#f2f2f2"/><rect x="6" y="46" width="52" height="8" rx="4" fill="#dedede"/>'
    pos = [(16, 38), (24, 34), (32, 32), (40, 34), (48, 38), (20, 42), (28, 40), (36, 40), (44, 42), (30, 26), (38, 28), (24, 28)]
    for x, y in pos:
        out += two(circle(x, y, 6), '#e0646a', '#c04a52', 1.5, 1.4)
    out += dots([(15, 36), (27, 31), (36, 29), (45, 38), (31, 40), (25, 26)], 1, '#f6c0c0')
    return out


@icon('schinken', 'Schinken')
def _():
    out = ''
    for dx, dy in [(6, 6), (0, 0)]:
        d = f"M{12 + dx} {28 + dy} C{12 + dx} {16 + dy} {26 + dx} {10 + dy} {38 + dx} {14 + dy} C{50 + dx} {18 + dy} {52 + dx} {32 + dy} {44 + dx} {40 + dy} C{36 + dx} {48 + dy} {16 + dx} {44 + dy} {12 + dx} {28 + dy}Z"
        out += flat(path(d), '#fbefe6')
        inner = f"M{15 + dx} {28 + dy} C{15 + dx} {19 + dy} {26 + dx} {14 + dy} {37 + dx} {17 + dy} C{47 + dx} {21 + dy} {48 + dx} {32 + dy} {42 + dx} {37 + dy} C{35 + dx} {44 + dy} {19 + dx} {41 + dy} {15 + dx} {28 + dy}Z"
        out += two(path(inner), '#f08a96', '#d86a7a', 2.5, 2)
    out += line("M24 26 Q32 22 40 28", '#f8b8c0', 1.6)
    return out


@icon('speck', 'Speck')
def _():
    out = ''
    for y, rot in [(22, -8), (36, -8)]:
        d = f"M8 {y} Q16 {y - 6} 24 {y} T40 {y} T56 {y} L56 {y + 10} Q48 {y + 4} 40 {y + 10} T24 {y + 10} T8 {y + 10}Z"
        out += g(flat(path(d), '#c8505a') + line(f"M8 {y + 4} Q16 {y - 2} 24 {y + 4} T40 {y + 4} T56 {y + 4}", '#f8dcd0', 2.4)
                 + line(f"M8 {y + 7.5} Q16 {y + 1.5} 24 {y + 7.5} T40 {y + 7.5} T56 {y + 7.5}", '#a8343e', 1.4), rot=rot, cx=32, cy=y)
    return out


@icon('wurst', 'Wurst')
def _():
    out = ''
    for y, rot, hell, dunkel in [(28, -18, '#d4664a', '#b04a32'), (42, -18, '#c8563e', '#a43e2a')]:
        d = f"M10 {y} C10 {y - 6} 16 {y - 7} 22 {y - 7} L44 {y - 7} C50 {y - 7} 54 {y - 6} 54 {y} C54 {y + 6} 50 {y + 7} 44 {y + 7} L22 {y + 7} C16 {y + 7} 10 {y + 6} 10 {y}Z"
        out += g(two(path(d), hell, dunkel, 0, 2.5) + licht(f"M20 {y - 3} L42 {y - 3}", '#f6b8a0', 2, 0.9)
                 + line(f"M10 {y} L6 {y - 1}", '#8a3a2a', 2) + line(f"M54 {y} L58 {y + 1}", '#8a3a2a', 2), rot=rot, cx=32, cy=36)
    out += '<circle cx="46" cy="50" r="10" fill="#b8323e"/><circle cx="46" cy="50" r="8.4" fill="#e05a62"/>'
    out += dots([(42, 47), (48, 46), (50, 52), (44, 53), (46, 50)], 1.2, '#fbe0d8')
    return out


# ── Fisch ───────────────────────────────────────────────────────────────────
@icon('fisch', 'Fisch')
def _():
    d = "M8 32 C16 20 32 18 42 26 L54 18 L52 32 L54 46 L42 38 C32 46 16 44 8 32Z"
    out = two(path(d), '#7aa6c8', '#5a86a8', 0, 3)
    out += clip_in(path(d), '<path d="M0 34 C16 40 30 40 44 34 L64 34 L64 64 L0 64Z" fill="#d8e6f0"/>')
    out += '<circle cx="17" cy="29" r="2.6" fill="#ffffff"/><circle cx="17" cy="29" r="1.3" fill="#1a2a3a"/>'
    out += line("M24 24 Q27 32 24 40", '#4a7a9a', 1.6)
    return out


@icon('lachs', 'Lachs')
def _():
    d = "M8 26 C16 18 40 16 56 24 C58 30 56 40 52 44 C36 48 18 46 8 40 C6 36 6 30 8 26Z"
    out = flat(path(d), '#f9905a')
    out += clip_in(path(d), '<path d="M0 40 C20 44 40 44 64 38 L64 64 L0 64Z" fill="#9aa4aa"/>' + ''.join(line(f"M{x} 18 Q{x - 4} 32 {x} 44", '#fcc8a8', 1.8) for x in (18, 28, 38, 48)))
    return out


@icon('thunfisch', 'Thunfisch')
def _():
    out = '<ellipse cx="32" cy="50" rx="22" ry="7" fill="#9aa8b2"/><rect x="10" y="26" width="44" height="24" fill="#c4ced6"/>'
    out += '<rect x="10" y="30" width="44" height="16" fill="#3a7ac0"/><rect x="38" y="30" width="16" height="16" fill="#2e66a6"/>'
    out += '<ellipse cx="32" cy="26" rx="22" ry="7" fill="#dfe6ec"/><ellipse cx="32" cy="26" rx="18" ry="5" fill="#c4ced6"/>'
    out += '<path d="M18 38 C22 33 30 33 34 38 L40 34 L39 38 L40 42 L34 38 C30 43 22 43 18 38Z" fill="#ffffff"/>'
    return out


@icon('garnelen', 'Garnelen')
def _():
    out = ''
    segs = [(40, 18, 9), (46, 28, 8.5), (44, 39, 8), (36, 46, 7), (26, 48, 6), (18, 44, 5)]
    for x, y, r in segs:
        out += two(circle(x, y, r), '#f7845a', '#e0603a', 1.6, 1.4)
    for x, y, r in segs[:-1]:
        out += f'<path d="M{x - r * 0.8} {y + r * 0.3} Q{x} {y - r * 0.4} {x + r * 0.8} {y + r * 0.3}" fill="none" stroke="#fbb898" stroke-width="1.3"/>'
    out += '<path d="M18 44 L8 38 L10 48 L6 54 L16 50Z" fill="#e0603a"/>'
    out += '<circle cx="38" cy="15" r="1.6" fill="#2a1a1a"/>' + line("M36 12 Q24 4 12 10", '#e0603a', 1.3) + line("M38 11 Q30 2 18 4", '#e0603a', 1.3)
    return out
