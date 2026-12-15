# Ruftakt und Tessaro als App für App Store und Google Play

Zwei fertig eingerichtete Capacitor-Projekte (Capacitor 9). Jede App enthält die Inhalte der jeweiligen
Website **lokal auf dem Gerät**: Sie startet ohne Internet und lädt nichts von fremden Servern.
Nur Terminbuchung (Ruftakt) und Kontaktformular (Tessaro) sprechen mit Ihrem Webserver.

```
apps/
├── nalvo-app/        iOS- und Android-Projekt für Ruftakt
├── tessaro-app/      iOS- und Android-Projekt für Tessaro
├── store/            fertige Screenshots und Play-Store-Grafik
├── STORE-TEXTE.md    Store-Texte, Datenschutz-Angaben, Hinweise für die Prüfung
└── LIESMICH-APPS.md  diese Anleitung
```

In jedem App-Ordner:

| Pfad | Zweck |
|---|---|
| `app.config.json` | **Adresse der Live-Website** (`website`), sonst nichts zu ändern |
| `capacitor.config.json` | App-ID, App-Name, Farben, Startbildschirm |
| `scripts/build-web.mjs` | kopiert die Website (`../../nalvo` bzw. `../../tessaro`) nach `www/` und passt sie an |
| `native/app.css`, `native/native.js` | nur in der App: Abstand zu Notch und Statusleiste, Statusleiste folgt Hell/Dunkel, Android-Zurück-Taste |
| `resources/` | Vorlagen für App-Icon und Startbildschirm (1024 px bzw. 2732 px) |
| `ios/` | Xcode-Projekt (Swift Package Manager, kein CocoaPods nötig) |
| `android/` | Android-Studio-Projekt |

## Bereits erledigt

- Icons und Startbildschirme in allen Größen für iOS und Android erzeugt (`npm run icons`, aus `resources/`).
- iOS: nur iPhone (dann verlangt Apple keine iPad-Screenshots; auf dem iPad läuft die App trotzdem), Systemsprache Deutsch, Angabe „keine eigene Verschlüsselung“ (fragt dann nicht bei jedem Upload), mindestens iOS 16.
- Android: nur die Berechtigung „Internet“, mindestens Android 8, Zielversion API 37.
- Die Seite „Als App installieren“, der Service Worker und das Web-Manifest sind in der App entfernt.
- Die PHP-Skripte der Websites (`nalvo/api/`, `tessaro/kontakt.php`) erlauben Anfragen aus den Apps (CORS für `capacitor://localhost` und `https://localhost`).
- Datenschutzerklärungen beider Websites haben einen Abschnitt zu den Apps.
- Getestet mit nachgestellter App-Umgebung: alle Seiten und Dateien laden, Links funktionieren, Statusleiste wechselt mit dem Hell/Dunkel-Schalter, keine JavaScript-Fehler.
- **Nicht getestet:** auf echten Geräten und das Kompilieren. Für iOS braucht es einen Mac mit Xcode; das Android-SDK ließ sich in meiner Arbeitsumgebung nicht herunterladen.

## Was Sie brauchen

| | Apple App Store | Google Play |
|---|---|---|
| Konto | Apple Developer Program, 99 € pro Jahr | Google Play Console, einmalig 25 $ |
| Rechner | Mac mit aktueller Xcode-Version | Windows, Mac oder Linux mit Android Studio |
| Gerät zum Testen | iPhone (oder Simulator in Xcode) | Android-Handy (oder Emulator) |
| Sonst | Node.js 24 oder neuer | Node.js 24 oder neuer |

**Konten für Einzelunternehmer:** Bei Apple melden Sie sich als **Einzelperson** an (als Anbieter erscheint dann „Felix Docter“). Ein Organisationskonto setzt eine eingetragene juristische Person mit D-U-N-S-Nummer voraus.
Bei Google gilt für **neue private Entwicklerkonten**: Vor der Veröffentlichung muss die App mindestens **14 Tage in einem geschlossenen Test mit mindestens 12 Testern** laufen. Planen Sie dafür Zeit ein (Freunde, Kunden, Kollegen mit Android-Handy).
In der EU müssen Sie in beiden Stores angeben, ob Sie **Händler** im Sinne des Digital Services Act sind. Für ein Unternehmen ist das „ja“; Anschrift, Telefon und E-Mail werden dann im Store öffentlich angezeigt (wie im Impressum).

Die Bedingungen der Stores ändern sich regelmäßig. Prüfen Sie Preise und Fristen bei der Anmeldung.

## Schritt für Schritt

### 1. Vorbereiten (einmalig, auf Ihrem Rechner)

Den ganzen Ordner so ablegen, dass die Websites neben `apps/` liegen (wie im ZIP):

```
Projekt/
├── nalvo/
├── tessaro/
└── apps/
```

Dann im Terminal:

```bash
cd apps/nalvo-app
```

```bash
npm install
```

### 2. Domain (bereits eingetragen)

In `app.config.json` steht schon `"website": "https://ruftakt.de/"` bzw. `"https://tessaro-studio.de/"`. Mit `npm run build` bucht die Ruftakt-App echte Termine über `https://ruftakt.de/api/`, und die Tessaro-App sendet an `https://tessaro-studio.de/kontakt.php`.
**Deshalb `npm run build` erst ausführen, wenn beide Websites online und live geschaltet sind** (`HOSTING-ALL-INKL.md`, Schritt 4).

