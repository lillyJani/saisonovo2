# Rendert eine Übersicht aller Symbole als PNG (für die Durchsicht).
import sys, cairosvg, io, re
sys.path.insert(0, __import__('os').path.dirname(__file__))
from build import alle

def main(ziel='/tmp/icons-vorschau.png', nur=None, spalten=10, groesse=96, bg='#fffdf8'):
    items = [(k, v) for k, v in alle(streng=False) if not nur or k in nur]
    zeilen = (len(items) + spalten - 1) // spalten
    w, h = spalten * (groesse + 20), zeilen * (groesse + 36)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="{bg}"/>']
    for i, (k, (titel, inhalt)) in enumerate(items):
        x, y = (i % spalten) * (groesse + 20) + 10, (i // spalten) * (groesse + 36) + 8
        inhalt = re.sub(r'id="(k\d+)"', lambda m: f'id="{k}-{m.group(1)}"', inhalt)
        inhalt = re.sub(r'url\(#(k\d+)\)', lambda m: f'url(#{k}-{m.group(1)})', inhalt)
        parts.append(f'<svg x="{x}" y="{y}" width="{groesse}" height="{groesse}" viewBox="0 0 64 64">{inhalt}</svg>')
        parts.append(f'<text x="{x + groesse / 2}" y="{y + groesse + 18}" font-family="sans-serif" font-size="12" text-anchor="middle" fill="#333">{titel[:16].replace('&', '&amp;')}</text>')
    parts.append('</svg>')
    cairosvg.svg2png(bytestring=''.join(parts).encode(), write_to=ziel)

if __name__ == '__main__':
    main(*sys.argv[1:2])
