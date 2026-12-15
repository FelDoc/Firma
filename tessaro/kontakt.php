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
    // und höchstens so viele Anfragen pro Stunde insgesamt (Schutz vor Massen-Missbrauch über viele Verbindungen)
    'max_total_per_hour' => 20,

    'packages' => ['Noch unsicher', 'Start', 'Business', 'Premium'],

    // Die Apps (iOS/Android) dürfen das Formular senden. Nicht ändern, außer die App-Konfiguration ändert sich.
    'app_origins' => ['capacitor://localhost', 'https://localhost'],
];
// ---------- Ende der Einstellungen ----------

date_default_timezone_set('Europe/Berlin');
header_remove('X-Powered-By');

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

// Nur Absendungen von dieser Website oder aus den Apps annehmen: Browser schicken bei POST immer ihre Herkunft (Origin) mit.
// So kann ein Formular auf einer fremden Seite die Besucher dieser Seite nicht als Absender benutzen (CSRF).
if ($origin !== '' && !in_array($origin, $CFG['app_origins'], true)
    && strtolower(preg_replace('#^https?://#i', '', $origin)) !== strtolower($_SERVER['HTTP_HOST'] ?? '')) {
    respond(false, 'Die Anfrage kam nicht von dieser Website.', 403);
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

// Spam-Limit: höchstens max_per_hour Anfragen pro Verbindung und max_total_per_hour insgesamt.
// Gespeichert wird nur ein Hash (HMAC mit zufälligem Geheimwert) der IP-Adresse bzw. bei IPv6 ihres /64-Netzes, für eine Stunde,
// in kontakt-daten/limit.php (über den Browser nicht abrufbar). Lässt sich die Datei nicht sperren, wird nichts gesendet.
function ip_key(string $ip): string {
    $bin = @inet_pton($ip);
    if ($bin === false) return 'x:' . $ip;
    if (strlen($bin) === 16 && substr($bin, 0, 12) === str_repeat("\0", 10) . "\xff\xff") return 'v4:' . inet_ntop(substr($bin, 12));
    if (strlen($bin) === 16) return 'v6:' . bin2hex(substr($bin, 0, 8));
    return 'v4:' . $ip;
}
$rateDir = __DIR__ . '/kontakt-daten';
if (!is_dir($rateDir)) @mkdir($rateDir, 0750, true);
$rateHead = "<?php http_response_code(404); exit; ?>\n";
$fh = @fopen($rateDir . '/limit.php', 'c+');
if (!$fh || !flock($fh, LOCK_EX)) {
    if ($fh) fclose($fh);
    respond(false, 'Das Formular ist gerade nicht erreichbar. Bitte schreiben Sie mir direkt an ' . $CFG['owner_email'] . '.', 503);
}
$raw = (string) stream_get_contents($fh);
if (strpos($raw, $rateHead) === 0) $raw = substr($raw, strlen($rateHead));
$rate = json_decode($raw, true);
if (!is_array($rate)) $rate = [];
if (!is_string($rate['salt'] ?? null) || strlen($rate['salt']) < 32) $rate['salt'] = bin2hex(random_bytes(32));
$hourAgo = time() - 3600;
$list = array_values(array_filter(is_array($rate['list'] ?? null) ? $rate['list'] : [], function ($r) use ($hourAgo) { return is_array($r) && ($r['t'] ?? 0) > $hourAgo; }));
$ipHash = hash_hmac('sha256', ip_key($_SERVER['REMOTE_ADDR'] ?? ''), $rate['salt']);
$count = 0;
foreach ($list as $r) if (($r['ip'] ?? '') === $ipHash) $count++;
$limitMsg = '';
if ($count >= $CFG['max_per_hour']) $limitMsg = 'Zu viele Anfragen in kurzer Zeit. Bitte schreiben Sie mir direkt eine E-Mail.';
elseif (count($list) >= $CFG['max_total_per_hour']) $limitMsg = 'Gerade kommen sehr viele Anfragen an. Bitte schreiben Sie mir direkt an ' . $CFG['owner_email'] . '.';
else $list[] = ['ip' => $ipHash, 't' => time()];
$rate['list'] = $list;
ftruncate($fh, 0); rewind($fh); fwrite($fh, $rateHead . json_encode($rate)); fflush($fh);
flock($fh, LOCK_UN); fclose($fh);
if ($limitMsg !== '') respond(false, $limitMsg, 429);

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
// Ohne Name, Unternehmen und Nachricht: Die Bestätigung geht an eine Adresse, die jeder eintragen kann, und darf daher
// keinen fremden Text weitertragen (sonst ließe sich das Formular für Spam und Phishing an beliebige Adressen nutzen).
$textCustomer = "Guten Tag,\n\n"
    . "vielen Dank für Ihre Anfrage bei {$CFG['brand']}. Sie ist bei mir angekommen.\n"
    . "Ich melde mich werktags innerhalb von 24 Stunden, um ein kostenloses Erstgespräch zu vereinbaren.\n\n"
    . "Sie haben keine Anfrage gestellt? Dann hat jemand Ihre Adresse eingetragen; bitte ignorieren Sie diese E-Mail einfach.\n\n"
    . "Viele Grüße\n{$CFG['owner_name']}\n{$CFG['brand']} · Haidstraße 5 · 63856 Bessenbach\n";
send_mail($CFG, $in['email'], 'Ihre Anfrage bei ' . $CFG['brand'], $textCustomer, $CFG['owner_email']);

respond(true);
