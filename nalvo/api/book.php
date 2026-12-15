<?php
/* Ruftakt – Termin buchen.
   Erwartet POST mit JSON: slot, name, email, phone, topic, message, consent, business, website, elapsed
   (business = Bestätigung, als Unternehmer zu buchen; Pflicht, da sich das Angebot nur an Unternehmer richtet)
   Antwort: {ok:true} oder {ok:false, message}; Status 409, wenn der Termin schon vergeben ist. */
require __DIR__ . '/lib.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') nalvo_json(['ok' => false, 'message' => 'Nur POST erlaubt.'], 405);
// Nur JSON annehmen: Ein Browser auf einer fremden Seite muss dafür vorher nachfragen (CORS), und das erlaubt lib.php
// nur den Apps. Zusätzlich fremde Herkunft ablehnen. Zusammen verhindert das Buchungen über fremde Websites (CSRF).
if (stripos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== 0) nalvo_json(['ok' => false, 'message' => 'Ungültige Anfrage.'], 415);
nalvo_check_origin();

$raw = file_get_contents('php://input', false, null, 0, 20000);
$in = json_decode($raw ?: '', true);
if (!is_array($in)) nalvo_json(['ok' => false, 'message' => 'Ungültige Anfrage.'], 400);

$clean = function ($v, int $max) {
    $v = is_string($v) ? trim($v) : '';
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    return mb_substr($v, 0, $max, 'UTF-8');
};
$oneLine = function ($v) { return str_replace(["\r", "\n"], ' ', $v); };

$b = [
    'name'    => $oneLine($clean($in['name'] ?? '', 80)),
    'email'   => $oneLine($clean($in['email'] ?? '', 120)),
    'phone'   => $oneLine($clean($in['phone'] ?? '', 40)),
    'topic'   => $oneLine($clean($in['topic'] ?? '', 80)),
    'message' => $clean($in['message'] ?? '', 1000),
    'business' => ($in['business'] ?? false) === true,
];
$slot = is_string($in['slot'] ?? null) ? $in['slot'] : '';

// Spam: Honeypot ausgefüllt → so tun, als wäre alles gut, aber nichts speichern
if (!empty($in['website'])) nalvo_json(['ok' => true]);
if ((int)($in['elapsed'] ?? 0) < (int)$CFG['min_elapsed_ms']) nalvo_json(['ok' => false, 'message' => 'Bitte versuchen Sie es in ein paar Sekunden noch einmal.'], 429);

if (!preg_match('/^\d{4}-\d{2}-\d{2}_\d{2}:\d{2}$/', $slot)) nalvo_json(['ok' => false, 'message' => 'Bitte wählen Sie einen Termin.'], 400);
if (mb_strlen($b['name']) < 2) nalvo_json(['ok' => false, 'message' => 'Bitte geben Sie Ihren Namen an.'], 400);
if (!filter_var($b['email'], FILTER_VALIDATE_EMAIL)) nalvo_json(['ok' => false, 'message' => 'Bitte geben Sie eine gültige E-Mail-Adresse an.'], 400);
if (!$b['business']) nalvo_json(['ok' => false, 'message' => 'Unser Angebot richtet sich nur an Unternehmer. Bitte bestätigen Sie, dass Sie als Unternehmer buchen.'], 400);
if (($in['consent'] ?? false) !== true) nalvo_json(['ok' => false, 'message' => 'Bitte bestätigen Sie die Datenschutzhinweise.'], 400);
if (!in_array($b['topic'], $CFG['topics'], true)) $b['topic'] = $CFG['topics'][0] ?? 'Erstgespräch';

$ipKey = nalvo_ip_key($_SERVER['REMOTE_ADDR'] ?? '');
$netKey = nalvo_net_key($_SERVER['REMOTE_ADDR'] ?? '');

