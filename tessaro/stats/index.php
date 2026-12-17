<?php
/* Auswertung der eigenen Besucherstatistik. Zugang mit dem Passwort aus stats/config.php.
   Es wird kein Cookie gesetzt: Das Passwort wird bei jedem Aufruf über das Formular geschickt.
   Diese Datei wird von werkzeuge/generator/erzeugen.py kopiert. */

$CFG = require __DIR__ . '/config.php';
date_default_timezone_set('Europe/Berlin');
header('Cache-Control: no-store');
header_remove('X-Powered-By');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');
header("Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; form-action 'self'");

/** IPv4-Adresse bzw. IPv6-/64-Netz des Besuchers. */
function login_net(string $ip): string {
    $bin = @inet_pton($ip);
    if ($bin === false) return 'x:' . $ip;
    if (strlen($bin) === 16 && substr($bin, 0, 12) === str_repeat("\0", 10) . "\xff\xff") $bin = substr($bin, 12);
    return strlen($bin) === 16 ? bin2hex(substr($bin, 0, 8)) : bin2hex($bin);
}

/** Fehlversuche der letzten 15 Minuten für $who (Hash des Netzes); Datei über den Browser nicht lesbar.
    Mit $add einen Fehlversuch hinzufügen. */
function login_fails(string $file, string $who, bool $add): array {
    $head = "<?php http_response_code(404); exit; ?>\n";
    if (!is_dir(dirname($file))) @mkdir(dirname($file), 0750, true);
    $fh = @fopen($file, 'c+');
    if (!$fh) return $add ? [] : array_fill(0, 10, time()); // ohne Datei lieber sperren als ungebremst prüfen
    flock($fh, LOCK_EX);
    $raw = (string) stream_get_contents($fh);
    $list = json_decode(substr($raw, strlen($head)), true);
    $since = time() - 900;
    $list = array_values(array_filter(is_array($list) ? $list : [], function ($r) use ($since) { return is_array($r) && is_int($r['t'] ?? null) && $r['t'] > $since; }));
    if ($add) {
        $list[] = ['w' => $who, 't' => time()];
        ftruncate($fh, 0); rewind($fh); fwrite($fh, $head . json_encode($list)); fflush($fh);
    }
    flock($fh, LOCK_UN);
    fclose($fh);
    return array_values(array_filter($list, function ($r) use ($who) { return ($r['w'] ?? '') === $who; }));
}

