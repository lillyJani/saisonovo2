# Nährwerte für die Rezepte

`naehrwerte.json` im App-Ordner enthält rund 120 Grundzutaten mit Nährwerten je 100 g:
Kalorien, Eiweiß, Kohlenhydrate, Zucker, Fett, Ballaststoffe und Salz. Dazu kommen Suchmuster auf
Deutsch und Englisch sowie Gewichte für Stück, Esslöffel und Tasse.

Die App rechnet daraus live die **Nährwerte pro Portion** jedes Rezepts aus:

- Sie zeigt die Werte nur, wenn mindestens drei Viertel der Zutaten mit Mengenangabe erkannt
  wurden. Unbekannte Zutaten dürfen höchstens 15 % des Gewichts ausmachen.
- Seiten mit mehreren Rezeptvarianten und unplausible Werte (unter 30 oder über 1500 kcal pro
  Portion) blendet sie aus.
- Fett zum Ausbacken oder Frittieren zählt nur zu 15 %.
- Fehlt die Portionsangabe, schätzt sie die Portionen aus den Kalorien und zeigt dann „≈“ an.

Darauf beruhen die Kategorien **High Protein**, **Low Carb**, **Kalorienarm**,
**Ballaststoffreich** und **Fettarm**. Die Grenzwerte stehen in `features.js` (`KB_KATEGORIEN`).

## Datenquelle

Ciqual – Table de composition nutritionnelle des aliments, ANSES (Stand 03.11.2025),
<https://ciqual.anses.fr>, Lizenz: Licence Ouverte / Open Licence 2.0 (Etalab). Die Quelle ist in
`naehrwerte.json` (`_quelle`) und in der App bei jedem Rezept genannt.

## Neu erzeugen

```bash
python3 tools/naehrwerte/build.py tools/naehrwerte/ciqual.json
```

`map.py` enthält die Zuordnung Zutat → Ciqual-Lebensmittel und die Stückgewichte. Neue Zutaten
dort ergänzen, dann neu erzeugen.
