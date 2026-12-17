# Figma-Datei aktualisieren

Datei: https://www.figma.com/design/uZRZZAjIWWbFd1bRjuKnSI (Seiten: Entwürfe Phase B, Weitere Bilder, Komponenten;
Variablensammlungen „Nalvo“ und „Tessaro“, Textstile `Nalvo/…` und `Tessaro/…`).

Stand 17.12.2026: Die Aktualisierung ist vorbereitet, aber noch nicht ausgeführt. Der Figma-Konnektor hat im
Starter-Tarif ein Limit für Aufrufe; es war nach wenigen Lesezugriffen erreicht. Mit den Dateien hier reichen
rund 6 Aufrufe.

## Schritt 1: Umbenennung und Farben (1 Aufruf)

```bash
python3 werkzeuge/figma/skript-bauen.py
```

Den Inhalt von `werkzeuge/figma/aktualisieren.js` mit `use_figma` in der Datei ausführen. Das Skript
- benennt die Sammlung „Nalvo“ in „Ruftakt“ um, ebenso Textstile `Nalvo/…`, Komponenten und Rahmen auf der Komponentenseite
  und dort sichtbare Texte,
- setzt alle Farbvariablen `farbe/<name>` (hell) und `farbe-dunkel/<name>` auf die Werte aus `*/assets/style.css`
  (bekannte Abweichungen Ruftakt: `muted` #3E4E5F statt #4F5F6F, dunkel `paper` #0E2235, `paper-2` #12283D,
  Linien mit Transparenz),
- benennt die Seite „Entwürfe Phase B“ in „Archiv: Entwürfe Phase B (15.12.2026, vor Umbenennung)“ um,
- meldet geänderte und fehlende Variablen zurück.

Nicht geändert: Abstände, Radien, Schriften (passen zum CSS; Ruftakt-Überschriften sind im CSS Archivo mit
`font-stretch: 78%`, in Figma als „Archivo Narrow“ nachgebildet).

## Schritt 2: Seite „Aktueller Stand“ mit Seitenansichten

```bash
cd nalvo && php -S 127.0.0.1:8803
```

```bash
cd tessaro && php -S 127.0.0.1:8804
```

```bash
node werkzeuge/figma/ansichten.js
```

Das legt 47 PNG in `vorschau-figma/` an (gitignored): je Marke Start, vier Unterseiten, Desktop 1440 und Handy 390,
Startseite zusätzlich dunkel; lange Seiten in Abschnitte zu 4000 px geteilt (Figma nimmt höchstens 4096 px).
Danach Statistik-Testreste löschen (`*/stats/data/2026-*.php`).

1. Mit `use_figma` eine Seite „Aktueller Stand (Datum)“ anlegen (1 Aufruf).
2. `upload_assets` mit `count` 47 und `currentPageId` dieser Seite; jede Datei per `curl -X POST -H 'Content-Type: image/png' --data-binary @datei <url>` hochladen (1 Aufruf).
3. Mit `use_figma` die Bildrahmen benennen und in Spalten je Marke und Seite anordnen, Überschriften dazu (1–2 Aufrufe).
4. Ein Bildschirmfoto zur Kontrolle (1 Aufruf).

Die 3D-Szenen erscheinen auf den Ansichten als Standbild (Test-Browser ohne Grafikhardware), wie auf langsamen Geräten.
