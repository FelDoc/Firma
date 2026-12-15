<?php
/* Eigene Besucherstatistik ohne Cookies.
   Zählt nur Seitenaufrufe pro Tag, die Herkunftsseite (nur Domainname) und den Gerätetyp (mobil/desktop).
   Es werden keine IP-Adressen, keine Kennungen und keine Browserdaten gespeichert, und nichts auf dem Gerät des Besuchers.
   Auswertung: stats/index.php (Passwort in stats/config.php). Diese Datei wird von werkzeuge/generator/erzeugen.py kopiert. */

$CFG = require __DIR__ . '/config.php';
date_default_timezone_set('Europe/Berlin');
header('Cache-Control: no-store');
header_remove('X-Powered-By');
header('X-Content-Type-Options: nosniff');

function done(int $status = 204): void { http_response_code($status); exit; }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') done(405);

// Nur Aufrufe von der eigenen Website zählen. Browser schicken bei sendBeacon/fetch (POST) immer
// einen Origin-Header mit; fehlt er, kommt der Aufruf nicht vom Skript der Website und wird nicht gezählt.
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
$host = $_SERVER['HTTP_HOST'] ?? '';
if ($origin === '' || parse_url($origin, PHP_URL_HOST) !== preg_replace('/:\d+$/', '', $host)) done();
// Zusätzlich: Fetch-Metadaten, falls vorhanden, müssen "same-origin" sein
$fetchSite = $_SERVER['HTTP_SEC_FETCH_SITE'] ?? '';
if ($fetchSite !== '' && $fetchSite !== 'same-origin') done();

// Bots und Vorschau-Programme grob ausschließen (der Browser-Typ wird nur geprüft, nicht gespeichert)
$ua = $_SERVER['HTTP_USER_AGENT'] ?? '';
if ($ua === '' || preg_match('/bot|crawl|spider|slurp|preview|headless|lighthouse|facebookexternalhit|curl|wget/i', $ua)) done();
$device = preg_match('/Mobi|Android|iPhone|iPad/i', $ua) ? 'mobil' : 'desktop';

$in = json_decode((string) file_get_contents('php://input', false, null, 0, 2048), true);
if (!is_array($in)) done();

// Seite: Ordnername relativ zur Website, nur wenn es die Seite wirklich gibt
$page = strtolower(trim(is_string($in['p'] ?? null) ? $in['p'] : '', '/'));
if (!preg_match('/^[a-z0-9-]{0,40}$/', $page)) done();
$site = dirname(__DIR__);
if (!is_file($site . '/' . ($page === '' ? '' : $page . '/') . 'index.html')) done();

// Herkunft: nur der Domainname einer fremden Website
$ref = strtolower(is_string($in['r'] ?? null) ? $in['r'] : '');
$ref = preg_replace('/^www\./', '', $ref);
if (!preg_match('/^[a-z0-9.-]{3,80}$/', $ref) || strpos($ref, '.') === false) $ref = '';

$dir = __DIR__ . '/data';
if (!is_dir($dir)) @mkdir($dir, 0750, true);
$file = $dir . '/' . date('Y-m') . '.php';
$head = "<?php http_response_code(404); exit; ?>\n";

$fh = @fopen($file, 'c+');
if (!$fh) done();
flock($fh, LOCK_EX);
$raw = stream_get_contents($fh);
$data = json_decode(substr((string) $raw, strlen($head)), true);
if (!is_array($data)) $data = ['days' => []];
$day = date('Y-m-d');
$d = $data['days'][$day] ?? ['views' => 0, 'pages' => [], 'refs' => [], 'dev' => []];
$d['views']++;
$key = $page === '' ? '/' : '/' . $page . '/';
$d['pages'][$key] = ($d['pages'][$key] ?? 0) + 1;
if ($ref !== '' && (isset($d['refs'][$ref]) || count($d['refs']) < 200)) $d['refs'][$ref] = ($d['refs'][$ref] ?? 0) + 1;
$d['dev'][$device] = ($d['dev'][$device] ?? 0) + 1;
$data['days'][$day] = $d;
ftruncate($fh, 0);
rewind($fh);
fwrite($fh, $head . json_encode($data, JSON_UNESCAPED_SLASHES));
fflush($fh);
flock($fh, LOCK_UN);
fclose($fh);

// Alte Monate löschen (Aufbewahrung in config.php)
$keep = max(1, (int) ($CFG['retention_months'] ?? 14));
$limit = date('Y-m', strtotime('-' . $keep . ' months'));
foreach (glob($dir . '/*.php') ?: [] as $f) {
    if (basename($f, '.php') < $limit) @unlink($f);
}
done();
