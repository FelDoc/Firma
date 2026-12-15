# WERKZEUGE.md: Was für die Neugestaltung 2 benutzt wurde

Stand 15.12.2026. Erfasst zu Beginn (Skills, Subagent-Typen, Konnektoren), danach je Werkzeug, wofür es eingesetzt wurde.

## Skills

| Skill | Einsatz |
|---|---|
| impeccable | `context` (PRODUCT.md angelegt), `concept-seed` je Marke (Würfeln gegen das Naheliegende, Seeds in DESIGN.md), Mode „Persuade“, Comp-Regeln aus `visualize.md` für die Entwurfsbilder, später `critique`, `polish`, `animate`, `typeset`, `detect`. Telemetrie aus (`impeccable telemetry off`). Die Entscheidungsseite (`serve-question`) lief nicht, weil der Inhaber in der App keine lokale Adresse öffnen kann; stattdessen Bilder im Chat + Auswahlfrage. |
| design-taste-frontend | Referenzen (Layout, Momente, Motion, Copy) und Abnahme `gate.mjs` in Phase E. Wo die Hausregeln dem Recht widersprechen, gilt das Recht. |
| web-animation-design, make-interfaces-feel-better, emil-design-engineering | Feinarbeit Bewegung (Easing, Dauer, reduzierte Bewegung), Hover- und Fokuszustände. |
| audit-suite (design-eng, a11y-eng, perf-eng, frontend-eng, ux-eng) | Parallele Audits in Phase E. |
| unslop | Prüfung aller neuen und geänderten Texte. |
| seo-audit (marketing) | Meta-Angaben, Struktur, noindex der Vorab-Version. |

## Konnektoren

| Konnektor | Einsatz |
|---|---|
| Figma | Datei „Nalvo & Tessaro – Neugestaltung“ (https://www.figma.com/design/uZRZZAjIWWbFd1bRjuKnSI). `generate_image` für 12 Entwurfsbilder (Phase B) und 41 Fotos der Bildwelten (Phase C). Figma-AI-Credits wurden verbraucht. |
| Higgsfield | Nur der Lese-Konnektor ist verbunden; er kann keine Videos erzeugen. Für Video wäre der volle Konnektor nötig: https://higgsfield.ai/mcp?tab=claude. Stattdessen: echte Echtzeit-Renderings (WebGL Nalvo, three.js Tessaro). |
| Canva, Notion, Slack, Ahrefs u. a. (Marketing-Plugin) | Nicht angemeldet bzw. nicht verbunden, nicht benutzt. |
| claude-artifacts | Aktualisieren der drei claude.ai-Vorschauen (nur geänderte Dateien). |
| GitHub (`gh api`) | Repository FelDoc/Firma (öffentlich), Push, Workflow-Läufe. Pages-Einschalten ist über den Proxy gesperrt und muss einmalig in den Einstellungen erfolgen. |
| Playwright / Chromium (vorinstalliert) | Screenshots, Überlauf-, Funktions- und Formulartests, axe-core, Lighthouse. |

## Subagents

| Aufgabe | Typ |
|---|---|
| Recherche A (Voice-KI, PropTech), Recherche B (Studios) | general-purpose, parallel |
| Bildwelt Nalvo, Bildwelt Tessaro | general-purpose, parallel (Figma) |
| GitHub Pages (Skript, Workflow, Datenschutz-Absatz) | general-purpose |
| Unterseiten Nalvo, Unterseiten Tessaro (inkl. Rechtsseiten, Formulare, Barrierefreiheit) | general-purpose, parallel, getrennte Dateien |
| Audits Phase E (Design, Barrierefreiheit, Performance, Code, UX/Text) | general-purpose, parallel, nur Befunde |

## Bibliotheken (selbst gehostet, `assets/vendor/`)

| Bibliothek | Version | Lizenz | Zweck |
|---|---|---|---|
| GSAP + ScrollTrigger | 3.15.1 | Standard „No Charge“ License | Scroll-Inszenierung |
| Lenis | 1.3.30 | MIT | weiches Scrollen |
| three.js (gebündelt in `tessaro/assets/stage.js`) | 0.187 | MIT | 3D-Bühne Tessaro |
| esbuild (nur Bauwerkzeug) | 0.28 | MIT | Bündeln von `werkzeuge/stage/stage-src.js` |
