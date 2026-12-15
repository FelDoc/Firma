<?php
/* Ruftakt – gemeinsame Funktionen der Terminbuchung. Nicht direkt aufrufen. */

if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === 'lib.php') { http_response_code(404); exit; }

$CFG = require __DIR__ . '/config.php';
date_default_timezone_set($CFG['timezone'] ?? 'Europe/Berlin');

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

/** Öffnet den Speicher exklusiv, ruft $fn(array &$store) auf und schreibt zurück. */
function nalvo_with_store(callable $fn) {
    $path = nalvo_store_path();
    $fh = @fopen($path, 'c+');
    if (!$fh) throw new RuntimeException('Speicher nicht beschreibbar');
    try {
        if (!flock($fh, LOCK_EX)) throw new RuntimeException('Sperre fehlgeschlagen');
        $raw = stream_get_contents($fh);
        if (strpos($raw, NALVO_STORE_HEADER) === 0) $raw = substr($raw, strlen(NALVO_STORE_HEADER));
        $store = json_decode($raw ?: '', true);
        if (!is_array($store)) $store = ['bookings' => [], 'recent' => []];
        $store += ['bookings' => [], 'recent' => []];
        nalvo_purge($store);
        $result = $fn($store);
        $out = NALVO_STORE_HEADER . json_encode($store, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT);
        ftruncate($fh, 0);
        rewind($fh);
        fwrite($fh, $out);
        fflush($fh);
        flock($fh, LOCK_UN);
        return $result;
    } finally {
        fclose($fh);
    }
}

/** Nur lesen (geteilte Sperre). */
function nalvo_read_store(): array {
    $path = nalvo_store_path();
    if (!is_file($path)) return ['bookings' => [], 'recent' => []];
    $fh = @fopen($path, 'r');
    if (!$fh) return ['bookings' => [], 'recent' => []];
    flock($fh, LOCK_SH);
    $raw = stream_get_contents($fh);
    flock($fh, LOCK_UN);
    fclose($fh);
    if (strpos($raw, NALVO_STORE_HEADER) === 0) $raw = substr($raw, strlen(NALVO_STORE_HEADER));
    $store = json_decode($raw ?: '', true);
    return is_array($store) ? $store + ['bookings' => [], 'recent' => []] : ['bookings' => [], 'recent' => []];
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
