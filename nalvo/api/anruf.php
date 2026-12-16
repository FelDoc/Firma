<?php
/* Ruftakt – Gesprächsnotiz per E-Mail nach jedem Anruf des KI-Telefonassistenten (Vapi).

   Vapi schickt nach Gesprächsende einen „end-of-call-report“ an diese Adresse (Server URL in Vapi:
   https://ruftakt.de/api/anruf.php). Das Skript prüft das gemeinsame Geheimnis im Kopf „X-Vapi-Secret“
   und schickt die Notiz an owner_email aus config.php. Andere Ereignisse werden mit 200 quittiert und ignoriert.

   Geheimnis: Datei api/anruf-geheimnis.php (nicht im Repository, siehe werkzeuge/telefon/ANLEITUNG.md)
   mit dem Inhalt  <?php return 'langer-zufaelliger-wert';  – derselbe Wert steht in Vapi beim Server-URL-Geheimnis.
   Ohne diese Datei nimmt das Skript nichts an (403). Es speichert nichts auf dem Server. */

declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
header_remove('X-Powered-By');

function antwort(int $status, array $daten): void {
    http_response_code($status);
    echo json_encode($daten, JSON_UNESCAPED_UNICODE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') antwort(405, ['ok' => false]);

$geheimnisDatei = __DIR__ . '/anruf-geheimnis.php';
$geheimnis = is_file($geheimnisDatei) ? (string) (require $geheimnisDatei) : '';
$gesendet = (string) ($_SERVER['HTTP_X_VAPI_SECRET'] ?? '');
if (strlen($geheimnis) < 24 || !hash_equals($geheimnis, $gesendet)) antwort(403, ['ok' => false]);

$roh = file_get_contents('php://input', false, null, 0, 2000000);
$daten = json_decode($roh ?: '', true);
$nachricht = is_array($daten) ? ($daten['message'] ?? null) : null;
if (!is_array($nachricht)) antwort(400, ['ok' => false]);
if (($nachricht['type'] ?? '') !== 'end-of-call-report') antwort(200, ['ok' => true, 'ignoriert' => true]);

$CFG = require __DIR__ . '/config.php';
date_default_timezone_set($CFG['timezone'] ?? 'Europe/Berlin');

/** Nur Texte übernehmen (andere Datentypen würden PHP-Warnungen mit Serverpfad auslösen). */
function text($v): string { return is_string($v) ? $v : ''; }

$anruf = is_array($nachricht['call'] ?? null) ? $nachricht['call'] : [];
$kunde = is_array($anruf['customer'] ?? null) ? $anruf['customer'] : [];
// Die Rufnummer kann der Anrufer fälschen: nur Ziffern, +, Leerzeichen und Bindestrich übernehmen
$nummer = substr(trim(preg_replace('/[^0-9+ \-]/', '', text($kunde['number'] ?? '')) ?? ''), 0, 32) ?: 'unterdrückt';
$beginn = strtotime(text($nachricht['startedAt'] ?? $anruf['startedAt'] ?? '')) ?: time();
$ende = strtotime(text($nachricht['endedAt'] ?? $anruf['endedAt'] ?? '')) ?: $beginn;
$dauer = max(0, $ende - $beginn);
$grund = text($nachricht['endedReason'] ?? $anruf['endedReason'] ?? '');
$weitergeleitet = stripos($grund, 'forward') !== false || stripos($grund, 'transfer') !== false;

$analyse = is_array($nachricht['analysis'] ?? null) ? $nachricht['analysis'] : [];
$zusammenfassung = trim(text($analyse['summary'] ?? ''));
$artefakt = is_array($nachricht['artifact'] ?? null) ? $nachricht['artifact'] : [];
$verlauf = trim(text($artefakt['transcript'] ?? $nachricht['transcript'] ?? ''));
// Sprecher auf Deutsch benennen und Länge begrenzen
$verlauf = preg_replace(['/^AI:/m', '/^User:/m', '/^Assistant:/m'], ['Assistent:', 'Anrufer:', 'Assistent:'], $verlauf) ?? $verlauf;
if (mb_strlen($verlauf) > 20000) $verlauf = mb_substr($verlauf, 0, 20000) . "\n[gekürzt]";

$zeilen = [
    'Neuer Anruf beim KI-Telefonassistenten',
    '',
    'Zeit:       ' . date('d.m.Y, H:i', $beginn) . ' Uhr',
    'Dauer:      ' . intdiv($dauer, 60) . ' min ' . ($dauer % 60) . ' s',
    'Rufnummer:  ' . $nummer,
    'Verbunden:  ' . ($weitergeleitet ? 'ja, an die Ansprechperson durchgestellt' : 'nein'),
];
if ($zusammenfassung !== '') { $zeilen[] = ''; $zeilen[] = 'Zusammenfassung:'; $zeilen[] = $zusammenfassung; }
$zeilen[] = '';
$zeilen[] = 'Gesprächsverlauf (Transkript, keine Tonaufnahme):';
$zeilen[] = $verlauf !== '' ? $verlauf : '(kein Transkript übermittelt)';
$zeilen[] = '';
$zeilen[] = '—';
$zeilen[] = 'Automatisch erstellt von Ruftakt. Bitte den Anrufer zurückrufen bzw. die Notiz ins CRM übernehmen.';
$text = implode("\n", $zeilen);

$betreff = ($weitergeleitet ? 'Dringend (durchgestellt): ' : 'Anrufnotiz: ') . $nummer . ', ' . date('d.m. H:i', $beginn);
$von = !empty($CFG['from_email']) ? $CFG['from_email']
    // Nur zulässige Host-Zeichen: Leerzeichen würden sonst zusätzliche Argumente an das Mailprogramm (-f …) einschleusen
    : 'noreply@' . (preg_replace(['/^www\./i', '/:\d+$/', '/[^a-z0-9.\-]/'], '', strtolower($_SERVER['HTTP_HOST'] ?? 'localhost')) ?: 'localhost');
$kopf = [
    'From: ' . mb_encode_mimeheader((string) ($CFG['brand'] ?? 'Ruftakt'), 'UTF-8') . ' <' . $von . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: base64',
];
$ok = @mail((string) $CFG['owner_email'], mb_encode_mimeheader($betreff, 'UTF-8', 'B', "\r\n"),
    chunk_split(base64_encode($text)), implode("\r\n", $kopf), '-f' . $von);

antwort($ok ? 200 : 500, ['ok' => $ok]);
