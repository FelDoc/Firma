<?php
/* Ruftakt – gemeinsame Funktionen der Terminbuchung. Nicht direkt aufrufen. */

if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === 'lib.php') { http_response_code(404); exit; }

$CFG = require __DIR__ . '/config.php';
date_default_timezone_set($CFG['timezone'] ?? 'Europe/Berlin');
header_remove('X-Powered-By');

/* Zugriff aus den Apps (iOS/Android, Capacitor) erlauben. Ursprünge in config.php unter 'app_origins'. */
function nalvo_cors(): void {
    global $CFG;
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    $allowed = $CFG['app_origins'] ?? ['capacitor://localhost', 'https://localhost'];
    if ($origin !== '' && in_array($origin, $allowed, true)) {
        header('Access-Control-Allow-Origin: ' . $origin);
        header('Vary: Origin');
        header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
        header('Access-Control-Allow-Headers: Content-Type, Accept');
        header('Access-Control-Max-Age: 86400');
    }
    if (($_SERVER['REQUEST_METHOD'] ?? '') === 'OPTIONS') { http_response_code(204); exit; }
}
nalvo_cors();

const NALVO_STORE_HEADER = "<?php http_response_code(404); exit; ?>\n";

function nalvo_json($data, int $status = 200): void {
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

/* Speicher: eine PHP-Datei (über den Browser nicht lesbar) mit JSON-Inhalt, mit Dateisperre. */
function nalvo_store_path(): string {
    $dir = __DIR__ . '/data';
    if (!is_dir($dir)) @mkdir($dir, 0750, true);
    return $dir . '/bookings.php';
}

/** Liest den Inhalt der Speicherdatei. Ein unlesbarer oder beschädigter Speicher führt zu einem Fehler,
    damit er nie durch einen leeren überschrieben wird. */
function nalvo_parse_store(string $raw): array {
    if (strpos($raw, NALVO_STORE_HEADER) === 0) $raw = substr($raw, strlen(NALVO_STORE_HEADER));
    if (trim($raw) === '') return ['bookings' => [], 'recent' => [], 'daily' => []];
    $store = json_decode($raw, true);
    if (!is_array($store)) throw new RuntimeException('Speicher beschädigt');
    return $store + ['bookings' => [], 'recent' => [], 'daily' => []];
}

/** Öffnet den Speicher exklusiv (Sperrdatei), ruft $fn(array &$store) auf und schreibt zurück.
    Geschrieben wird erst in eine neue Datei, die dann die alte ersetzt: Scheitert das Schreiben
    (z. B. voller Speicherplatz), bleiben die bisherigen Buchungen erhalten. */
function nalvo_with_store(callable $fn) {
    $path = nalvo_store_path();
    $lock = @fopen($path . '.lock', 'c');
    if (!$lock) throw new RuntimeException('Speicher nicht beschreibbar');
    try {
        if (!flock($lock, LOCK_EX)) throw new RuntimeException('Sperre fehlgeschlagen');
        $raw = '';
        if (is_file($path)) {
            $raw = @file_get_contents($path);
            if ($raw === false) throw new RuntimeException('Speicher nicht lesbar');
        }
        $store = nalvo_parse_store($raw);
        // Zufälliger Geheimwert für die IP-Hashes (Spam-Schutz), damit sie sich nicht zurückrechnen lassen
        if (!is_string($store['salt'] ?? null) || strlen($store['salt']) < 32) $store['salt'] = bin2hex(random_bytes(32));
        nalvo_purge($store);
        $result = $fn($store);
        $json = json_encode($store, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT);
        if ($json === false) throw new RuntimeException('Speicher nicht kodierbar');
        $out = NALVO_STORE_HEADER . $json;
        $tmp = $path . '.tmp';
        if (@file_put_contents($tmp, $out) !== strlen($out) || !@rename($tmp, $path)) {
            @unlink($tmp);
            throw new RuntimeException('Speichern fehlgeschlagen');
        }
        return $result;
    } finally {
        flock($lock, LOCK_UN);
        fclose($lock);
    }
}

/** Nur lesen. Die Datei wird beim Speichern als Ganzes ersetzt, daher ist der gelesene Stand immer vollständig.
    Ist sie unlesbar oder beschädigt, gibt es einen Fehler (sonst würden alle Termine fälschlich als frei angezeigt). */
function nalvo_read_store(): array {
    $path = nalvo_store_path();
    if (!is_file($path)) return ['bookings' => [], 'recent' => [], 'daily' => []];
    $raw = @file_get_contents($path);
    if ($raw === false) throw new RuntimeException('Speicher nicht lesbar');
    return nalvo_parse_store($raw);
}

/** Schlüssel für das Spam-Limit: die IPv4-Adresse bzw. bei IPv6 das /64-Netz des Anschlusses
    (ein Anschluss kann sonst beliebig viele IPv6-Adressen verwenden). */
function nalvo_ip_key(string $ip): string {
    $bin = @inet_pton($ip);
    if ($bin === false) return 'x:' . $ip;
    if (strlen($bin) === 16 && substr($bin, 0, 12) === str_repeat("\0", 10) . "\xff\xff") return 'v4:' . inet_ntop(substr($bin, 12));
    if (strlen($bin) === 16) return 'v6:' . bin2hex(substr($bin, 0, 8));
    return 'v4:' . $ip;
}

/** Netz des Anschlusses für das Tageslimit: IPv4 /24, IPv6 /48. */
function nalvo_net_key(string $ip): string {
    $bin = @inet_pton($ip);
    if ($bin === false) return 'x:' . $ip;
    if (strlen($bin) === 16 && substr($bin, 0, 12) === str_repeat("\0", 10) . "\xff\xff") $bin = substr($bin, 12);
    return strlen($bin) === 16 ? 'n6:' . bin2hex(substr($bin, 0, 6)) : 'n4:' . bin2hex(substr($bin, 0, 3));
}

/** E-Mail-Adresse für den Vergleich "schon ein Termin offen?": klein, ohne Anführungszeichen und ohne +Zusatz. */
function nalvo_email_key(string $e): string {
    $e = strtolower(trim($e));
    $at = strrpos($e, '@');
    if ($at === false) return $e;
    $local = trim(substr($e, 0, $at), '"');
    $plus = strpos($local, '+');
    if ($plus !== false) $local = substr($local, 0, $plus);
    return $local . '@' . rtrim(substr($e, $at + 1), '.');
}

/** Schutz vor Buchungen über fremde Websites (CSRF): Browser schicken bei POST immer ihre Herkunft (Origin) mit.
    Erlaubt sind nur diese Website selbst und die Apps. */
function nalvo_check_origin(): void {
    global $CFG;
    $origin = $_SERVER['HTTP_ORIGIN'] ?? '';
    if ($origin === '') return;
    if (in_array($origin, $CFG['app_origins'] ?? [], true)) return;
    if (strtolower(preg_replace('#^https?://#i', '', $origin)) === strtolower($_SERVER['HTTP_HOST'] ?? '')) return;
    nalvo_json(['ok' => false, 'message' => 'Die Anfrage kam nicht von dieser Website.'], 403);
}

/** Löscht Buchungen nach Ablauf der Aufbewahrungsfrist und alte Spam-Zähler. */
function nalvo_purge(array &$store): void {
    global $CFG;
    $limit = (new DateTimeImmutable('today'))->modify('-' . (int)($CFG['retention_days'] ?? 90) . ' days')->format('Y-m-d');
    foreach ($store['bookings'] as $key => $b) {
        if (substr($key, 0, 10) < $limit) unset($store['bookings'][$key]);
    }
    $hourAgo = time() - 3600;
    $store['recent'] = array_values(array_filter($store['recent'], function ($r) use ($hourAgo) { return ($r['t'] ?? 0) > $hourAgo; }));
    $dayAgo = time() - 86400;
    $store['daily'] = array_values(array_filter(is_array($store['daily'] ?? null) ? $store['daily'] : [], function ($r) use ($dayAgo) { return is_array($r) && ($r['t'] ?? 0) > $dayAgo; }));
}

/** Alle angebotenen Tage mit Slots und Status. */
function nalvo_days(array $store): array {
    global $CFG;
    $now = new DateTimeImmutable('now');
    $earliest = $now->modify('+' . (int)$CFG['min_notice_hours'] . ' hours');
    $blockedDates = array_flip($CFG['blocked_dates'] ?? []);
    $blockedSlots = array_flip($CFG['blocked_slots'] ?? []);
    $days = [];
    $d = new DateTimeImmutable('today');
    for ($i = 0; $i <= (int)$CFG['days_ahead']; $i++, $d = $d->modify('+1 day')) {
        $date = $d->format('Y-m-d');
        if (!in_array((int)$d->format('N'), $CFG['weekdays'], true)) continue;
        if (isset($blockedDates[$date])) continue;
        $slots = [];
        foreach ($CFG['times'] as $time) {
            $key = $date . '_' . $time;
            $start = new DateTimeImmutable($date . ' ' . $time);
            if ($start < $earliest) $status = 'past';
            elseif (isset($store['bookings'][$key]) || isset($blockedSlots[$key])) $status = 'booked';
            else $status = 'free';
            $slots[] = ['time' => $time, 'key' => $key, 'status' => $status];
        }
        $days[] = ['date' => $date, 'slots' => $slots];
    }
    return $days;
}

function nalvo_slot_status(array $store, string $key): ?string {
    foreach (nalvo_days($store) as $day) {
        foreach ($day['slots'] as $s) if ($s['key'] === $key) return $s['status'];
    }
    return null;
}

function nalvo_from_email(): string {
    global $CFG;
    if (!empty($CFG['from_email'])) return $CFG['from_email'];
    $host = preg_replace('/^www\./i', '', strtolower($_SERVER['HTTP_HOST'] ?? 'localhost'));
    $host = preg_replace('/:\d+$/', '', $host);
    // Nur zulässige Host-Zeichen behalten: verhindert, dass über einen manipulierten
    // Host-Header Leerzeichen und damit zusätzliche Argumente an das Mailprogramm (-f ...) gelangen.
    $host = preg_replace('/[^a-z0-9.\-]/', '', $host);
    return 'noreply@' . ($host ?: 'localhost');
}

function nalvo_ics_escape(string $s): string {
    return str_replace(["\r\n", "\n", "\r"], '\n', addcslashes($s, ',;\\'));
}

/** Kalenderdatei (.ics) für den Termin, Zeiten in UTC. */
function nalvo_ics(string $key, array $b, bool $forOwner): string {
    global $CFG;
    [$date, $time] = explode('_', $key);
    $start = new DateTimeImmutable($date . ' ' . $time);
    $end = $start->modify('+' . (int)$CFG['duration_minutes'] . ' minutes');
    $utc = new DateTimeZone('UTC');
    $f = function (DateTimeImmutable $x) use ($utc) { return $x->setTimezone($utc)->format('Ymd\THis\Z'); };
    $summary = $forOwner ? 'Beratung: ' . $b['name'] . ' (' . $b['topic'] . ')' : 'Beratungstermin mit ' . $CFG['brand'];
    $desc = $forOwner
        ? "Name: {$b['name']}\nE-Mail: {$b['email']}\nTelefon: " . ($b['phone'] ?: '-') . "\nThema: {$b['topic']}\nNachricht: " . ($b['message'] ?: '-')
        : "Thema: {$b['topic']}\nBei Fragen oder zum Verschieben antworten Sie einfach auf die Bestätigungsmail.";
    $lines = [
        'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Ruftakt//Terminbuchung//DE', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
        'BEGIN:VEVENT',
        'UID:' . md5($key . $b['email']) . '@nalvo',
        'DTSTAMP:' . $f(new DateTimeImmutable('now')),
        'DTSTART:' . $f($start),
        'DTEND:' . $f($end),
        'SUMMARY:' . nalvo_ics_escape($summary),
        'DESCRIPTION:' . nalvo_ics_escape($desc),
    ];
    if (!empty($CFG['location'])) $lines[] = 'LOCATION:' . nalvo_ics_escape($CFG['location']);
    $lines = array_merge($lines, [
        'ORGANIZER;CN=' . nalvo_ics_escape($CFG['owner_name']) . ':mailto:' . $CFG['owner_email'],
        'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Erinnerung', 'TRIGGER:-PT30M', 'END:VALARM',
        'END:VEVENT', 'END:VCALENDAR',
    ]);
    // Zeilen nach RFC 5545 auf 75 Oktette falten
    $out = [];
    foreach ($lines as $l) {
        while (strlen($l) > 75) {
            $cut = 75;
            while ($cut > 0 && (ord($l[$cut]) & 0xC0) === 0x80) $cut--; // UTF-8 nicht zerschneiden
            $out[] = substr($l, 0, $cut);
            $l = ' ' . substr($l, $cut);
        }
        $out[] = $l;
    }
    return implode("\r\n", $out) . "\r\n";
}

/** E-Mail mit Text und .ics-Anhang verschicken. */
function nalvo_mail(string $to, string $subject, string $text, string $ics, string $replyTo = ''): bool {
    global $CFG;
    $from = nalvo_from_email();
    $boundary = 'nalvo_' . bin2hex(random_bytes(8));
    $headers = [
        'From: ' . mb_encode_mimeheader($CFG['brand'], 'UTF-8') . ' <' . $from . '>',
        'MIME-Version: 1.0',
        'Content-Type: multipart/mixed; boundary="' . $boundary . '"',
    ];
    if ($replyTo && filter_var($replyTo, FILTER_VALIDATE_EMAIL)) $headers[] = 'Reply-To: ' . $replyTo;
    $body = "--$boundary\r\n"
        . "Content-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
        . chunk_split(base64_encode($text)) . "\r\n"
        . "--$boundary\r\n"
        . "Content-Type: text/calendar; charset=UTF-8; method=PUBLISH; name=\"termin.ics\"\r\n"
        . "Content-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"termin.ics\"\r\n\r\n"
        . chunk_split(base64_encode($ics)) . "\r\n"
        . "--$boundary--\r\n";
    $subjectEnc = mb_encode_mimeheader($subject, 'UTF-8', 'B', "\r\n");
    return @mail($to, $subjectEnc, $body, implode("\r\n", $headers), '-f' . $from);
}

function nalvo_label(string $key): string {
    [$date, $time] = explode('_', $key);
    $d = new DateTimeImmutable($date);
    $days = ['', 'Montag', 'Dienstag', 'Mittwoch', 'Donnerstag', 'Freitag', 'Samstag', 'Sonntag'];
    return $days[(int)$d->format('N')] . ', ' . $d->format('d.m.Y') . ', ' . $time . ' Uhr';
}