Zum Ausprobieren vorher gibt es `npm run build:vorschau`. Es ignoriert die Domain: Ruftakt zeigt Beispieltermine (Demo-Modus), und das Tessaro-Formular kann nicht senden.

### 3. App-Inhalt erzeugen

```bash
npm run build
```

Das kopiert die aktuelle Website nach `www/`, stellt Terminbuchung bzw. Formular auf Ihre Domain um und überträgt alles in die iOS- und Android-Projekte.

### 4. iOS: testen und hochladen (auf dem Mac)

```bash
npm run ios
```

Xcode öffnet sich. Dann:

1. Links das Projekt **App** wählen → Reiter **Signing & Capabilities** → bei **Team** Ihr Apple-Entwicklerkonto auswählen. „Automatically manage signing“ eingeschaltet lassen.
2. Oben ein iPhone oder einen Simulator wählen und auf ▶ klicken. Alles durchklicken, auch Hell/Dunkel, Termin buchen bzw. Anfrage senden.
3. In [App Store Connect](https://appstoreconnect.apple.com) unter **Apps → +** eine neue App anlegen: Bundle-ID `de.felixdocter.nalvo` (bzw. `de.felixdocter.tessaro`), Sprache Deutsch.
4. In Xcode oben **Any iOS Device (arm64)** wählen → Menü **Product → Archive** → im Fenster **Distribute App → App Store Connect → Upload**.
5. In App Store Connect: Texte und Screenshots aus `STORE-TEXTE.md` und `store/` eintragen, Datenschutz-Angaben ausfüllen, den Build auswählen, **Zur Prüfung einreichen**.

### 5. Android: testen und hochladen

```bash
npm run android
```

Android Studio öffnet sich (beim ersten Mal lädt es einige Minuten Komponenten nach). Dann:

1. Oben ein Gerät oder einen Emulator wählen und auf ▶ klicken. Alles durchklicken, auch die Zurück-Taste.
2. Menü **Build → Generate Signed App Bundle or APK → Android App Bundle**. Beim ersten Mal **Create new…** für einen neuen Schlüssel (Keystore).
   **Die Keystore-Datei und das Passwort sicher aufbewahren.** Ohne sie können Sie die App nie wieder aktualisieren.
3. Variante **release** wählen. Die Datei `app-release.aab` liegt danach in `android/app/release/`.
4. In der [Play Console](https://play.google.com/console) die App anlegen, im Bereich **Test → Geschlossener Test** die `.aab` hochladen, Tester einladen (siehe 14-Tage-Regel oben), Store-Eintrag und Datensicherheit aus `STORE-TEXTE.md` ausfüllen.
5. Nach dem Test **Produktion** beantragen.

## Wenn sich die Website ändert

Die Inhalte stecken **in** der App. Eine Änderung an der Website erscheint in der App erst mit einer neuen App-Version:

1. `npm run build`
2. Versionsnummer erhöhen:
   - iOS: in Xcode beim Projekt **App → General → Version** (z. B. 1.1) und **Build** (z. B. 2)
   - Android: in `android/app/build.gradle` `versionCode` um 1 erhöhen und `versionName` anpassen
3. Neu hochladen wie oben.

Rechtstexte, Preise und Termine lohnt es sich deshalb gleich in der Website zu pflegen und die App danach in einem Rutsch zu aktualisieren. Die freien Termine selbst kommen immer live vom Server.

## Risiko bei der Apple-Prüfung (Richtlinie 4.2)

Apple lehnt Apps ab, die „nur eine Website verpacken“. Dagegen spricht bei diesen Apps: Inhalte liegen lokal und funktionieren offline, eigener Startbildschirm, Statusleiste und Navigation sind angepasst, es gibt Funktionen über eine Broschüre hinaus (Sprechtest mit Sprachausgabe des Geräts, Terminbuchung mit Kalenderdatei; Stil-Wähler und Anfrage). Garantieren kann das niemand.
Falls Apple ablehnt, helfen meist echte Gerätefunktionen, zum Beispiel Mitteilungen bei Terminbestätigung, Kalender-Eintrag direkt aus der App oder ein Bereich für bestehende Kunden. Das lässt sich nachrüsten. Google Play ist hier deutlich weniger streng.

## Offene Punkte

1. **Domain**: eingetragen (ruftakt.de, tessaro-studio.de). `npm run build` erst nach dem Livegang der Websites.
2. **Bundle-ID bestätigen:** `de.felixdocter.nalvo` und `de.felixdocter.tessaro`. Nach dem ersten Upload lässt sie sich nicht mehr ändern. Wenn Sie lieber z. B. `de.nalvo.app` möchten, vor dem ersten Upload ändern in: `capacitor.config.json` (`appId`), Xcode (**Signing & Capabilities → Bundle Identifier**), `android/app/build.gradle` (`applicationId` und `namespace`) und `android/app/src/main/res/values/strings.xml`. Bei Android muss dann zusätzlich der Java-Ordner `android/app/src/main/java/de/felixdocter/...` umbenannt werden; einfacher ist es, `android/` zu löschen und mit `npx cap add android` neu anzulegen, danach `npm run icons`.
3. **Support- und Datenschutz-URL** in den Stores (brauchen die Domain).
4. **Datenschutz-Angaben** in beiden Stores mit dem tatsächlichen Hosting abgleichen; anwaltliche Prüfung wie bei der Website.
5. **Tester** für den geschlossenen Test bei Google organisieren (12 Personen, 14 Tage).