$e = function ($s) { return htmlspecialchars((string) $s, ENT_QUOTES, 'UTF-8'); };
$name = $CFG['site'] ?? 'Website';
$pass = (string) ($CFG['password'] ?? '');
$ok = false;
$msg = '';
if ($pass === '') {
    $msg = 'Die Auswertung ist noch gesperrt. Tragen Sie in stats/config.php ein Passwort ein (mindestens 12 Zeichen).';
} elseif (($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
    // Gegen Durchprobieren: nach 10 falschen Passwörtern in 15 Minuten aus demselben Netz (IPv4-Adresse, IPv6 /64) wird
    // für dieses Netz 15 Minuten lang nicht mehr geprüft. Pro Netz, damit Fremde den Inhaber nicht aussperren können;
    // statt einer Wartezeit pro Versuch, die bei vielen gleichzeitigen Versuchen den Server blockieren würde.
    $failFile = __DIR__ . '/data/login.php';
    $who = hash_hmac('sha256', login_net($_SERVER['REMOTE_ADDR'] ?? ''), $pass);
    if (count(login_fails($failFile, $who, false)) >= 10) $msg = 'Zu viele Fehlversuche. Bitte versuchen Sie es in 15 Minuten noch einmal.';
    elseif (strlen($pass) >= 12 && is_string($_POST['pw'] ?? null) && hash_equals($pass, $_POST['pw'])) $ok = true;
    else { login_fails($failFile, $who, true); usleep(300000); $msg = 'Das Passwort stimmt nicht.'; }
}

$rows = [];
$pages = [];
$refs = [];
$dev = [];
$total = 0;
if ($ok) {
    $from = date('Y-m-d', strtotime('-29 days'));
    foreach ([date('Y-m', strtotime('-1 month')), date('Y-m')] as $m) {
        $f = __DIR__ . '/data/' . $m . '.php';
        if (!is_file($f)) continue;
        $raw = (string) file_get_contents($f);
        $data = json_decode(substr($raw, strpos($raw, "\n") + 1), true);
        foreach (($data['days'] ?? []) as $day => $d) {
            if ($day < $from) continue;
            $rows[$day] = (int) $d['views'];
            $total += (int) $d['views'];
            foreach ($d['pages'] ?? [] as $k => $v) $pages[$k] = ($pages[$k] ?? 0) + $v;
            foreach ($d['refs'] ?? [] as $k => $v) $refs[$k] = ($refs[$k] ?? 0) + $v;
            foreach ($d['dev'] ?? [] as $k => $v) $dev[$k] = ($dev[$k] ?? 0) + $v;
        }
    }
    krsort($rows);
    arsort($pages);
    arsort($refs);
    arsort($dev);
}
$table = function (array $list, string $col) use ($e) {
    if (!$list) return '<p>Noch keine Daten.</p>';
    $h = '<table><tr><th>' . $e($col) . '</th><th>Aufrufe</th></tr>';
    foreach (array_slice($list, 0, 20, true) as $k => $v) $h .= '<tr><td>' . $e($k) . '</td><td>' . (int) $v . '</td></tr>';
    return $h . '</table>';
};
?><!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Statistik · <?= $e($name) ?></title>
<style>
  body { font: 16px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 860px; padding: 24px; color: #0F172A; background: #F8FAFC; }
  h1 { font-size: 26px; margin: 0 0 4px; } h2 { font-size: 19px; margin: 32px 0 8px; }
  .muted { color: #475569; } .big { font-size: 44px; font-weight: 700; margin: 8px 0 0; }
  table { width: 100%; border-collapse: collapse; background: #fff; } th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid #E2E8F0; } td + td, th + th { text-align: right; width: 110px; }
  form { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 20px; } input { font: inherit; padding: 10px 12px; min-height: 44px; border: 1px solid #94A3B8; border-radius: 8px; flex: 1; min-width: 200px; }
  button { font: inherit; font-weight: 600; min-height: 44px; padding: 0 18px; border: 0; border-radius: 8px; background: #0F172A; color: #fff; cursor: pointer; }
  .msg { margin-top: 16px; color: #B42318; font-weight: 600; } .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 0 24px; }
</style>
</head>
<body>
<h1>Statistik · <?= $e($name) ?></h1>
<p class="muted">Seitenaufrufe der letzten 30 Tage. Gezählt wird ohne Cookies, ohne IP-Adressen und ohne Kennung; Besucher mit „Do Not Track“ oder abgeschalteter Statistik werden nicht gezählt. Einzelne Personen lassen sich daher weder unterscheiden noch wiedererkennen.</p>
<?php if (!$ok): ?>
  <form method="post"><label for="pw" class="muted" style="flex-basis:100%">Passwort</label><input id="pw" name="pw" type="password" autocomplete="current-password" required><button type="submit">Anzeigen</button></form>
  <?php if ($msg): ?><p class="msg" role="alert"><?= $e($msg) ?></p><?php endif; ?>
<?php else: ?>
  <p class="big"><?= (int) $total ?></p><p class="muted">Seitenaufrufe in 30 Tagen</p>
  <div class="grid">
    <div><h2>Seiten</h2><?= $table($pages, 'Seite') ?></div>
    <div><h2>Herkunft</h2><?= $table($refs, 'Website') ?><h2>Gerät</h2><?= $table($dev, 'Gerät') ?></div>
  </div>
  <h2>Pro Tag</h2><?= $table($rows, 'Tag') ?>
<?php endif; ?>
</body>
</html>
