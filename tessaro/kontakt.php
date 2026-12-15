<?php
/*
  Tessaro – Anfrageformular (kontakt/index.html sendet hierher)
  =============================================================
  Prüft die Angaben, filtert Spam (verstecktes Feld + Mindestzeit + Limit pro Stunde),
  schickt die Anfrage an Felix und eine Eingangsbestätigung an den Absender.

  Antwort:
  - mit JavaScript (Accept: application/json): {ok:true} oder {ok:false, message}
  - ohne JavaScript: Weiterleitung zurück auf kontakt/?gesendet=1 bzw. kontakt/?fehler=1
*/

// ---------- Einstellungen ----------
$CFG = [
    // Empfänger der Anfragen
    'owner_email' => 'felixdocter@icloud.com',
    'owner_name'  => 'Felix Docter',
    'brand'       => 'Tessaro',

    // Absenderadresse der E-Mails. Sie sollte zur Domain der Website gehören,
    // sonst landen die Mails oft im Spam (z. B. 'anfrage@tessaro-studio.de').
    // Leer lassen = automatisch "noreply@<Domain der Website>".
    'from_email' => '',

    // Spam-Schutz: Mindestzeit (Millisekunden) zwischen Seitenaufruf und Absenden,
    // höchstens so viele Anfragen pro Stunde von derselben Verbindung
    'min_elapsed_ms' => 3000,
    'max_per_hour'   => 5,

    'packages' => ['Noch unsicher', 'Start', 'Business', 'Premium'],

    // Die Apps (iOS/Android) dürfen das Formular senden. Nicht ändern, außer die App-Konfiguration ändert sich.
    'app_origins' => ['capacitor://localhost', 'https://localhost'],
];
// ---------- Ende der Einstellungen ----------

date_default_timezone_set('Europe/Berlin');

// Zugriff aus den Apps erlauben
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && in_array($origin, $CFG['app_origins'], true)) {
    header('Access-Control-Allow-Origin: ' . $origin);
    header('Vary: Origin');
    header('Access-Control-Allow-Methods: POST, OPTIONS');
    header('Access-Control-Allow-Headers: Content-Type, Accept');
    header('Access-Control-Max-Age: 86400');
}
if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') { http_response_code(204); exit; }

$wantsJson = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;

function respond(bool $ok, string $message = '', int $status = 200): void {
    global $wantsJson;
    if ($wantsJson) {
        http_response_code($status);
        header('Content-Type: application/json; charset=utf-8');
        header('Cache-Control: no-store');
        header('X-Content-Type-Options: nosniff');
        echo json_encode($ok ? ['ok' => true] : ['ok' => false, 'message' => $message], JSON_UNESCAPED_UNICODE);
    } else {
        header('Location: kontakt/' . ($ok ? '?gesendet=1#gesendet' : '?fehler=1#fehler'), true, 303);
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: kontakt/', true, 303);
    exit;
}

$clean = function ($v, int $max): string {
    $v = is_string($v) ? trim($v) : '';
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    return mb_substr($v, 0, $max, 'UTF-8');
};
$oneLine = function (string $v): string { return trim(str_replace(["\r", "\n"], ' ', $v)); };

$in = [
    'name'    => $oneLine($clean($_POST['name'] ?? '', 80)),
    'company' => $oneLine($clean($_POST['company'] ?? '', 120)),
    'email'   => $oneLine($clean($_POST['email'] ?? '', 120)),
    'phone'   => $oneLine($clean($_POST['phone'] ?? '', 40)),
    'package' => $oneLine($clean($_POST['package'] ?? '', 40)),
    'message' => $clean($_POST['message'] ?? '', 3000),
];

// Honeypot ausgefüllt: so tun, als wäre alles gut, aber nichts senden
if (!empty($_POST['website'])) respond(true);

// Mindestzeit zwischen Seitenaufruf und Absenden (wird vom JavaScript als "elapsed" mitgeschickt)
if (isset($_POST['elapsed']) && (int)$_POST['elapsed'] < $CFG['min_elapsed_ms']) {
    respond(false, 'Bitte versuchen Sie es in ein paar Sekunden noch einmal.', 429);
}

if (mb_strlen($in['name']) < 2) respond(false, 'Bitte geben Sie Ihren Namen an (mindestens 2 Zeichen).', 400);
$company = $in['company'] !== '' ? $in['company'] : '(keine Angabe)'; // Feld ist optional
if (!filter_var($in['email'], FILTER_VALIDATE_EMAIL)) respond(false, 'Bitte geben Sie eine vollständige E-Mail-Adresse an, zum Beispiel name@firma.de.', 400);
if (mb_strlen($in['message']) < 10) respond(false, 'Bitte beschreiben Sie Ihr Projekt in ein paar Worten (mindestens 10 Zeichen).', 400);
if (($_POST['business'] ?? '') !== '1') respond(false, 'Mein Angebot richtet sich nur an Unternehmer. Bitte bestätigen Sie, dass Sie als Unternehmer anfragen.', 400);
if (($_POST['consent'] ?? '') !== '1') respond(false, 'Bitte setzen Sie das Häkchen bei den Datenschutzhinweisen.', 400);
if (!in_array($in['package'], $CFG['packages'], true)) $in['package'] = 'Noch unsicher';

// Limit pro Stunde (nur ein Hash der IP-Adresse, keine Klartext-Speicherung, Datei im Temp-Ordner)
$rateFile = rtrim(sys_get_temp_dir(), '/\\') . '/tessaro-kontakt-' . md5(__DIR__) . '.json';
$ipHash = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . date('Y-m-d'));
$fh = @fopen($rateFile, 'c+');
if ($fh && flock($fh, LOCK_EX)) {
    $list = json_decode(stream_get_contents($fh) ?: '[]', true);
    if (!is_array($list)) $list = [];
    $hourAgo = time() - 3600;
    $list = array_values(array_filter($list, function ($r) use ($hourAgo) { return ($r['t'] ?? 0) > $hourAgo; }));
    $count = 0;
    foreach ($list as $r) if (($r['ip'] ?? '') === $ipHash) $count++;
    if ($count >= $CFG['max_per_hour']) {
        flock($fh, LOCK_UN); fclose($fh);
        respond(false, 'Zu viele Anfragen in kurzer Zeit. Bitte schreiben Sie mir direkt eine E-Mail.', 429);
    }
    $list[] = ['ip' => $ipHash, 't' => time()];
    ftruncate($fh, 0); rewind($fh); fwrite($fh, json_encode($list));
    flock($fh, LOCK_UN);
}
if ($fh) fclose($fh);