try {
    $result = nalvo_with_store(function (array &$store) use ($slot, $b, $ipKey, $netKey, $CFG) {
        $ipHash = hash_hmac('sha256', $ipKey, $store['salt']);
        $netHash = hash_hmac('sha256', $netKey, $store['salt']);
        $count = 0;
        foreach ($store['recent'] as $r) if (($r['ip'] ?? '') === $ipHash) $count++;
        if ($count >= (int)$CFG['max_per_hour']) return ['status' => 429];
        $status = nalvo_slot_status($store, $slot);
        if ($status === null) return ['status' => 400];
        if ($status !== 'free') return ['status' => 409];
        // Gegen das Zubuchen des ganzen Kalenders: höchstens ein offener Termin pro E-Mail-Adresse und
        // höchstens max_per_net_per_day Buchungen pro Netz (IPv4 /24, IPv6 /48) in 24 Stunden.
        // Bewusst keine Grenze für alle zusammen: Die könnte ein Angreifer ausschöpfen und so alle anderen aussperren.
        $now = date('Y-m-d_H:i');
        $email = nalvo_email_key($b['email']);
        foreach ($store['bookings'] as $key => $bk) {
            if ($key >= $now && nalvo_email_key((string)($bk['email'] ?? '')) === $email) return ['status' => 'dup'];
        }
        $netCount = 0;
        foreach ($store['daily'] as $r) if (($r['n'] ?? '') === $netHash) $netCount++;
        if ($netCount >= (int)($CFG['max_per_net_per_day'] ?? 5)) return ['status' => 'net'];
        $store['bookings'][$slot] = $b + ['created' => date('c')];
        $store['recent'][] = ['ip' => $ipHash, 't' => time()];
        $store['daily'][] = ['n' => $netHash, 't' => time()];
        return ['status' => 200];
    });
} catch (Throwable $e) {
    nalvo_json(['ok' => false, 'message' => 'Die Buchung konnte gerade nicht gespeichert werden. Bitte schreiben Sie uns eine E-Mail.'], 500);
}

if ($result['status'] === 409) nalvo_json(['ok' => false, 'message' => 'Dieser Termin ist leider gerade vergeben worden. Bitte wählen Sie einen anderen.'], 409);
if ($result['status'] === 429) nalvo_json(['ok' => false, 'message' => 'Zu viele Buchungen in kurzer Zeit. Bitte schreiben Sie uns eine E-Mail.'], 429);
if ($result['status'] === 'dup') nalvo_json(['ok' => false, 'message' => 'Für diese E-Mail-Adresse ist schon ein Termin gebucht. Zum Verschieben antworten Sie bitte einfach auf die Bestätigungsmail.'], 409);
if ($result['status'] === 'net') nalvo_json(['ok' => false, 'message' => 'Aus Ihrem Netzwerk wurden heute schon mehrere Termine gebucht. Bitte schreiben Sie uns eine E-Mail.'], 429);
if ($result['status'] === 400) nalvo_json(['ok' => false, 'message' => 'Dieser Termin ist nicht buchbar. Bitte wählen Sie einen anderen.'], 400);

$label = nalvo_label($slot);
$brand = $CFG['brand'];

// Bestätigung an den Kunden
// Ohne Name und Nachricht: Die Bestätigung geht an eine Adresse, die jeder eintragen kann, und darf daher
// keinen fremden Text weitertragen (sonst ließe sich das Formular für Spam an beliebige Adressen nutzen).
$textCustomer = "Guten Tag,\n\n"
    . "vielen Dank für Ihre Buchung. Ihr Beratungstermin mit $brand ist eingetragen:\n\n"
    . "Termin: $label\nThema: {$b['topic']}\n\n"
    . "Im Anhang finden Sie den Termin als Kalenderdatei. Wenn Sie den Termin verschieben möchten, antworten Sie einfach auf diese E-Mail.\n\n"
    . "Viele Grüße\n{$CFG['owner_name']}\n$brand\n";
nalvo_mail($b['email'], "Ihr Beratungstermin am $label", $textCustomer, nalvo_ics($slot, $b, false), $CFG['owner_email']);

// Benachrichtigung an Ruftakt
$textOwner = "Neue Buchung über die Website:\n\n"
    . "Termin: $label\nName: {$b['name']}\nE-Mail: {$b['email']}\nTelefon: " . ($b['phone'] ?: '-') . "\n"
    . "Thema: {$b['topic']}\nAls Unternehmer bestätigt: ja\nNachricht:\n" . ($b['message'] ?: '-') . "\n";
nalvo_mail($CFG['owner_email'], "Neue Buchung: {$b['name']}, $label", $textOwner, nalvo_ics($slot, $b, true), $b['email']);

nalvo_json(['ok' => true]);
