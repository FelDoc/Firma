<?php
/* Ruftakt – Termin buchen.
   Erwartet POST mit JSON: slot, name, email, phone, topic, message, consent, business, website, elapsed
   (business = Bestätigung, als Unternehmer zu buchen; Pflicht, da sich das Angebot nur an Unternehmer richtet)
   Antwort: {ok:true} oder {ok:false, message}; Status 409, wenn der Termin schon vergeben ist. */
require __DIR__ . '/lib.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') nalvo_json(['ok' => false, 'message' => 'Nur POST erlaubt.'], 405);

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

$ipHash = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . date('Y-m-d'));

try {
    $result = nalvo_with_store(function (array &$store) use ($slot, $b, $ipHash, $CFG) {
        $count = 0;
        foreach ($store['recent'] as $r) if (($r['ip'] ?? '') === $ipHash) $count++;
        if ($count >= (int)$CFG['max_per_hour']) return ['status' => 429];
        $status = nalvo_slot_status($store, $slot);
        if ($status === null) return ['status' => 400];
        if ($status !== 'free') return ['status' => 409];
        $store['bookings'][$slot] = $b + ['created' => date('c')];
        $store['recent'][] = ['ip' => $ipHash, 't' => time()];
        return ['status' => 200];
    });
} catch (Throwable $e) {
    nalvo_json(['ok' => false, 'message' => 'Die Buchung konnte gerade nicht gespeichert werden. Bitte schreiben Sie uns eine E-Mail.'], 500);
}

if ($result['status'] === 409) nalvo_json(['ok' => false, 'message' => 'Dieser Termin ist leider gerade vergeben worden. Bitte wählen Sie einen anderen.'], 409);
if ($result['status'] === 429) nalvo_json(['ok' => false, 'message' => 'Zu viele Buchungen in kurzer Zeit. Bitte schreiben Sie uns eine E-Mail.'], 429);
if ($result['status'] === 400) nalvo_json(['ok' => false, 'message' => 'Dieser Termin ist nicht buchbar. Bitte wählen Sie einen anderen.'], 400);

$label = nalvo_label($slot);
$brand = $CFG['brand'];

// Bestätigung an den Kunden
$textCustomer = "Guten Tag {$b['name']},\n\n"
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
