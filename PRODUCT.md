# Product

<!-- impeccable:product-schema 1 -->

Abgeleitet aus `PROJEKT-BRIEF.md` (Stand 13.12.2026), den der Inhaber als verbindliche Faktenquelle bestimmt hat.
Keine Rückfrage gestellt: Der Inhaber hat angeordnet, nur in Phase B (Wahl der Welten) anzuhalten. Fakten gelten als bestätigt,
weil sie aus seinem eigenen Brief stammen; offene Punkte stehen dort unter „Fehlende Inhalte“.

Zwei Marken desselben Inhabers (Felix Docter, Einzelunternehmen in Anmeldung, Bessenbach). Sie teilen nur die Technik, nicht das Aussehen.

## Platform

web (statische Websites, zusätzlich PWA und Capacitor-Hülle für die Stores)

## Users

**Nalvo:** Immobilienmakler und Dienstleister mit viel Anrufaufkommen in Deutschland, ausschließlich Unternehmer (§ 14 BGB).
Sie sind oft im Termin oder bei der Besichtigung, das Telefon klingelt, Anrufe gehen verloren, das Postfach läuft voll.
Job: verlässlich erreichbar sein, ohne selbst abzunehmen; fertige Notizen und Termine statt verpasster Anrufe.

**Tessaro:** kleine und mittlere Unternehmen (Kanzleien, Praxen, Handwerk, Gastro, Immobilien, Coaches), die eine individuelle
Website statt Baukasten wollen, ausschließlich Unternehmer. Job: eine Website, die wirkt, zu festem Preis, mit einem festen Ansprechpartner.

## Product purpose

**Nalvo:** KI-Telefonie und E-Mail-Automatisierung. Nimmt Anrufe rund um die Uhr an, meldet sich offen als KI-Assistent,
erfasst Name, Anliegen, Rückrufnummer als strukturierte Notiz, trägt Besichtigungen ein, stellt Dringendes nach Regeln durch.
Sortiert E-Mails, schreibt Antwortentwürfe, schickt nichts Wichtiges ohne Freigabe. CRM-Anbindung (onOffice enterprise: geplant).
Hauptaktion: „Beratungstermin buchen“ (45 Minuten, kostenlos, mit Felix Docter).

**Tessaro:** Webdesign-Studio einer Person (Ich-Form). Design, Entwicklung, SEO-Grundlagen, Hosting und Pflege aus einer Hand.
Sechs Design-Stile als Ausgangspunkt, live umschaltbar. Feste Paketpreise: Start 890 €, Business 1.990 € („Meine Empfehlung“),
Premium ab 3.490 €, Hosting & Pflege 49 €/Monat (netto). Hauptaktion: „Erstgespräch anfragen“.
Name von lat. tessera = Mosaikstein, „Stein für Stein gebaut“.

## Positioning

- Nalvo: das verlässliche Büro am Telefon, nicht das KI-Start-up. Offen als KI, Aufzeichnung nur mit Einwilligung, Nummer bleibt.
- Tessaro: Handwerk statt Baukasten, ein Mensch statt Ticketsystem, feste Preise statt Überraschungen.

## Evidence

Es gibt keine Kunden, Kundenstimmen, Logos, Zahlen oder Referenzprojekte. Belegbar sind nur die Funktionen und Regeln oben.
Beispielansichten tragen „Beispiel mit Musterdaten“, Musterfirma „Muster Immobilien“.

## Constraints

- Nichts erfinden (keine Kunden, Zahlen, Auszeichnungen, Preise außer den genannten).
- Generierte oder lizenzierte Bilder von Menschen nie als Team, Kunden oder Felix ausgeben.
- DSGVO: nichts zur Laufzeit von fremden Servern laden; keine Cookies, kein Banner.
- WCAG 2.2 AA, Kontrast 4,5:1, Tap-Ziele 44 px, reduzierte Bewegung respektiert, kein seitliches Scrollen ab 320 px.
- Funktionen bleiben: Gesprächsdemo, Postfach-Vorschau, Anrufprotokoll, Sprechtest, Terminbuchung (Demo-Modus), Stil-Wähler, Kontaktformular, Hell/Dunkel, PWA.
- Rechtsseiten: Inhalt unverändert, nur Gestaltung.

## Voice

Deutsch, Sie-Form, keine Ausrufezeichen, keine Floskeln. Nalvo „wir“, sachlich und ruhig. Tessaro „ich“, persönlich, auf Augenhöhe.

## Brand commitments

- Logos bleiben: Nalvo-Zeichen (Navy #0F2A44, Teal #14B8A6, Haus mit drei Schallbögen), Tessaro 3×3-Steine (Mosaik-Blau #3355FF, Orange #FF8A3D, Grau #E2E6EE).
  Diese Farben bleiben Markenfarben; die Seitenpalette darf sich ändern.
- Wortmarken kleingeschrieben.

## Stack

Statisches HTML/CSS/JS ohne Framework, HTML aus Python-Generatoren (`werkzeuge/generator/`), Hosting ALL-INKL (PHP für Buchung, Formular, Statistik).
