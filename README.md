# Nachhaltige Ernährungs-App

Mobile Web-App für nachhaltiges Einkaufen und Kochen — mit Saisonkalender, Barcode-Scanner, Challenges und persönlichem Score. Kein Build-Tool, kein Framework, läuft komplett im Browser.

---

## App öffnen

Die App läuft direkt im Browser, kein Download nötig:

👉 **[lillyjani.github.io/saisonovo](https://lillyjani.github.io/saisonovo2/)**

### Als App zum Homescreen hinzufügen

Im besten Fall sollte gleich eine Meldung kommen die anfragt die App zu installieren wenn es im Browser geöffnet wird.

**iPhone / iPad (Safari):**
1. Den Link oben in Safari öffnen
2. Auf das Teilen-Symbol tippen (Quadrat mit Pfeil nach oben, in der unteren Menüleiste)
3. Im Menü nach unten scrollen und **„Zum Home-Bildschirm"** auswählen
4. Namen bestätigen und oben rechts auf **„Hinzufügen"** tippen

**Android (Chrome):**
1. Den Link oben in Chrome öffnen
2. Oben rechts auf die drei Punkte (⋮) tippen
3. **„App installieren"** bzw. **„Installieren und Verküpfen"** auswählen
4. Bestätigen

Die App erscheint danach als eigenes Icon auf dem Homescreen (Saisonovo-Logo, siehe `manifest.json`/`apple-touch-icon.png`) und öffnet sich beim Antippen wie eine normale App, ohne Adressleiste des Browsers.

---

## Projektstruktur

```
saisonovo/
├── index.html             ← App-Shell (Navigation, Tab-Container)
├── style.css              ← Gesamtes Styling (CSS Custom Properties, Hell-/Dunkelmodus)
├── app.js                 ← Gesamte App-Logik
├── logo_ohne_schrift.svg  ← App-Logo (u. a. im Onboarding)
├── manifest.json          ← PWA-Manifest (Homescreen-Name, Icons, Standalone-Modus)
├── apple-touch-icon.png   ← Homescreen-Icon für iOS (180×180, aus dem Logo generiert)
├── icon-192.png           ← Homescreen-Icon für Android/Chrome (192×192)
├── icon-512.png           ← Homescreen-Icon für Android/Chrome (512×512)
├── favicon-32.png         ← Browser-Tab-Icon (32×32)
├── Jost/                  ← Selbst gehostete Sans-Serif-Schrift (UI-Text)
├── Playfair_Display/      ← Selbst gehostete Serif-Schrift (große Überschriften)
├── tabs/
│   ├── home.html          ← Food-Profil, Challenges, Mythos-Karten
│   ├── list.html          ← Einkaufsliste
│   ├── scan.html          ← Barcode- und PLU-Scanner
│   ├── season.html        ← „Saisonküche": Saisonkalender + Kochbuch (Umschalter)
│   ├── profile.html       ← Profil (Name, Avatar, Level, Level-Details, Abzeichen-Verzeichnis, Wirkung)
│   └── onboarding.html    ← 4-Schritte-Onboarding
├── features.js            ← Kochbuch, Punkte/Level/Serien/Abzeichen, Wirkung (Erweiterung zu app.js)
├── features.css           ← Styling der Erweiterungen
├── rezepte.json           ← 28 saisonale Rezepte für das Kochbuch (mit Gerichtsart für die Kategorien)
├── saisondaten3.json      ← Saisondaten für ~80 Obst- und Gemüsesorten
├── ernaehrung.json        ← CO₂-/Umweltdaten und pflanzliche Alternativen
├── warenkorb.json         ← Referenz-Warenkorb (Ø-Deutschland-Vergleich im Food-Profil)
├── plu-codes.json         ← PLU-Codes für loses Obst & Gemüse
├── server.js              ← Node.js/Express Backend (optional)
└── package.json           ← Backend-Abhängigkeiten
```

---

## Frontend starten

Die Tabs werden per `fetch()` aus dem `tabs/`-Ordner geladen, daher ist ein lokaler Server nötig.

```bash
python3 -m http.server 4173
```

Dann im Browser öffnen:

```
http://127.0.0.1:4173/
```

---

## Features

### Onboarding (4 Schritte)
- Intro-Screen mit Logo und Einstieg
- Name eingeben
- Ernährungsart wählen (Alles, Vegetarisch, Vegan, …)
- Optional eine oder mehrere Start-Challenges wählen (einzeln an-/abwählbar), oder überspringen
- Wer bereits vegan/frutarisch bzw. vegetarisch lebt, startet mit Bonus-Punkten (75 bzw. 50)

### Home
- **Dynamische Begrüßung** je nach Tageszeit (Morgen / Tag / Abend)
- **Food-Profil-Karte** — Ringdiagramm zeigt den Vergleich zum deutschen Durchschnitt (rollierendes 7-Tage-Fenster, „Letzte 7 Tage"); die 4 Kacheln darunter (CO₂, Landnutzung, Wasser, Energie) zeigen die absoluten Wochenwerte, grün/rot je nachdem ob besser/schlechter als Ø Deutschland
- **Tagesheld-Stern** — erscheint nach 5 guten Entscheidungen am Tag, resettet nach 24 Stunden
- **Challenges** — wöchentliche Ziele mit Level-Up-System (Ziel steigt nach jedem Abschluss um 50 %); aktive Challenge wird zuerst angezeigt, beliebig viele gleichzeitig wählbar
- **Mythos vs. Fakten** — wöchentlich wechselnde Themenkarten mit Swipe-Navigation
- Rezeptvorschlag mit echten Zutaten — öffnet ein Zutaten-Sheet (wie beim Rezept-Import) zum Auswählen und direkten Hinzufügen zur Einkaufsliste

### Einkaufsliste
- **Scanner direkt in der Liste**: Scanner-Symbol links neben dem Eingabefeld (wie im Kochbuch „Gespeichert“ neben der Suche). Ein Fenster in der Bildschirmmitte fragt: **Kamera nutzen** oder **Barcode/PLU eingeben**. Der Scanner hat dadurch keinen eigenen Menüpunkt mehr (Menüleiste: Home · Saisonküche · Liste · Profil); von der Scanner-Seite geht es über „‹ Einkaufsliste“ zurück
- Rezept-Import per Link öffnet sich als Fenster in der Bildschirmmitte
- Autocomplete mit Saisonbewertung (🟢 🟡 🔴) direkt beim Tippen
- **Öko-Swaps** — bei nicht-nachhaltigen Produkten werden Alternativen vorgeschlagen
- Artikel-Detailansicht mit Saisonverlauf, Herkunftsländern und CO₂-Vergleich
- Rezept-Import per Link (extrahiert Zutaten automatisch)
- Einkauf abschließen → vergibt Score-Punkte

### Scanner
- **Barcode-Scanner** via ZXing-Bibliothek (Kamerazugriff)
- **PLU-Code** per Kamera-OCR oder manueller Eingabe (5-stellig = Bio)
- Saison-Banner direkt im Ergebnis: 🟢 In Saison / 🟡 Bedingt / 🔴 Nicht in Saison
- Open Food Facts Integration für verpackte Produkte (Eco-Score, Nutri-Score, Herkunft)

### Navigation & Raster *(neu)*
- Fünf Menüpunkte: Home · Saisonküche · **Scannen (Mitte)** · Liste · Profil
- Alle neuen Layouts laufen auf einem **9-Spalten-Raster** (`.g9` + `.span-1` … `.span-9` in `features.css`); die Menüpunkte sitzen auf den Spalten 1 · 3 · 5 · 7 · 9

### Saisonküche *(neu: Saisonkalender + Kochbuch in einem Tab)*
- Oben ein Umschalter **Saisonkalender | Kochbuch**
- Kochbuch, oberste Zeile: **Gespeichert** (links, mit Anzahl) und das **Suchfeld** über die restliche Breite – die Suche filtert direkt die Rezeptliste darunter
- Darunter **drei gleich große Kacheln** (je 3 Rasterspalten, nur Überschrift): **Rezept des Tages** (öffnet das komplette Rezept im Fenster, wechselt täglich, passend zu Saison und Ernährung), **Kategorien** (In Saison, Vegetarisch, Vegan, Laktosefrei, Ohne Gluten, Schnell, Hauptgerichte, Suppen & Eintöpfe, Salate, Frühstück & Snacks, Süßes) und **Rezept importieren** (per Link). Jede Kachel hat einen kleinen **Info-Knopf**, der erklärt, wie sie funktioniert
- Im Overlay kann man von Kategorie → Rezept navigieren und mit „‹ Zurück“ schrittweise zurückgehen; „Gespeichert“ öffnet ebenfalls ein Overlay (Favoriten + per Link importierte Rezepte)
- Unter den Kacheln: alle Rezepte, nach aktueller Saison sortiert
- In der Lebensmittel-Detailansicht des Kalenders werden passende Rezepte angezeigt

### Profil *(neu, Aufbau wie bei Duolingo)*
- **Einstellungen**: nur ein Zahnrad oben rechts; öffnet ein freischwebendes Fenster (Profilbild, Name, Ernährungsart, Dunkelmodus), schließbar über das X oben rechts oder „Speichern“ unten
- Name oben links → großer Avatar (mit Level-Symbol) → „Level X“ → Level-Details (Punkte, Serie, Fortschritt, alle Stufen, zuletzt verdiente Punkte)
- **Abzeichen** als runde Bilder mit Fortschrittsring, darunter Name und wofür es sie gibt. Zugeklappt als horizontal wischbare Reihe (erreichte zuerst), über „Alle Abzeichen anzeigen“ ausklappbar zum kompletten Verzeichnis nach Bereichen (Scannen, Kochen, Einkaufen, Dranbleiben, Monatsabzeichen)
- **Monatsabzeichen**: für jeden Monat ein eigenes Abzeichen (z. B. „November-Held:in“), wenn in diesem Monat 20 nachhaltige Gerichte aus dem Kochbuch gekocht wurden

### Kochbuch
- 28 saisonale Rezepte, sortiert nach dem, was **diesen Monat** in Saison ist — die Saison-Ampel jedes Rezepts wird live aus `saisondaten3.json` berechnet
- Filter: In Saison · Vegan · Vegetarisch · ≤ 30 Min. · Favoriten, plus Suche nach Rezept oder Zutat
- Rezept-Detail mit Portionsrechner, Saison-Ampel pro Zutat, geschätztem CO₂ pro Portion und Schritt-für-Schritt-Anleitung
- „Zutaten auf die Einkaufsliste" (nutzt das bestehende Zutaten-Sheet) und „Gekocht!" (+10 Punkte, +5 Saison-Bonus)
- Per Link importierte Rezepte lassen sich im Kochbuch speichern
- Startseite zeigt wöchentlich wechselnd ein Saisonrezept aus dem Kochbuch

### Punkte & Gamification *(neu)*
- **Level** (Samenkorn → Saisonovo-Legende) auf Basis aller Punkte, mit Fortschrittsbalken
- **Serie**: Tage in Folge aktiv (scannen, kochen, einkaufen, Alternative wählen) mit Bonus nach 3/7/14/30 Tagen
- **15 Abzeichen** mit Fortschrittsanzeige (z. B. Scanner-Profi, Saisonküche, Wochenflamme, Klimaschützer:in)
- Neue Punktequellen: Scans (+2, +3 Bonus bei Saison/Öko-Score A–B, 1× pro Produkt und Tag, max. 30/Tag), Kochen, abgeschlossene Einkäufe (+5, +1 je saisonalem Artikel)
- Zwei neue Challenges: „Scanner-Profi" und „3 Saisonrezepte kochen"
- Leiste auf der Startseite: Level · Serie · gespartes CO₂

### Deine Wirkung – Nachhaltigkeitszahlen *(neu)*
- Gespartes CO₂ und virtuelles Wasser im Vergleich zu einem gleich schweren Ø-Einkauf in Deutschland
- Anschauliche Vergleiche (Autokilometer, Buchen-Tage), Saisonquote, Wirkung gekaufter Alternativen
- Verlauf der letzten 6 Monate und offengelegte Berechnungsmethode mit Quellen
- Im Scanner: Klimabilanz des Produkts (kg CO₂/kg vs. Ø Lebensmittel), Punkte und passende Rezepte direkt im Scan-Ergebnis

### Rezept importieren *(neu)*
- Kachel **Rezept importieren** im Kochbuch (und Knopf in der Einkaufsliste) öffnet ein Fenster mit zwei Wegen: **Link** oder **Text einfügen**
- Seiten werden über den Lesedienst **r.jina.ai** abgerufen (frei nutzbar, ohne Schlüssel; Ersatz: öffentliche CORS-Proxys). Hinweis: Die früher genutzten Proxys (corsproxy.io u. a.) verlangen inzwischen einen API-Schlüssel bzw. antworten nicht mehr. Seiten mit Bot-Schutz (z. B. REWE) lassen sich nicht immer lesen – dann hilft „Text einfügen“
- **Link:** Rezeptseiten (Chefkoch, Blogs u. v. m.) werden über schema.org-Daten komplett ausgelesen: Titel, Bild, Beschreibung, Portionen, Zeit, Zutaten, Zubereitung
- **Instagram:** Öffentliche Beiträge und Reels werden über die Einbettungsseite gelesen; die Beschreibung wird als Rezept ausgewertet (Zutatenliste, nummerierte Schritte, „Zutaten:“/„Zubereitung:“, Portionen, Zeit, Hashtags werden entfernt). Blockiert Instagram das Auslesen, wechselt das Fenster zu „Text einfügen“ und behält den Link als Quelle
- **Text einfügen:** beliebiger Rezepttext (z. B. kopierte Instagram-Beschreibung) wird genauso ausgewertet
- Das Ergebnis erscheint wie jedes Kochbuch-Rezept: Saison-Ampel je Zutat, CO₂ pro Portion, Portionsrechner, Zubereitung, „Gekocht!“-Punkte, Link zur Quelle. Ernährung (vegan/vegetarisch) und Rezeptart werden automatisch erkannt, damit es auch in den Kategorien auftaucht
- **Zutaten auf die Einkaufsliste:** Auswahl per Haken; das Rezept bleibt dabei offen
- **Speichern** legt das Rezept dauerhaft unter **Gespeichert → Importierte Rezepte** ab (`gruenkorb-kochbuch`), entfernen über „Rezept aus dem Kochbuch entfernen“

### Eigene Obst- & Gemüse-Icons *(neu)*
- `produkt-icons.svg`: 119 selbst gezeichnete Icons, eins für jedes Produkt in `saisondaten3.json` (Symbol-ID `pi-<produkt-id>`), einheitlicher flacher Stil mit Schatten und Glanzlicht
- Die Datei wird beim Start einmal geladen und eingefügt; `produktIcon(id)` liefert das Icon, `_getProduktEmoji()` gibt für bekannte Produkte jetzt das Icon statt des Emojis zurück
- Zu sehen in: Saisonkalender, Detailseite (inkl. „Gerade in Saison“), Einkaufsliste, Vorschläge beim Tippen, Scan-Ergebnis und bei Rezeptzutaten
- Lebensmittel ohne eigenes Icon (z. B. Haferflocken, Milchprodukte) behalten ihr Emoji

### Scan-Backend mit Cache & Preisen *(neu, PHP – Details in `api/README.md`)*
- `api/scan.php?ean=…`: prüft die EAN und liest den JSON-Cache (`api/data/products/<ean>.json`). Stammdaten werden nach 30 Tagen, Preise nach 24 Stunden neu geladen
- Quellen: **Open Food Facts v2** für Eco-Score, Nutri-Score, Siegel, Verpackung, Zutaten und Nährwerte, **Open Prices** für Community-Preise. Adapter für **Pepesto REWE**, **Apify REWE** und **Preiszeiger** sind vorbereitet und ohne Schlüssel inaktiv
- Antwort im bisherigen OFF-Format, ergänzt um `prices`, `price_summary`, `sustainability` und `_meta`. Fehlercodes 400, 404, 502 und 504; fällt eine Quelle aus, kommt der Cache-Stand mit dem Hinweis „ältere Daten“
- Speicher und Quellen sind über Schnittstellen austauschbar (`ProductRepository`, `ProductInfoSource`, `PriceSource`). Für SQLite/MySQL genügt eine neue Repository-Klasse
- Die Scan-Karte zeigt die Preisspanne, den Durchschnitt, die letzten Meldungen, Siegel und Verpackung
- Ohne PHP-Backend (GitHub Pages, Live Server) fragt die App Open Food Facts und Open Prices direkt aus dem Browser ab, dann ohne Cache
- Lokal starten: `php -S localhost:8000` im Projektordner, dann http://localhost:8000 öffnen

### Scanner-Korrekturen *(26.11.)*
- Die Kamera-Erkennung wird beim Stoppen jetzt wirklich beendet (`reader.reset()`). Vorher lief sie weiter, und alte Erkennungen öffneten später von selbst das zuletzt gescannte Produkt
- Ein gerade geschlossenes Produkt wird erst wieder erkannt, wenn es kurz (≥ 1,2 s) aus dem Bild war
- „Zur Einkaufsliste hinzufügen“ bleibt im Scanner (Bestätigung + „×2“ bei erneutem Tippen) und speichert die gescannten Daten am Artikel (`item.scan`)
- Die Detailseite eines gescannten Artikels zeigt Öko-Score, Nutri-Score, NOVA, Herkunft, Kategorie, Siegel, Verpackung und Preis. Bei älteren Artikeln werden die Daten über den Scan-Verlauf nachgeladen
- Kategorie-Symbole vergleichen ganze Wörter: Pfefferminze bekommt kein Paprika-Symbol mehr, dazu neue Symbole für Tee, Kaffee, Kräuter, Nüsse und Honig

### REWE-Preise über Pepesto & Apify *(26.11.)*
- Die Scan-Karte und die Detailseite in der Einkaufsliste zeigen „Im Supermarkt“: tagesaktueller REWE-Online-Preis (Pepesto) und REWE-Preis in deiner Nähe (Apify, per Postleitzahl), jeweils mit Angebot, Grundpreis und zugeordnetem Artikelnamen
- Die Postleitzahl stellst du unter Profil → Einstellungen → Einkaufen ein
- Die Quellen sind aktiv, sobald im Backend (`api/config.local.php`) ein Pepesto-Schlüssel bzw. Apify-Token eingetragen ist. Beide brauchen das PHP-Backend, Schlüssel gehören nie in den Browser
- Keine EAN bei beiden Anbietern, deshalb Zuordnung über Marke, Name und Packungsgröße. Unsichere Treffer werden nicht angezeigt (Details in `api/README.md`)

### Einkaufsliste nach Bereichen *(26.11.)*
- Offene Artikel werden in der Reihenfolge eines typischen Supermarkt-Rundgangs gruppiert: Obst & Gemüse, Brot & Backwaren, Kühlregal, Fleisch/Wurst/Fisch, Nudeln/Reis/Konserven, Frühstück & Süßes, Gewürze/Öle/Backzutaten, Getränke/Tee/Kaffee, Tiefkühl, Drogerie & Haushalt, Sonstiges. Innerhalb eines Bereichs alphabetisch, erledigte Artikel unten
- Zuordnung (`listKategorie()` in `features.js`): gescannte Open-Food-Facts-Kategorien, dann Stichwörter für verarbeitete Produkte (z. B. Tomatenmark → Konserven, Paprikapulver → Gewürze), dann Saisonkalender, dann Lebensmitteldaten. Artikel ohne eigenes Symbol zeigen das Symbol ihres Bereichs
- Abhaken (Kreis links) = **eingekauft**. Jeder abgehakte Artikel wird sofort gewertet (`listRecordPurchase` in features.js):
  - Das erste Lebensmittel eines Tages zählt als Einkauf und bringt +5 Punkte.
  - Saisonale Artikel bringen je +1 Punkt, höchstens 10 pro Tag.
  - Die CO₂- und Wasser-Bilanz sowie die Challenges werden mitgezählt. Ein Tag ohne Fleisch oder Fisch zählt nach Tagesende für die Veggie-Woche.
  - Wird der Haken am selben Tag zurückgenommen, verschwindet der Artikel wieder aus der Bilanz. Punkte gibt es pro Artikel nur einmal.
- **Aktualisieren entfernt eingekaufte Artikel** (`listClearBought` in features.js): beim Neuladen der App und durch Herunterziehen der Einkaufsliste (eigene Geste, funktioniert auch in der installierten App). Sie sind beim Abhaken schon gewertet und bleiben in der Einkaufs-Historie.
- Beim Antippen des leeren Eingabefelds erscheinen Vorschläge: „Oft gekauft“ (aus der Einkaufs-Historie) und „Jetzt in Saison“. Beim Tippen erscheint wie bisher die Autovervollständigung.

### Saisonkalender
- Oben links der **Scanner** (öffnet dasselbe Fenster wie in der Einkaufsliste: Kamera oder Code eingeben), rechts daneben die Suche. Der Zurück-Knopf im Scanner führt wieder zum Saisonkalender
- Monatsübersicht aller regionalen Obst- und Gemüsesorten
- Filterbar nach Kategorie
- Direkt zur Einkaufsliste hinzufügen

### Profil
- **Deine Historie** — Alternativen, Einkäufe und abgeschlossene Challenges im Überblick
- Ernährungsart-Tags
- Challenges-Übersicht (alle verfügbaren Challenges, aktive zuerst)
- **Einstellungen-Button** (oben rechts, Zahnrad-Icon) öffnet die Bearbeiten-Ansicht: Profilbild, Name, Ernährungsart ändern (Punkte werden angepasst) sowie den **Dunkelmodus**-Schalter

---

### Fenster *(neu)*
- Alle Fenster der App (Einkauf abschließen, Scan-Ergebnis, Scanner-Auswahl, Rezept-Import, Mythos vs. Fakten, Challenge-Auswahl, Kochbuch-Overlays, Wirkung, Punkte-Info, Abzeichen, Tagesheld, Install-Hinweis) öffnen sich als freie Fenster in der Bildschirmmitte – mit Abstand zu allen Rändern und eigenem Scrollbereich, wenn der Inhalt länger ist

## Datenpersistenz

Alle Nutzerdaten werden im `localStorage` gespeichert — kein Login, kein Backend nötig für den Basisbetrieb.

| Key | Inhalt |
|-----|--------|
| `gruenkorb-profile` | Name, Avatar, Ernährungsart |
| `gruenkorb-score` | Total, Swaps, Einkäufe, Diät-Bonus, abgeschlossene Challenges |
| `gruenkorb-list` | Einkaufsliste-Einträge |
| `gruenkorb-challenges` | Ausgewählte Challenges |
| `gruenkorb-challenge-progress` | Fortschritt + Level je Challenge |
| `gruenkorb-daily-decisions` | Tageszähler für Tagesheld-Stern |
| `gruenkorb-myths-read` | Gelesene Mythos-Karten |
| `gruenkorb-einkauf-history` | Abgeschlossene Einkäufe (für das rollierende Food-Profil) |
| `gruenkorb-theme` | Hell-/Dunkelmodus |
| `gruenkorb-gamification` | Scans, Gekochtes, Serie, Abzeichen, Punkte-Log |
| `gruenkorb-scan-history` | Letzte 300 Scans (für Saisonquote & Abzeichen) |
| `gruenkorb-kochbuch` | Favoriten und gespeicherte eigene Rezepte |

---

## Design

- CSS Custom Properties: `--green-dark: #0e2907`, `--green-mid: #3a7711`, `--green-light: #c5debf`, `--cream: #fffaeb`
- **Dunkelmodus** (Umschalter unter Profil → Einstellungen), per `data-theme="dark"` auf `<html>`; eigene Variablen für Oberflächen (`--surface`, `--accent-surface`) statt eines simplen Farb-Invert
- Fonts selbst gehostet (kein Google-Fonts-CDN): [Jost](https://fonts.google.com/specimen/Jost) für UI-Text, [Playfair Display](https://fonts.google.com/specimen/Playfair+Display) für große Überschriften
- Subtiler Radial-Gradient-Glow auf der Food-Profil-Karte
- App-artiges Verhalten auf dem Handy: kein Pinch-/Doppeltipp-Zoom, feste Viewport-Breite
- Icons: [Heroicons](https://heroicons.com/) (MIT) + [Tabler Icons](https://tabler-icons.io/) (MIT) — gemischt genutzt, z. B. Tabler für Onboarding-/Profil-Icons, Heroicons für die Navigationsleiste
- Keine externen Frameworks, kein Build-Step

---

## Backend (optional)

Das Backend ist optional — die App läuft komplett ohne. Wird u. a. vom Rezept-Import genutzt (`_fetchRecipe()` versucht zuerst `localhost:3456`, fällt sonst auf einen Browser-seitigen CORS-Proxy zurück), sowie für zukünftige Erweiterungen (Nutzersynchronisation, Server-seitige Saisondaten).

```bash
npm install
npm start
# → API läuft auf http://localhost:3456
```

### API-Endpunkte

| Methode | URL | Beschreibung |
|---------|-----|-------------|
| POST | `/api/auth/register` | Registrieren `{name, email, password}` |
| POST | `/api/auth/login` | Einloggen `{email, password}` |
| GET | `/api/auth/me` | Eigenes Profil |
| PATCH | `/api/auth/me` | Profil aktualisieren |
| GET | `/api/foods` | Lebensmittel suchen `?q=tomate` |
| GET | `/api/foods/:id` | Einzelnes Lebensmittel |
| GET | `/api/season` | Saisonkalender `?month=6` |
| GET | `/api/list` | Einkaufsliste |
| POST | `/api/list` | Artikel hinzufügen |
| PATCH | `/api/list/:itemId` | Abhaken / Menge ändern |
| DELETE | `/api/list/:itemId` | Artikel löschen |
| DELETE | `/api/list/done/all` | Alle abgehakten Artikel löschen |
| GET | `/api/scan/:barcode` | Barcode-Lookup |
| GET | `/api/stats` | Statistiken |
| GET | `/api/recipe` | Rezept per URL importieren (JSON-LD-Extraktion) |

## Rezepte aus dem Wikibooks-Kochbuch (CC BY-SA 4.0)

Zusätzlich zu `rezepte.json` lädt das Kochbuch `rezepte-wikibooks.json` mit 791 Rezepten:

- 562 deutsche Rezepte aus dem [Wikibooks-Kochbuch](https://de.wikibooks.org/wiki/Kochbuch)
- 229 vegane Rezepte aus dem englischen [Wikibooks Cookbook](https://en.wikibooks.org/wiki/Category:Vegan_recipes).
  Sie sind auf Englisch und mit „EN“ gekennzeichnet. Saison-Ampel und CO₂-Wert zeigen bei ihnen
  „nicht erkannt“ statt falscher Werte.

- Sie erscheinen im Kochbuch, in den Kategorien und in der eigenen Kategorie „Wikibooks-Kochbuch“.
- Jedes Rezept zeigt den Kasten „Quelle & Lizenz“: Originalseite, Versionsgeschichte mit den
  Autorinnen und Autoren, CC BY-SA 4.0 mit Link und die Änderungen.
- Saison-Ampel und CO₂-Wert werden wie bei den eigenen Rezepten live berechnet. Ein Zwischenspeicher
  pro Zutat hält die Sortierung trotz der vielen Rezepte schnell.
- Aktualisieren: `python3 tools/wikibooks-kochbuch/import.py` (siehe Anleitung dort).

## Nährwerte pro Portion & Ernährungs-Kategorien

Jedes Rezept zeigt ungefähre **Nährwerte pro Portion**: Kalorien, Eiweiß, Kohlenhydrate (davon
Zucker), Fett, Ballaststoffe und Salz. Die App berechnet sie aus `naehrwerte.json`, das auf den
offenen Ciqual-Daten der ANSES beruht.

- Neue Kategorien: High Protein, Low Carb, Kalorienarm, Ballaststoffreich und Fettarm.
- Rezepte ohne genug erkannte Zutaten zeigen keine Werte.
- Fehlende Portionsangaben werden aus den Kalorien geschätzt und mit „≈“ gekennzeichnet.

Details: [`tools/naehrwerte/README.md`](tools/naehrwerte/README.md).

## Gesamtes Kochbuch & farbige Markierungen

- In den Kategorien steht ganz vorne **„Gesamtes Kochbuch“** mit allen Rezepten von A bis Z.
- Jede Rezeptkarte zeigt unter dem Namen kleine farbige Markierungen: vegan bzw. vegetarisch,
  laktosefrei, glutenfrei, High Protein, Low Carb, kalorienarm, ballaststoffreich, fettarm,
  schnell, EN. Sie folgen denselben Regeln wie die Kategorien (`_kbBadges` in `features.js`).
- Laktose und Gluten werden auch bei englischen Zutaten erkannt. Glutenfreie Mehle wie Reis-,
  Mais- oder Kichererbsenmehl sind ausgenommen.
- Rezeptkarten zeigen nur Saison-Punkt, Name und Markierungen. Der farbige Punkt links vom Namen
  bedeutet: grün = in Saison, gelb = teilweise, rot = außerhalb, grau = saisonunabhängig.
  Zeit, kcal und Portionen stehen erst im geöffneten Rezept.

## Einkaufsliste: Menge & Wischen zum Löschen

- Die Menge steht als Zahl mit − und + daneben. Bei Mengenangaben steht die Einheit klein dabei
  (z. B. − 250 ml +). Plus und Minus ändern die Anzahl, mindestens 1.
- Es gibt keinen Mülleimer-Knopf mehr. Zum Löschen den Artikel nach links ziehen: Ein kurzer Zug
  zeigt den roten Löschknopf, ein weiter Zug löscht direkt (`listSwipe` in `features.js`).
- Lange Namen brechen um, die Zeile wird höher, nichts wird abgeschnitten. Die Saison-Angabe steht
  unter dem Namen.

## Saisondaten: Lücken geschlossen (12/2026)

In `saisondaten3.json` hatten 70 von 119 Lebensmitteln Monate ohne jede Angabe. Sie galten dann
automatisch als „außerhalb der Saison“, auch wenn es sie als Lager- oder Importware gibt.

- **41 Ergänzungen** mit Quellenangabe im Feld `hinweis` und der Markierung `"ergaenzt": "2026-12"`.
  Beispiele: Brokkoli, Eisberg-, Romana-, Batavia- und Endiviensalat aus Italien oder Spanien im Winter;
  Schalotten, Petersilienwurzel und Quitten als Lagerware; Spargel aus Griechenland, Spanien und
  Peru; Sommer-Mandarinen und -Orangen aus Südafrika und Peru.
- **Quellen:** lebensmittellexikon.de (Saisonkalender mit Importzeiten), Verbraucherzentrale,
  Apotheken Umschau, EU-Obst- und Gemüsekalender, t-online, BLE, Fachpresse (AMI/Fruchthandel).
- **Echte Nebensaison:** Bei 51 Lebensmitteln bleiben einzelne Monate ohne Angebot, z. B. Kirschen
  im Winter. Sie stehen jetzt ausdrücklich in `kein_angebot`, und die Detailansicht sagt das.
- Vorher/nachher im Dezember: grün 19 → 23, gelb 47 → 57, ohne Angabe 35 → 21.

## Mehr Challenges, mehr Mythos vs. Fakten, Rezepte passend zur Ernährung (12/2026)

- **7 neue Challenges** (jetzt 15). Jede hat einen echten Auslöser in der App:
  - Mythen-Profi: alle Karten lesen. Einmalig, wird nicht wöchentlich zurückgesetzt.
  - Lager-Held: 5× regionale Lagerware kaufen.
  - Neues entdecken: 3 noch nie gekaufte Sorten kaufen.
  - Hülsenfrucht-Woche: 3× Hülsenfrüchte kaufen.
  - Flugfrei einkaufen: 3 Einkaufstage ohne Flugware.
  - Vegan kochen: 3 vegane Kochbuch-Rezepte kochen.
  - Rezeptsammler: 5 Rezepte mit dem Herz speichern. Jedes Rezept zählt nur einmal.
- **12 neue Karten „Mythos vs. Fakten“** (jetzt 24), jede mit Quelle. Themen: Lebensmittelabfälle,
  MHD, Leitungswasser, Reis, Bananen, Transport bei Fleisch, TK-Gemüse, krummes Gemüse, Glas,
  Spinat, Eierfarbe, saisonal ≠ regional.
- **Vegetarisch/vegan:** Wer sich so registriert hat, bekommt nirgends Fleisch- oder Fischrezepte
  vorgeschlagen. Das gilt für Kochbuch, Kategorien, Suche, Rezept des Tages, Scan und Saisonkalender.
  Gemerkte und eigene Rezepte bleiben sichtbar.
  - Die Tags „vegan“/„vegetarisch“ werden jetzt an den Zutaten geprüft
    (`tools/wikibooks-kochbuch/vegcheck.py`).
  - 31 Wikibooks-Rezepte waren falsch markiert (z. B. mit Speck, Gelatine, Rindfleisch oder Honig)
    und sind korrigiert.
  - 7 englische Rezepte mit Fleisch sind entfernt.
- **Quellen in der Obst-/Gemüse-Detailansicht:** ganz unten in kleiner Schrift.

## Überarbeitung nach Feedback-Board (12/2026)

- **Saisonküche öffnet im Kochbuch.** Oben rechts steht das Datum als Text („10. Dezember“) statt
  eines Knopfes.
- **Kochbuch-Kopfzeile mit Symbol-Knöpfen:** Scannen · Suche · Gespeichert · Import. Die Knöpfe
  sehen aus wie in der Einkaufsliste und im Saisonkalender.
- **Rezept des Tages** steht direkt oben im Kochbuch, als dieselbe Karte wie auf der Startseite.
- **Filter statt Kategorien:** wischbare Chips über der Liste.
  - Die Chips sind kombinierbar: „Vegan“ und „Schnell“ zählen zusammen (UND), Gerichtsarten wie
    „Suppen“ oder „Salate“ wahlweise (ODER).
  - Was das Profil schon vorgibt, z. B. „Vegan“ bei veganem Profil, bekommt keinen eigenen Chip.
- **Einkaufsliste:**
  - farbiger Saisonpunkt vor jedem Lebensmittel, darunter kurz „In Saison“, „Bedingt in Saison“
    oder „Außer Saison“
  - Rezept-Import als kleiner Symbol-Knopf statt großem Balken
  - „Alle löschen“ oben rechts, mit Rückfrage
- **Startseite:**
  - Begrüßung als Überschrift, ohne Spruch
  - Mythos-Karte hellgrün und so breit wie die übrigen Karten
  - Food-Profil größer
  - „Alle Rezepte ›“ als kleiner Knopf neben der Überschrift „Rezept des Tages“
- **Rezepte passen immer zum Profil** (`kbProfilFilter()` in features.js).
  - Ausgeblendet wird je nach Profil: vegan, vegetarisch, Pescetarier (ohne Fleisch), kein
    Rindfleisch, kein Schwein, kein Fisch, laktosefrei, glutenfrei.
  - Low-Carb/Keto blendet nichts aus; solche Rezepte werden beim Rezept des Tages bevorzugt.
  - Die Glutenprüfung erkennt jetzt auch Tagliatelle, Penne, Maultaschen, Sojasauce u. a.
    Glasnudeln gelten als glutenfrei.

## Profil, Allergene, Listenfarben (16.12.2026)

- **Profil:** kleines Profilbild links neben dem Namen statt großer Fläche.
- **Einstellungen:**
  - Dunkelmodus als schlichte Zeile
  - Das Postleitzahl-Feld ist entfernt, weil die REWE-Preise noch nicht eingerichtet sind.
- **Allergene:** die 14 Hauptallergene mit Kennbuchstaben (A Gluten … R Weichtiere).
  - Sie sind in den Einstellungen wählbar und werden in `profile.allergien` gespeichert.
  - Rezepte mit diesen Allergenen werden überall ausgeblendet (`KB_ALLERGENE`, `kbProfilFilter()` in features.js).
  - Gemerkte oder eigene Rezepte zeigen in der Detailansicht einen roten Warnhinweis.
  - Die Erkennung ist eine Stichwortprüfung der Zutatenliste. Bei schweren Allergien muss man das Rezept selbst prüfen; der Hinweis dazu steht in den Einstellungen.
- **Einkaufsliste:** jede Kategorie hat eine eigene Farbe, auch im Dunkelmodus.
- **Sternchen-Symbole (✦/✨) entfernt,** weil sie leicht nach KI aussehen.

## Deine Woche, Premium und Saisonkalender als Knopf (16.12.2026)

- **Deine Woche:** Das Kochbuch zeigt pro Kalenderwoche 7 feste Rezepte statt der ganzen Datenbank.
  - Ausgewählt nach Profil (Ernährung, Allergene), Saison und Abwechslung: höchstens 4 Hauptgerichte, 2 Suppen, 2 Salate und 1 Frühstück, keine Desserts, nur deutschsprachige Rezepte.
  - Jeden Montag gibt es neue Rezepte; innerhalb einer Woche bleibt die Auswahl gleich.
  - Ändert sich das Profil, fliegen unpassende Rezepte raus und werden ersetzt.
  - Mit „Diese Woche kochen“ wählt man Rezepte aus. Ein Knopf setzt die Zutaten aller ausgewählten Rezepte gesammelt auf die Einkaufsliste; gleiche Zutaten mit gleicher Einheit werden addiert.
  - Das Rezept des Tages auf der Startseite ist das heutige der 7 (Montag = erstes).
  - Gespeichert in `localStorage`: `gruenkorb-woche` und `gruenkorb-abgelehnt`. Die abgelehnten Rezepte sind die Grundlage fürs spätere Geschmacksprofil.
- **Premium (Abo):**
  - „Austauschen“ ersetzt ein Rezept der Woche durch das nächstpassende.
  - Alle Rezepte mit Kategorien (z. B. Suppen, Schnell, Vegan, Low Carb) und Küchen-Filter.
  - Ohne Premium findet die Suche nur Rezepte aus der Woche, Gespeicherte und eigene Rezepte und zeigt, wie viele weitere es mit Premium gäbe.
  - Eine echte Bezahlung gibt es noch nicht: In der Testphase lässt sich Premium kostenlos freischalten (`gruenkorb-premium = 'test'`) und in den Einstellungen wieder ausschalten.
- **Saisonkalender:** kein Umschalter mehr. Er öffnet sich über den Knopf „Saisonkalender“ oben rechts in der Saisonküche und hat einen Zurück-Knopf.

## Geschmacksprofil, grüne Rezepte zuerst, Weihnachtszeit (16.12.2026)

- **Geschmacks-Check:**
  - 5 Obst- und Gemüsesorten bewerten (👍 mag ich, egal, 👎 mag ich nicht), per Knopf oder durch Wischen nach rechts oder links.
  - Er startet direkt nach dem Onboarding, danach einmal pro Woche über eine Hinweiskarte im Kochbuch, und jederzeit über die Einstellungen.
  - Abgefragt werden zuerst Sorten, die gerade Saison haben. Wildfrüchte und seltene Exoten sind ausgelassen.
- **Lernen:** Nach „Gekocht!“ fragt die App „Wie hat's geschmeckt?“. 👍/👎 verschiebt den Wert aller Obst- und Gemüsezutaten des Rezepts um ±0,5; Austauschen zählt −0,25.
- **Wirkung:**
  - Rezepte mit einer Zutat, die man nicht mag, werden nicht mehr vorgeschlagen.
  - Sonst sortieren Saison, Geschmack und etwas Zufall pro Woche.
  - Unter jedem Wochenrezept steht eine Begründung: „Weil du Grünkohl magst“, „Passend zur Weihnachtszeit“ oder „Gerade in Saison: …“.
- **Einstellungen:** „Geschmack“ zeigt Vorlieben und Abneigungen; antippen entfernt sie. Gespeichert in `localStorage` `gruenkorb-geschmack`.
- **Onboarding:** Im Ernährungs-Schritt lassen sich jetzt auch die 14 Allergene wählen.
- **Nur echte Mahlzeiten in der Woche:**
  - Keine Getränke (z. B. Sojamilch) und keine Grundrezepte (Pesto, Saucen, Brot, Teig, Gewürze).
  - Keine Rezepte ohne frisches Obst oder Gemüse.
  - Zuerst alle grünen Rezepte, dann die mit dem höchsten Saisonanteil.
- **Weihnachtszeit (27.11.–26.12.):** Pro Woche kommt ein herzhaftes und ein süßes Weihnachtsrezept dazu. Erkannt werden sie am Feld `anlass` oder an Titeln wie Plätzchen, Lebkuchen, Rotkohl, Maronen usw.
- **Vegetarier:** Plätzchen und Kuchen ohne Fleisch, Fisch und Gelatine gelten jetzt auch für Vegetarier als passend.
- **12 neue eigene Rezepte** in `rezepte.json`, überwiegend mit Zutaten, die im Dezember grün sind. Darunter:
  - Rosenkohl-Maronen-Pfanne, Grünkohl-Pastinaken-Blech, Schwarzwurzelsuppe, Spinatknödel
  - Festlicher Lauch-Champignon-Strudel
  - Bratäpfel und vegane Lebkuchen-Plätzchen

## Küchen-Filter (16.12.2026)

- **Filter nur noch nach Küche:** Deutsch, Italienisch, Europäisch, Mediterran & Orient, Asiatisch, Indisch, Amerikanisch, Lateinamerika, Afrikanisch. Mehrere Küchen gelten als „oder“.
  - Ernährung, Allergene und Geschmack stellt das Profil automatisch ein.
  - Bei eigenen und Wikibooks-Rezepten wird die Küche aus dem Titel geraten (z. B. „Dal“ → Indisch), sonst gilt Deutsch.
- Die zwischenzeitlich eingebauten Forkue-Rezepte sind wieder entfernt (samt `rezepte-forkue.json` und `tools/forkue/`).
- Rezeptkarten zeigen bei internationalen Gerichten die Küche als Markierung (z. B. „Indisch“).


## Neue Obst- und Gemüse-Symbole (16.12.2026)

- Alle 119 Symbole in `produkt-icons.svg` sind neu gezeichnet: flach (2D), kräftige klare Formen, je Form eine helle und eine dunkle Farbfläche, keine Glanzeffekte. Typische Merkmale sind betont (z. B. Kerne bei Kiwi, Schnittflächen bei Avocado und Grapefruit, Blattformen bei den Salaten).
- Erzeugt mit `tools/icons/build.py` (Bausteine in `basis.py`, Formen in `obst.py` und `gemuese.py`, Namen in `titel.txt`). `python3 vorschau.py bild.png` zeigt alle Symbole auf einen Blick (braucht `cairosvg`).
- Rezept-Kacheln haben einen hellen, neutralen Hintergrund statt Grün/Gelb/Rot. Der Saisonstatus steht weiter als farbiger Punkt am Titel.

## Symbole für Gerichte, Milchprodukte, Fleisch & Fisch – und Kräuter (16.12.2026)

- **Gerichte:** 25 eigene Symbole (z. B. Suppe, Eintopf, Nudelgericht, Auflauf, Pizza, Curry, Kuchen, Plätzchen, Pfannkuchen, Knödel, Fischgericht). Die App wählt sie nach Stichwörtern im Rezepttitel, sonst nach Rezepttyp (`kbRezeptSymbol` in features.js). Sie ersetzen die Emojis in Kochbuch, Wochenvorschlägen und Rezeptansicht.
- **Milchprodukte, Eier, Fleisch, Wurst & Fisch:** 22 Symbole (u. a. Käse, Mozzarella, Feta, Milch, Joghurt, Eier, Hähnchen, Rind, Hackfleisch, Schinken, Speck, Wurst, Fisch, Lachs, Thunfisch, Garnelen). Zuordnung nach Stichwort (`tierIcon`), z. B. „Fisch“ → Fisch statt Fleisch. Gilt für Einkaufsliste, Vorschläge und Zutatenlisten.
- **Kräuter im Saisonkalender:** 14 frische Kräuter mit eigenem Symbol und Erntezeit im Freiland laut BZfE (Bundeszentrum für Ernährung): Petersilie, Basilikum, Schnittlauch, Dill, Rosmarin, Thymian, Salbei, Oregano, Minze, Zitronenmelisse, Koriander, Bärlauch, Bohnenkraut, Sauerampfer. Beim Dill nennt die Quelle nur den Beginn (Mitte Mai); das Ende (September) ist geschätzt.
  - Kräuter zählen nicht in die Saison-Ampel eines Rezepts (sie sind nur Würze), zeigen in der Zutatenliste aber ihr Symbol.
- Kategorienamen werden lesbar angezeigt (z. B. „Kohlgemüse“ statt „Kohlgemuese“).
- Einkaufsliste: Die Bereichs-Überschriften nutzen die eigenen Symbole (wo es eins gibt), und alle Symbole stehen in einer gleich breiten Spalte, damit die Namen bündig sind.

## Geschmack & größere Symbole (16.12.2026)

- **So schmeckt's:** 92 Lebensmittel (vor allem weniger bekannte wie Kiwano, Cherimoya, Topinambur, Schwarzwurzel, Kräuter) haben eine kurze Geschmacksbeschreibung (Feld `geschmack` in `saisondaten3.json`). Sie steht in der Detailansicht und auf den Karten im Geschmacks-Check.
- **Nach jedem Rezept fragen:** Nach „Gekocht“ kommt wie bisher „Wie hat's geschmeckt?“, jetzt mit drei Antworten (Nicht so · Ging so · Lecker). Rezepte, die man für die Woche vorgemerkt oder auf die Einkaufsliste gesetzt, aber nicht als gekocht markiert hat, fragt die App ab dem nächsten Tag nach („Hast du das gekocht?“ – höchstens eine Frage pro Start; Vormerkungen verfallen nach drei Wochen). Speicher: `offen` in `gruenkorb-geschmack`.
- Die Knöpfe neben der Suche (Scannen, Gespeichert, Import, Rezept) zeigen nur noch das Symbol; die Bezeichnung steht weiter für Screenreader im `aria-label`.
- Obst-, Gemüse-, Produkt- und Rezeptsymbole sind überall größer (Einkaufsliste, Saisonkalender, Zutaten, Rezeptkarten, Geschmacks-Check).
- Salat-, Müsli- und Reis-Symbol: Der Inhalt liegt jetzt sichtbar in der Schüssel statt dahinter.

## Kochbuch ohne Suchleiste, Kategorien zurück (16.12.2026)

- Die Suchleiste im Kochbuch ist entfernt. Die Symbolleiste hat nur noch Scannen, Gespeichert und Import (drei gleich breite Knöpfe).
- Mit Premium lassen sich unter „Alle Rezepte“ wieder **Kategorien** wählen: In Saison, Schnell, Hauptgerichte, Suppen & Eintöpfe, Salate, Frühstück & Snacks, Süßes, Vegetarisch, Vegan, Laktosefrei, Ohne Gluten, High Protein, Low Carb, Kalorienarm, Ballaststoffreich, Fettarm. Gerichtsarten gelten als „oder“ (Suppen oder Salate), die übrigen müssen zusätzlich passen (z. B. Suppen + Schnell).
- Kategorien und Küche sind zwei Ausklapp-Menüs nebeneinander (Zahl = Anzahl gewählter Filter). Die Auswahl erscheint in Gruppen (Gerichte, Saison & Zeit, Ernährung, Nährwerte) als farbige Schildchen in den Farben der Rezept-Markierungen; jede Küche hat eine eigene Farbe. Gewählte Filter stehen unter den Menüs und lassen sich dort mit einem Tipp entfernen.

## Symbole (16.12.2026)

- Icons8-Symbole wurden kurz getestet und wieder entfernt. Es bleiben die eigenen Symbole aus `produkt-icons.svg` (erzeugt mit `tools/icons/`).

## Geschmacks-Check zweimal pro Woche, Wischen wie bei Tinder (16.12.2026)

- Der Geschmacks-Check kommt zweimal pro Woche (Montag–Mittwoch und Donnerstag–Sonntag; Schlüssel z. B. `2026-W51a` in `gruenkorb-geschmack.runden`).
- Karten lassen sich nach rechts (mag ich) und links (mag ich nicht) wischen. Man kann wischen (rechts = mag ich, links = mag ich nicht, nach oben = egal) oder die Knöpfe „Mag ich nicht“, „Egal“ und „Mag ich“ unter der Karte nutzen; am Computer gehen auch die Pfeiltasten ← / → / ↑. Ein ⓘ-Knopf oben rechts auf der Karte zeigt Infos zum Lebensmittel (Kategorie, Geschmack, Saison im aktuellen Monat, Saisonverlauf, Anzahl Rezepte). Der Hinweis zum Geschmacks-Check bleibt vorerst immer oben im Kochbuch stehen (nach erledigter Runde mit „Weiter“). Beim Ziehen färbt sich die Karte nur leicht. Erst nach dem Wischen springt die Karte kurz in die Mitte, dort erscheint ein grünes Häkchen bzw. ein rotes X, dann fliegt sie zur Seite hinaus; die nächste Karte blendet sich ein. Die Knöpfe darunter lösen dieselbe Animation aus.

### Profilbild auswählen statt eintippen (16.12.2026)
- Das einzeilige Eingabefeld fürs Profilbild ist weg. Es ließ nur ein Zeichen zu und blockierte Emojis.
- In den Einstellungen wählt man jetzt per Antippen: den Anfangsbuchstaben, eines von 16 Emojis oder ein eigenes Foto.
- Das Foto wird quadratisch zugeschnitten, auf 160 px verkleinert und nur im Gerät gespeichert (localStorage).

### Vegane Alternativen in Rezepten und Einkaufsliste (16.12.2026)
- Vegetarische Rezepte zeigen bei Milch, Butter, Sahne, Joghurt, Käse, Quark, Ei und Honig darunter „🌱 vegan: …“.
- Einen Schalter gibt es nicht mehr. Wer im Profil „Veganer“ gewählt hat, bekommt den Ersatz direkt eingesetzt, mit angepasster Menge und Tipp (z. B. Parmesan → weniger Hefeflocken, Ei → Leinsamen-Ei). So landen auch die veganen Zutaten auf der Einkaufsliste und zählen dort als bewusste Alternative.
- In der Einkaufsliste haben tierische Produkte einen kleinen Knopf „🌱 vegan: …“; er öffnet die Alternativen zum Tauschen.
- Quelle der Alternativen: ernaehrung.json; Auswahl je Zutat in features.js (_veganErsatz).

### Nachhaltigkeit auf einen Blick (16.12.2026)
- Neue Anzeige „Klima“ mit 5 Balken in 5 Stufen: sehr gut, gut, mittel, schlecht, sehr schlecht.
- Grundlage ist der CO₂-Fußabdruck. Bei Obst und Gemüse enthält er schon Saison, Lager, Gewächshaus und Transport (umwelt_faktoren). Bei tierischen Produkten kommen die Werte aus ernaehrung.json.
- **Rezeptkarten** (Deine Woche, alle Rezepte, Merkliste) und **Rezeptseite**: Stufe plus kg CO₂ pro Portion. Grenzen: 0,3 / 0,6 / 1,2 / 2,5 kg.
  - Fleisch und Fisch werden jetzt auch in längeren Angaben erkannt, z. B. „gekochter Schinken“ oder „Lachsfilet à 2 kg“.
  - Wird Fleisch nicht erkannt, gibt es lieber keine Note als eine zu gute.
  - Gegen Ausreißer in den Rezeptdaten zählen höchstens 350 g einer Zutat pro Portion.
- **Einkaufsliste**:
  - Jeder Artikel mit Umweltdaten zeigt seine Stufe. Grenzen pro kg: 0,6 / 1,6 / 4 / 12 kg CO₂.
  - Oben steht die „Klima-Bilanz deiner Liste“ mit Gesamt-CO₂, Gesamtstufe und den Artikeln, bei denen ein Tausch am meisten bringt.
- Vegetarische Rezepte mit ersetzbaren Zutaten tragen auf der Karte die Markierung „🌱 vegan möglich“. Erkannt werden jetzt auch englische Zutaten (Milk, Egg, Honey, Cream, Cheese, Ghee), „Rahm“ und Wörter wie „Parmesanflocken“.

### Kategorie „Mit Fleisch“ (16.12.2026)
- Neu im Kochbuch-Dropdown „Kategorien“ unter „Ernährung“, als rote Pille.
- Zeigt Gerichte, in denen Fleisch oder Wurst als echte Zutat vorkommt.
- Nicht gezählt werden Rezepte, die nur Brühe, Schmalz oder Gelatine enthalten, und Rezepte mit Markierung vegetarisch oder vegan.
- Funktion: _kbMitFleisch() in features.js.
- Findet ein Filter nichts, weil das Profil Rezepte ausblendet (z. B. „vegetarisch“ bei „Mit Fleisch“), erklärt die leere Liste das. Sie nennt die Zahl der Treffer ohne Profil-Einstellung und hat einen Knopf „Ernährung im Profil ändern“.
