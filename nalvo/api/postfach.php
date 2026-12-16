<?php
/* Ruftakt – E-Mail-Automatisierung: liest das Postfach, sortiert neue E-Mails, legt Antwortentwürfe an
   (sendet nie selbst) und schickt dem Inhaber eine Übersicht. Anleitung: werkzeuge/postfach/ANLEITUNG.md

   Aufruf:
     php postfach.php                                    (Kommandozeile, Textprotokoll)
     https://ruftakt.de/api/postfach.php?schluessel=…    (ALL-INKL-Cronjob, JSON; ohne/mit falschem Schlüssel 403)

   Konfiguration: postfach-config.php neben dieser Datei (Vorlage: postfach-config.beispiel.php).
   Für Tests kann die Umgebungsvariable POSTFACH_CONFIG auf eine andere Datei zeigen.
   Ausgabe enthält nur Zähler, nie Mailinhalte. */

declare(strict_types=1);

$istCli = PHP_SAPI === 'cli';
$start = microtime(true);

/** Ergebnis ausgeben und beenden. */
function pf_ende(bool $istCli, int $status, array $daten, string $text): void {
    if ($istCli) {
        fwrite($status < 400 ? STDOUT : STDERR, $text . "\n");
        exit($status < 400 ? 0 : 1);
    }
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($daten, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

if (!$istCli && !in_array($_SERVER['REQUEST_METHOD'] ?? '', ['GET', 'POST'], true)) pf_ende(false, 405, ['ok' => false], '');

require __DIR__ . '/postfach-lib.php';

$pfad = getenv('POSTFACH_CONFIG') ?: __DIR__ . '/postfach-config.php';
try {
    $cfg = pf_config_laden($pfad);
} catch (PostfachFehler $e) {
    // Über das Web keine Einzelheiten verraten, solange der Schlüssel nicht geprüft werden kann
    pf_ende($istCli, $istCli ? 500 : 503, ['ok' => false, 'fehler' => 'nicht eingerichtet'], 'Fehler: ' . $e->getMessage());
}
date_default_timezone_set((string) $cfg['zeitzone']);

if (!$istCli) {
    $schluessel = (string) $cfg['schluessel'];
    $gesendet = (string) ($_GET['schluessel'] ?? $_POST['schluessel'] ?? '');
    if (strlen($schluessel) < 16 || !hash_equals($schluessel, $gesendet)) pf_ende(false, 403, ['ok' => false], '');
    ignore_user_abort(true);
}
@set_time_limit(max(60, $cfg['zeitlimit'] * 4));

// Sperre gegen Doppellauf (z. B. Cronjob überholt sich selbst)
$sperrPfad = dirname(pf_stand_pfad()) . '/postfach.lock';
$sperre = @fopen($sperrPfad, 'c');
if (!$sperre) pf_ende($istCli, 500, ['ok' => false, 'fehler' => 'Sperrdatei nicht beschreibbar'], 'Fehler: Sperrdatei in api/data/ nicht beschreibbar.');
if (!flock($sperre, LOCK_EX | LOCK_NB)) {
    pf_ende($istCli, 200, ['ok' => true, 'laeuft_bereits' => true], 'Ein anderer Lauf ist noch aktiv, nichts getan.');
}

try {
    $z = pf_lauf($cfg);
} catch (PostfachFehler $e) {
    flock($sperre, LOCK_UN);
    pf_ende($istCli, 500, ['ok' => false, 'fehler' => $e->getMessage()], 'Fehler: ' . $e->getMessage());
} catch (Throwable $e) {
    flock($sperre, LOCK_UN);
    error_log('postfach.php: ' . get_class($e) . ' in ' . basename($e->getFile()) . ':' . $e->getLine());
    pf_ende($istCli, 500, ['ok' => false, 'fehler' => 'interner Fehler'], 'Fehler: interner Fehler (' . get_class($e) . ', Zeile ' . $e->getLine() . ').');
}
flock($sperre, LOCK_UN);
fclose($sperre);

$z['dauer_ms'] = (int) round((microtime(true) - $start) * 1000);
$text = sprintf('%s  neu: %d, dringend: %d (markiert: %d), Entwürfe: %d, Entwurf schon vorhanden: %d, übersprungen: %d, Fehler: %d, Übersicht: %s, %d ms',
    date('Y-m-d H:i:s'), $z['neu'], $z['dringend'], $z['markiert'], $z['entwuerfe'], $z['entwurf_vorhanden'], $z['uebersprungen'],
    $z['fehler'], $z['uebersicht'] ? 'gesendet' : 'nein', $z['dauer_ms']);
pf_ende($istCli, 200, ['ok' => true] + $z, $text);
