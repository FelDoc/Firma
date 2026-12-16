<?php
/*
  Ruftakt – Einstellungen der E-Mail-Automatisierung (Vorlage)
  ===========================================================
  Diese Datei kopieren und als postfach-config.php im selben Ordner speichern. Nur die Kopie bekommt das Passwort;
  sie ist über den Browser gesperrt (.htaccess) und kommt nicht ins Repository (.gitignore).
  Anleitung: werkzeuge/postfach/ANLEITUNG.md

  Für die üblichen Anbieter reichen 'email', 'passwort' und 'schluessel'. Der IMAP-Server wird aus der Domain abgeleitet:
    icloud.com, me.com, mac.com     → imap.mail.me.com:993
    gmail.com, googlemail.com       → imap.gmail.com:993
    gmx.de, gmx.net                 → imap.gmx.net:993
    web.de                          → imap.web.de:993
    t-online.de                     → secureimap.t-online.de:993
    outlook.com, hotmail.com, live.com → outlook.office365.com:993
    yahoo.com, yahoo.de             → imap.mail.yahoo.com:993
    ionos.de, 1und1.de, online.de   → imap.ionos.de:993
  Eigene Domain (z. B. info@ruftakt.de bei ALL-INKL): 'imap_host' unten eintragen, bei ALL-INKL den Servernamen
  aus dem KAS (w0xxxxxx.kasserver.com), Port 993.
*/
return [
    // Postfach, das gelesen wird. An diese Adresse geht auch die Übersicht.
    'email' => 'felixdocter@icloud.com',

    // App-spezifisches Passwort (NICHT das normale Kontopasswort):
    //   iCloud:  account.apple.com → Anmeldung und Sicherheit → App-spezifische Passwörter → „+“
    //   Gmail:   2-Faktor-Authentifizierung einschalten, dann myaccount.google.com → Sicherheit → App-Passwörter
    //   GMX/WEB.DE: Einstellungen → POP3/IMAP-Abruf erlauben; bei 2-Faktor ein Anwendungspasswort anlegen
    //   Outlook/Hotmail: account.microsoft.com → Sicherheit → App-Kennwörter (nur mit 2-Faktor; IMAP kann
    //            bei manchen Konten nur noch mit OAuth gehen, dann funktioniert dieses Programm dort nicht)
    //   ALL-INKL: Passwort des Postfachs aus dem KAS
    'passwort' => '',

    // Langer Zufallswert für den Cronjob-Aufruf ?schluessel=… (mindestens 16 Zeichen, z. B. 32 Zeichen aus einem
    // Passwortgenerator, nur Buchstaben und Ziffern). Leer = Aufruf über die Website ist gesperrt, nur Kommandozeile.
    'schluessel' => '',

    // Absender der Entwürfe und Unterschrift
    'absender_name' => 'Felix Docter',
    'signatur' => "Mit freundlichen Grüßen\nFelix Docter",

    // Ungelesene E-Mails der letzten so vielen Tage ansehen
    'tage' => 7,

    // Antwortentwürfe im Entwürfe-Ordner anlegen (werden nie automatisch gesendet)
    'entwuerfe_anlegen' => true,

    // Dringende E-Mails (Wasserschaden, Notfall, „heute noch“ …) im Posteingang mit Fähnchen markieren
    'dringende_markieren' => true,

    // Nach jedem Lauf mit neuen E-Mails eine Übersicht schicken
    'uebersicht_senden' => true,

    // ---- Optional ---------------------------------------------------------------------------------------
    // 'imap_host' => 'w0xxxxxx.kasserver.com',   // nötig bei eigener Domain
    // 'imap_port' => 993,
    // 'imap_benutzer' => '',                     // nur falls der Anmeldename nicht die E-Mail-Adresse ist
    // 'tls' => true,                             // false NUR für Tests mit imap_host 127.0.0.1/localhost
    // 'uebersicht_an' => '',                     // andere Empfängeradresse für die Übersicht
    // 'uebersicht_von' => 'postfach@ruftakt.de', // Absender der Übersicht (Standard: noreply@<Domain der Website>)
    // 'max_pro_lauf' => 40,                      // höchstens so viele E-Mails je Lauf, der Rest folgt im nächsten
];
