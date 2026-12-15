<?php
/*
  Ruftakt – Einstellungen der Terminbuchung
  =======================================
  Diese Datei nach Bedarf anpassen. Sie wird von slots.php und book.php geladen
  und ist über den Browser nicht abrufbar (siehe .htaccess).
*/
return [
    // Zeitzone für alle Termine
    'timezone' => 'Europe/Berlin',

    // Wer bekommt die Buchungsbenachrichtigung?
    'owner_email' => 'felixdocter@icloud.com',
    'owner_name'  => 'Felix Docter',
    'brand'       => 'Ruftakt',

    // Absenderadresse der E-Mails. Sie sollte zur Domain der Website gehören,
    // sonst landen die Mails oft im Spam (z. B. 'termine@ruftakt.de').
    // Leer lassen = automatisch "noreply@<Domain der Website>".
    'from_email' => '',

    // Wochentage mit Terminen: 1 = Montag … 7 = Sonntag
    'weekdays' => [1, 2, 3, 4, 5],

    // Startzeiten der Termine (HH:MM)
    'times' => ['09:00', '10:00', '11:00', '13:00', '14:00', '15:00', '16:00'],

    // Dauer eines Termins in Minuten (für den Kalendereintrag)
    'duration_minutes' => 45,

    // Wie viele Tage im Voraus buchbar (ab heute gezählt, Kalendertage)
    'days_ahead' => 14,

    // Mindestvorlauf in Stunden: kürzerfristige Termine werden nicht angeboten
    'min_notice_hours' => 12,

    // Gesperrte Tage (Urlaub, Feiertage), Format JJJJ-MM-TT
    'blocked_dates' => [
        '2026-12-24', '2026-12-25', '2026-12-26', '2026-12-31',
        '2027-01-01', '2027-01-06',
    ],

    // Einzelne gesperrte Termine, Format JJJJ-MM-TT_HH:MM, z. B. '2027-01-12_10:00'
    'blocked_slots' => [],

    // Themen in der Auswahlliste
    'topics' => ['Erstgespräch', 'Demo der KI-Telefonie', 'E-Mail-Automatisierung', 'Sonstiges'],

    // Ort im Kalendereintrag (z. B. 'Telefon' oder ein Videolink). Leer = kein Ort.
    'location' => '',

    // Buchungen werden so viele Tage nach dem Termin gelöscht (siehe Datenschutzerklärung)
    'retention_days' => 90,

    // Schutz vor Spam: Mindestzeit in Millisekunden zwischen Seitenaufruf und Absenden,
    // und höchstens so viele Buchungen pro Stunde von derselben Verbindung
    'min_elapsed_ms' => 3000,
    'max_per_hour'   => 5,

    // Höchstens so viele Buchungen in 24 Stunden aus demselben Netz (IPv4 /24, IPv6 /48),
    // damit niemand den Kalender zubucht; dazu höchstens ein offener Termin pro E-Mail-Adresse
    'max_per_net_per_day' => 5,

    // Die Apps (iOS/Android) dürfen die Termine abrufen und buchen. Nicht ändern, außer die App-Konfiguration ändert sich.
    'app_origins' => ['capacitor://localhost', 'https://localhost'],
];
