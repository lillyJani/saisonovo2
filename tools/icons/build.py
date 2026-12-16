# Erzeugt produkt-icons.svg (eigene, flache Obst- und Gemüse-Symbole, 64 × 64).
#   python3 build.py            → schreibt ../../produkt-icons.svg
#   python3 vorschau.py out.png → Übersicht aller Symbole als Bild
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import basis
from obst import I as OBST
from gemuese import I as GEMUESE
from kraeuter import I as KRAEUTER
import tier, gerichte

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, '..', '..', 'produkt-icons.svg')

TITEL = dict(x.split('=', 1) for x in open(os.path.join(HIER, 'titel.txt'), encoding='utf-8').read().strip().split('\n'))


def alle(streng=True):
    basis.reset()
    out = []
    alle_fn = {**OBST, **GEMUESE, **KRAEUTER}
    for k, titel in TITEL.items():
        if k not in alle_fn:
            if not streng:
                continue
            raise SystemExit(f'Symbol fehlt: {k}')
        out.append((k, (titel, alle_fn[k]())))
    # Milchprodukte, Fleisch & Fisch („t-“) und Gerichte („g-“)
    for praefix, modul in (('t-', tier), ('g-', gerichte)):
        for k, fn in modul.I.items():
            out.append((praefix + k, (modul.TITEL[k], fn())))
    return out


def main():
    teile = ['<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true">']
    for k, (titel, inhalt) in alle():
        teile.append(f'<symbol id="pi-{k}" viewBox="0 0 64 64"><title>{titel.replace('&', '&amp;')}</title>{inhalt}</symbol>')
    teile.append('</svg>\n')
    open(ZIEL, 'w', encoding='utf-8').write(''.join(teile))
    print(f'{len(teile) - 2} Symbole → {os.path.relpath(ZIEL)} ({os.path.getsize(ZIEL) // 1024} KB)')


if __name__ == '__main__':
    main()