function from_email(array $cfg): string {
    if (!empty($cfg['from_email'])) return $cfg['from_email'];
    $host = preg_replace('/^www\./', '', strtolower(explode(':', $_SERVER['HTTP_HOST'] ?? 'localhost')[0]));
    $host = preg_replace('/[^a-z0-9.\-]/', '', $host);
    return 'noreply@' . ($host ?: 'localhost');
}

function send_mail(array $cfg, string $to, string $subject, string $text, string $replyTo = ''): bool {
    $from = from_email($cfg);
    $headers = [
        'From: ' . mb_encode_mimeheader($cfg['brand'], 'UTF-8') . ' <' . $from . '>',
        'MIME-Version: 1.0',
        'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: base64',
    ];
    if ($replyTo && filter_var($replyTo, FILTER_VALIDATE_EMAIL)) $headers[] = 'Reply-To: ' . $replyTo;
    $subjectEnc = mb_encode_mimeheader($subject, 'UTF-8', 'B', "\r\n");
    return @mail($to, $subjectEnc, chunk_split(base64_encode($text)), implode("\r\n", $headers), '-f' . $from);
}

// 1) Anfrage an Felix
$textOwner = "Neue Anfrage über tessaro (Kontaktformular):\n\n"
    . "Name: {$in['name']}\n"
    . "Als Unternehmer bestätigt: ja\n"
    . "Unternehmen: {$company}\n"
    . "E-Mail: {$in['email']}\n"
    . "Telefon: " . ($in['phone'] ?: '-') . "\n"
    . "Paket: {$in['package']}\n\n"
    . "Nachricht:\n{$in['message']}\n\n"
    . "Eingegangen am " . date('d.m.Y \u\m H:i') . " Uhr.\n";
$sentOwner = send_mail($CFG, $CFG['owner_email'], 'Neue Anfrage: ' . $in['name'] . ($in['company'] !== '' ? ', ' . $in['company'] : ''), $textOwner, $in['email']);

if (!$sentOwner) respond(false, 'Die Anfrage konnte gerade nicht gesendet werden. Bitte schreiben Sie mir direkt an ' . $CFG['owner_email'] . '.', 500);

// 2) Eingangsbestätigung an den Absender
$textCustomer = "Guten Tag {$in['name']},\n\n"
    . "vielen Dank für Ihre Anfrage bei {$CFG['brand']}. Sie ist bei mir angekommen.\n"
    . "Ich melde mich werktags innerhalb von 24 Stunden, um ein kostenloses Erstgespräch zu vereinbaren.\n\n"
    . "Ihre Angaben:\n"
    . "Unternehmen: {$company}\n"
    . "Paket: {$in['package']}\n"
    . "Nachricht:\n{$in['message']}\n\n"
    . "Viele Grüße\n{$CFG['owner_name']}\n{$CFG['brand']} · Haidstraße 5 · 63856 Bessenbach\n";
send_mail($CFG, $in['email'], 'Ihre Anfrage bei ' . $CFG['brand'], $textCustomer, $CFG['owner_email']);

respond(true);
