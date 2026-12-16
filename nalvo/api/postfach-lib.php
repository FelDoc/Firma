<?php
/* Ruftakt – E-Mail-Automatisierung: gemeinsame Funktionen. Nicht direkt aufrufen (siehe .htaccess).

   Inhalt:
     1. Konfiguration (Vorlage: postfach-config.beispiel.php, IMAP-Server aus der E-Mail-Domain)
     2. Minimaler IMAP-Client über stream_socket_client (TLS), ohne php-imap-Erweiterung
     3. MIME-Parser (multipart, quoted-printable, base64, Zeichensätze, RFC-2047-Kopfzeilen), ohne mailparse
     4. Klassifikation (regelbasiertes Punktesystem) und Dringlichkeit
     5. Extraktion (Name, Telefon, Objektnummer, Adresse, Terminwünsche)
     6. Antwortentwürfe und Übersicht
     7. Stand-Datei (nur Kennungen verarbeiteter Mails, keine Inhalte) und Ablauf eines Laufs

   Alles arbeitet regelbasiert und ohne externe Dienste. Ein späterer, optionaler KI-Schalter (z. B. 'ki_entwuerfe')
   wäre in pf_entwurf_text() einzuhängen; er ist bewusst nicht eingebaut, damit keine Mailinhalte den Server verlassen. */

declare(strict_types=1);

if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === 'postfach-lib.php') { http_response_code(404); exit; }

if (!defined('NALVO_STORE_HEADER')) define('NALVO_STORE_HEADER', "<?php http_response_code(404); exit; ?>\n");

/** Fehler, deren Text dem Inhaber direkt angezeigt werden darf (keine Mailinhalte, keine Passwörter). */
class PostfachFehler extends RuntimeException {}

/* ===================================================================================================
   1. Konfiguration
   =================================================================================================== */

/** IMAP-Server zu bekannten Anbietern. Rückgabe [host, port] oder null (eigene Domain → imap_host setzen). */
function pf_imap_server(string $email): ?array {
    $domain = strtolower((string) substr(strrchr($email, '@') ?: '', 1));
    $tabelle = [
        'imap.mail.me.com'         => ['icloud.com', 'me.com', 'mac.com'],
        'imap.gmail.com'           => ['gmail.com', 'googlemail.com'],
        'imap.gmx.net'             => ['gmx.de', 'gmx.net', 'gmx.at', 'gmx.ch'],
        'imap.web.de'              => ['web.de'],
        'secureimap.t-online.de'   => ['t-online.de'],
        'outlook.office365.com'    => ['outlook.com', 'outlook.de', 'hotmail.com', 'hotmail.de', 'live.com', 'live.de', 'msn.com'],
        'imap.mail.yahoo.com'      => ['yahoo.com', 'yahoo.de', 'ymail.com'],
        'imap.ionos.de'            => ['ionos.de', 'online.de', '1und1.de', '1and1.com'],
    ];
    foreach ($tabelle as $host => $domains) {
        if (in_array($domain, $domains, true)) return [$host, 993];
    }
    return null;
}

/** Lädt und prüft die Konfiguration. Wirft PostfachFehler mit verständlichem Text. */
function pf_config_laden(string $pfad): array {
    if (!is_file($pfad)) {
        throw new PostfachFehler('Konfiguration fehlt: ' . basename($pfad) . ' nicht gefunden. '
            . 'Bitte postfach-config.beispiel.php kopieren, in postfach-config.php umbenennen und E-Mail, Passwort und Schlüssel eintragen.');
    }
    $cfg = require $pfad;
    if (!is_array($cfg)) throw new PostfachFehler('Konfiguration ungültig: ' . basename($pfad) . ' muss ein Array zurückgeben.');

    $cfg += [
        'email' => '', 'passwort' => '', 'schluessel' => '', 'absender_name' => '',
        'signatur' => "Mit freundlichen Grüßen", 'tage' => 7,
        'entwuerfe_anlegen' => true, 'dringende_markieren' => true, 'uebersicht_senden' => true,
        'imap_benutzer' => '', 'tls' => true, 'tls_zertifikat_pruefen' => true, 'uebersicht_an' => '', 'uebersicht_von' => '',
        'max_pro_lauf' => 40, 'zeitlimit' => 30, 'zeitzone' => 'Europe/Berlin',
    ];
    $cfg['email'] = trim((string) $cfg['email']);
    if (!filter_var($cfg['email'], FILTER_VALIDATE_EMAIL)) {
        throw new PostfachFehler("In der Konfiguration fehlt eine gültige E-Mail-Adresse ('email').");
    }
    if ((string) $cfg['passwort'] === '') {
        throw new PostfachFehler("In der Konfiguration ist kein Passwort eingetragen ('passwort'). Bitte beim E-Mail-Anbieter ein "
            . 'App-spezifisches Passwort erzeugen und eintragen (Anleitung: werkzeuge/postfach/ANLEITUNG.md).');
    }
    if (empty($cfg['imap_host'])) {
        $server = pf_imap_server($cfg['email']);
        if ($server === null) {
            throw new PostfachFehler("Der IMAP-Server für diese E-Mail-Domain ist nicht bekannt. Bitte 'imap_host' (und ggf. 'imap_port') "
                . 'in der Konfiguration eintragen, bei ALL-INKL z. B. w0xxxxxx.kasserver.com.');
        }
        [$cfg['imap_host'], $standardPort] = $server;
        $cfg['imap_port'] = (int) ($cfg['imap_port'] ?? $standardPort);
    }
    $cfg['imap_host'] = strtolower(trim((string) $cfg['imap_host']));
    $cfg['imap_port'] = (int) ($cfg['imap_port'] ?? 993) ?: 993;
    $cfg['tls'] = (bool) $cfg['tls'];
    $cfg['tls_zertifikat_pruefen'] = (bool) $cfg['tls_zertifikat_pruefen'];
    $lokal = in_array($cfg['imap_host'], ['127.0.0.1', 'localhost', '::1'], true);
    // Unverschlüsselt oder ohne Zertifikatsprüfung nur zum Testen gegen einen Server auf demselben Rechner
    if (!$cfg['tls'] && !$lokal) throw new PostfachFehler("'tls' => false ist nur für imap_host 127.0.0.1/localhost erlaubt (Testbetrieb).");
    if (!$cfg['tls_zertifikat_pruefen'] && !$lokal) throw new PostfachFehler("'tls_zertifikat_pruefen' => false ist nur für 127.0.0.1/localhost erlaubt.");
    if ($cfg['imap_benutzer'] === '') $cfg['imap_benutzer'] = $cfg['email'];
    $cfg['uebersicht_an'] = trim((string) $cfg['uebersicht_an']) ?: $cfg['email'];
    $cfg['tage'] = max(1, min(60, (int) $cfg['tage']));
    $cfg['max_pro_lauf'] = max(1, min(200, (int) $cfg['max_pro_lauf']));
    $cfg['zeitlimit'] = max(5, min(120, (int) $cfg['zeitlimit']));
    $cfg['signatur'] = str_replace("\r\n", "\n", (string) $cfg['signatur']);
    return $cfg;
}

/* ===================================================================================================
   2. IMAP-Client (RFC 3501, nur die benötigten Befehle)
   =================================================================================================== */

class PfImap {
    /** @var resource|null */
    private $sock = null;
    private int $tagNr = 0;
    private int $zeitlimit;

    public function __construct(string $host, int $port, bool $tls, bool $pruefen, int $zeitlimit = 30) {
        $this->zeitlimit = $zeitlimit;
        $ctx = stream_context_create(['ssl' => [
            'verify_peer' => $pruefen, 'verify_peer_name' => $pruefen, 'allow_self_signed' => !$pruefen,
            'peer_name' => $host, 'SNI_enabled' => true,
        ]]);
        $ziel = ($tls ? 'tls://' : 'tcp://') . $host . ':' . $port;
        $fehlerNr = 0; $fehlerText = '';
        $sock = @stream_socket_client($ziel, $fehlerNr, $fehlerText, $zeitlimit, STREAM_CLIENT_CONNECT, $ctx);
        if (!$sock) {
            throw new PostfachFehler("Keine Verbindung zum IMAP-Server $host:$port" . ($fehlerText !== '' ? " ($fehlerText)" : '')
                . ($tls ? '. TLS-Verbindung fehlgeschlagen oder Server nicht erreichbar.' : '.'));
        }
        stream_set_timeout($sock, $zeitlimit);
        $this->sock = $sock;
        $gruss = $this->zeileLesen();
        if (!preg_match('/^\* (OK|PREAUTH)/i', $gruss)) throw new PostfachFehler('IMAP-Server hat die Verbindung abgelehnt.');
    }

    public function __destruct() { if ($this->sock) @fclose($this->sock); }

    /** Eine Zeile (ohne CRLF) lesen, mit Zeitlimit. */
    private function zeileLesen(): string {
        $zeile = fgets($this->sock, 65536);
        if ($zeile === false) {
            $meta = stream_get_meta_data($this->sock);
            throw new PostfachFehler(!empty($meta['timed_out']) ? 'IMAP-Server antwortet nicht (Zeitlimit).' : 'IMAP-Verbindung unterbrochen.');
        }
        // Sehr lange Zeilen ohne Zeilenende zusammensetzen
        while (substr($zeile, -1) !== "\n") {
            $rest = fgets($this->sock, 65536);
            if ($rest === false) break;
            $zeile .= $rest;
        }
        return rtrim($zeile, "\r\n");
    }

    /** Genau $n Bytes lesen (Literal {n}). */
    private function bytesLesen(int $n): string {
        $daten = '';
        while (strlen($daten) < $n) {
            $stueck = fread($this->sock, min(65536, $n - strlen($daten)));
            if ($stueck === false || $stueck === '') {
                $meta = stream_get_meta_data($this->sock);
                if (!empty($meta['timed_out']) || feof($this->sock)) throw new PostfachFehler('IMAP-Verbindung beim Lesen unterbrochen.');
            } else {
                $daten .= $stueck;
            }
        }
        return $daten;
    }

    private function schreiben(string $daten): void {
        $laenge = strlen($daten);
        for ($geschrieben = 0; $geschrieben < $laenge; ) {
            $n = fwrite($this->sock, substr($daten, $geschrieben));
            if ($n === false || $n === 0) throw new PostfachFehler('IMAP-Verbindung beim Senden unterbrochen.');
            $geschrieben += $n;
        }
    }

    /**
     * Liest eine vollständige Antwortzeile samt Literalen. Literale werden durch "\x00<Index>\x00" ersetzt
     * und in $literale abgelegt, damit der Rest der Zeile einfach zerlegt werden kann.
     */
    private function antwortLesen(array &$literale): string {
        $text = '';
        while (true) {
            $zeile = $this->zeileLesen();
            if (preg_match('/\{(\d+)\+?\}$/', $zeile, $m)) {
                $n = (int) $m[1];
                if ($n > 50000000) throw new PostfachFehler('IMAP-Antwort zu groß.');
                $text .= substr($zeile, 0, -strlen($m[0])) . "\x00" . count($literale) . "\x00";
                $literale[] = $this->bytesLesen($n);
                continue; // nach dem Literal geht dieselbe Antwort weiter
            }
            return $text . $zeile;
        }
    }

    /**
     * Sendet einen Befehl. $teile: Zeichenketten werden unverändert übernommen, Einträge ['lit' => …] als Literal gesendet.
     * Rückgabe: ['ok' => bool, 'status' => Text, 'antworten' => [[text, literale], …]]
     */
    public function befehl(array $teile): array {
        $tag = 'A' . str_pad((string) ++$this->tagNr, 4, '0', STR_PAD_LEFT);
        $puffer = $tag;
        foreach ($teile as $teil) {
            if (is_array($teil)) {
                // Synchrones Literal: Ankündigung senden, auf "+" warten, Daten senden
                $this->schreiben($puffer . ' {' . strlen($teil['lit']) . "}\r\n");
                while (true) {
                    $lit = [];
                    $z = $this->antwortLesen($lit);
                    if (strncmp($z, '+', 1) === 0) break;
                    if (strncmp($z, $tag . ' ', strlen($tag) + 1) === 0) {
                        return ['ok' => false, 'status' => substr($z, strlen($tag) + 1), 'antworten' => []];
                    }
                }
                $this->schreiben($teil['lit']);
                $puffer = '';
            } else {
                $puffer .= ($puffer === '' ? '' : ' ') . $teil;
            }
        }
        $this->schreiben($puffer . "\r\n");
        $antworten = [];
        while (true) {
            $lit = [];
            $z = $this->antwortLesen($lit);
            if (strncmp($z, $tag . ' ', strlen($tag) + 1) === 0) {
                $status = substr($z, strlen($tag) + 1);
                return ['ok' => stripos($status, 'OK') === 0, 'status' => $status, 'antworten' => $antworten];
            }
            if (strncmp($z, '* BYE', 5) === 0 && stripos(implode(' ', $teile), 'LOGOUT') === false) {
                throw new PostfachFehler('IMAP-Server hat die Verbindung beendet.');
            }
            $antworten[] = [$z, $lit];
        }
    }

    /** Zeichenkette als IMAP-String: quoted mit \-Maskierung, bei Steuer-/8-Bit-Zeichen als Literal. */
    public static function zitieren(string $s) {
        if (preg_match('/[\x00-\x1f\x7f-\xff]/', $s)) return ['lit' => $s];
        return '"' . addcslashes($s, "\"\\") . '"';
    }

    public function anmelden(string $benutzer, string $passwort): void {
        $r = $this->befehl(['LOGIN', self::zitieren($benutzer), self::zitieren($passwort)]);
        if (!$r['ok']) {
            throw new PostfachFehler('Anmeldung am Postfach fehlgeschlagen. Bitte E-Mail-Adresse und App-spezifisches Passwort prüfen '
                . '(normales Kontopasswort funktioniert bei iCloud und Gmail nicht).');
        }
    }

    /** SELECT (lesen/schreiben) bzw. EXAMINE (nur lesen). Rückgabe UIDVALIDITY. */
    public function waehlen(string $ordner, bool $nurLesen = false): int {
        $r = $this->befehl([$nurLesen ? 'EXAMINE' : 'SELECT', self::zitieren($ordner)]);
        if (!$r['ok']) throw new PostfachFehler('Ordner konnte nicht geöffnet werden.');
        foreach ($r['antworten'] as [$z]) {
            if (preg_match('/\[UIDVALIDITY (\d+)\]/i', $z, $m)) return (int) $m[1];
        }
        return 0;
    }

    /** UID SEARCH; $kriterien ist bereits fertig formatiert (nur ASCII). */
    public function uidSuchen(array $kriterien): array {
        $r = $this->befehl(array_merge(['UID SEARCH'], $kriterien));
        if (!$r['ok']) return [];
        $uids = [];
        foreach ($r['antworten'] as [$z]) {
            if (preg_match('/^\* SEARCH\b(.*)$/i', $z, $m)) {
                foreach (preg_split('/\s+/', trim($m[1])) ?: [] as $u) if (ctype_digit($u)) $uids[] = (int) $u;
            }
        }
        sort($uids);
        return $uids;
    }

    /** Ganze Nachricht ohne Setzen von \Seen (BODY.PEEK). Begrenzung auf $maxBytes. */
    public function nachrichtHolen(int $uid, int $maxBytes = 5000000): ?string {
        $r = $this->befehl(['UID FETCH', (string) $uid, '(BODY.PEEK[]<0.' . $maxBytes . '>)']);
        if (!$r['ok']) return null;
        foreach ($r['antworten'] as [$z, $lit]) {
            if (preg_match('/^\* \d+ FETCH /i', $z) && preg_match('/BODY\[\](?:<\d+>)? \x00(\d+)\x00/', $z, $m)) {
                return $lit[(int) $m[1]] ?? null;
            }
        }
        return null;
    }

    public function markieren(int $uid, string $flag): bool {
        return $this->befehl(['UID STORE', (string) $uid, '+FLAGS.SILENT', '(' . $flag . ')'])['ok'];
    }

    public function anhaengen(string $ordner, string $nachricht, array $flags): bool {
        $nachricht = preg_replace("/\r?\n/", "\r\n", $nachricht) ?? $nachricht;
        return $this->befehl(['APPEND', self::zitieren($ordner), '(' . implode(' ', $flags) . ')', ['lit' => $nachricht]])['ok'];
    }

    /** LIST "" "*": Rückgabe [[name (IMAP-kodiert), attribute(lowercase)], …] */
    public function ordnerListe(): array {
        $r = $this->befehl(['LIST', '""', '"*"']);
        $liste = [];
        foreach ($r['antworten'] as [$z, $lit]) {
            if (!preg_match('/^\* LIST \(([^)]*)\) (?:"(?:[^"\\\\]|\\\\.)*"|NIL) (.*)$/i', $z, $m)) continue;
            $name = trim($m[2]);
            if (preg_match('/^\x00(\d+)\x00$/', $name, $l)) $name = $lit[(int) $l[1]] ?? '';
            elseif (strlen($name) >= 2 && $name[0] === '"') $name = stripcslashes(substr($name, 1, -1));
            $liste[] = [$name, strtolower($m[1])];
        }
        return $liste;
    }

    /** Entwürfe-Ordner finden: zuerst \Drafts (RFC 6154), dann übliche Namen. */
    public function entwuerfeOrdner(): ?string {
        $liste = $this->ordnerListe();
        foreach ($liste as [$name, $attr]) if (strpos($attr, '\\drafts') !== false) return $name;
        $namen = array_column($liste, 0);
        $kandidaten = ['Drafts', 'Entwürfe', 'INBOX.Drafts', 'INBOX/Drafts', 'INBOX.Entwürfe', 'Entwurf', '[Gmail]/Drafts', '[Gmail]/Entwürfe'];
        foreach ($kandidaten as $k) {
            $kodiert = function_exists('mb_convert_encoding') ? (string) mb_convert_encoding($k, 'UTF7-IMAP', 'UTF-8') : $k;
            foreach ($namen as $n) if (strcasecmp($n, $kodiert) === 0) return $n;
        }
        return null;
    }

    public function abmelden(): void {
        try { $this->befehl(['LOGOUT']); } catch (Throwable $e) { /* egal */ }
        if ($this->sock) { @fclose($this->sock); $this->sock = null; }
    }
}

/* ===================================================================================================
   3. MIME-Parser
   =================================================================================================== */

/** Text in einem beliebigen Zeichensatz nach UTF-8 umwandeln. */
function pf_nach_utf8(string $s, string $zeichensatz = ''): string {
    $zs = strtolower(trim($zeichensatz, " \t\"'"));
    if ($zs === '' || $zs === 'us-ascii' || $zs === 'ascii') $zs = 'utf-8';
    if ($zs === 'utf8') $zs = 'utf-8';
    // ISO-8859-1 wird in der Praxis fast immer als Windows-1252 verschickt (€, „“)
    if (in_array($zs, ['iso-8859-1', 'latin1', 'latin-1', 'iso8859-1'], true)) $zs = 'windows-1252';
    if ($zs === 'utf-8') {
        if (mb_check_encoding($s, 'UTF-8')) return $s;
        $zs = 'windows-1252'; // falsch deklariert: wahrscheinlich westeuropäisch
    }
    // Pseudo-Zeichensätze von mbstring (Base64, QPrint …) nie als Zeichensatz verwenden
    if (!preg_match('/^(base64|qprint|quoted-printable|uuencode|html-entities|html|7bit|8bit|pass|auto)$/', $zs)) {
        try {
            $r = mb_convert_encoding($s, 'UTF-8', $zs);
            if (is_string($r)) return $r;
        } catch (ValueError $e) {
            // Zeichensatz kennt mbstring nicht: weiter mit iconv
        }
    }
    $r = @iconv($zs, 'UTF-8//IGNORE', $s);
    if (is_string($r) && $r !== '') return $r;
    return (string) mb_convert_encoding($s, 'UTF-8', 'Windows-1252');
}

/** Kopfzeile nach RFC 2047 dekodieren (=?charset?B/Q?…?=). */
function pf_kopf_dekodieren(string $s): string {
    if (strpos($s, '=?') === false) return pf_nach_utf8($s, mb_check_encoding($s, 'UTF-8') ? 'utf-8' : 'windows-1252');
    // Leerraum zwischen zwei kodierten Wörtern entfällt (RFC 2047, Abschnitt 6.2)
    $s = preg_replace('/(\?=)\s+(?==\?)/', '$1', $s) ?? $s;
    return (string) preg_replace_callback('/=\?([^?\s]+)\?([bBqQ])\?([^?]*)\?=/', function ($m) {
        $zs = preg_replace('/\*.*$/', '', $m[1]); // Sprachangabe (RFC 2231) entfernen
        $daten = strtoupper($m[2]) === 'B'
            ? (string) base64_decode($m[3])
            : quoted_printable_decode(str_replace('_', ' ', $m[3]));
        return pf_nach_utf8($daten, (string) $zs);
    }, $s);
}

/** Kopf und Rumpf trennen, Kopfzeilen entfalten. Rückgabe [kopf (name => [werte]), rumpf]. */
function pf_kopf_trennen(string $roh): array {
    $pos = strpos($roh, "\r\n\r\n");
    $trenner = 4;
    $posLf = strpos($roh, "\n\n");
    if ($posLf !== false && ($pos === false || $posLf < $pos)) { $pos = $posLf; $trenner = 2; }
    if ($pos === false) { $kopfText = $roh; $rumpf = ''; }
    else { $kopfText = substr($roh, 0, $pos); $rumpf = substr($roh, $pos + $trenner); }
    $kopfText = preg_replace('/\r?\n[ \t]+/', ' ', $kopfText) ?? $kopfText;
    $kopf = [];
    foreach (preg_split('/\r?\n/', $kopfText) ?: [] as $zeile) {
        $p = strpos($zeile, ':');
        if ($p === false || $p === 0) continue;
        $name = strtolower(trim(substr($zeile, 0, $p)));
        $kopf[$name][] = trim(substr($zeile, $p + 1));
    }
    return [$kopf, $rumpf];
}

/** Kopfwert wie "text/plain; charset=utf-8; name=\"a b.pdf\"" → [wert, [param => wert]]. */
function pf_kopf_parameter(string $wert): array {
    $teile = [];
    $p = strpos($wert, ';');
    $haupt = strtolower(trim($p === false ? $wert : substr($wert, 0, $p)));
    $rest = $p === false ? '' : substr($wert, $p + 1);
    preg_match_all('/([^\s=;]+)\s*=\s*(?:"((?:[^"\\\\]|\\\\.)*)"|([^;]*))/', $rest, $treffer, PREG_SET_ORDER);
    foreach ($treffer as $t) {
        $name = strtolower($t[1]);
        $w = isset($t[3]) && $t[3] !== '' ? trim($t[3]) : stripcslashes($t[2]);
        if (substr($name, -1) === '*') { // RFC 2231: charset'sprache'wert
            $name = rtrim($name, '*');
            $name = preg_replace('/\*\d+$/', '', $name) ?? $name;
            if (preg_match("/^([^']*)'[^']*'(.*)$/", $w, $r)) $w = pf_nach_utf8(rawurldecode($r[2]), $r[1]);
        }
        $teile[$name] = ($teile[$name] ?? '') . $w;
    }
    return [$haupt, $teile];
}

/** Rumpf nach Content-Transfer-Encoding dekodieren. */
function pf_cte_dekodieren(string $rumpf, string $cte): string {
    $cte = strtolower(trim($cte));
    if ($cte === 'base64') return (string) base64_decode(preg_replace('/[^A-Za-z0-9+\/=]/', '', $rumpf) ?? '');
    if ($cte === 'quoted-printable') return quoted_printable_decode($rumpf);
    return $rumpf;
}

/** HTML grob in lesbaren Text umwandeln (nur für die Auswertung). */
function pf_html_zu_text(string $html): string {
    $html = preg_replace('#<(script|style|head)\b.*?</\1>#is', ' ', $html) ?? $html;
    $html = preg_replace('#<br\s*/?>#i', "\n", $html) ?? $html;
    $html = preg_replace('#</(p|div|tr|li|h[1-6]|table|blockquote)>#i', "\n", $html) ?? $html;
    $text = html_entity_decode(strip_tags($html), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $text = str_replace("\xC2\xA0", ' ', $text);
    $text = preg_replace("/[ \t]+/", ' ', $text) ?? $text;
    $text = preg_replace("/\n\s*\n\s*\n+/", "\n\n", $text) ?? $text;
    return trim($text);
}

/**
 * Nachricht zerlegen. Rückgabe:
 *   kopf (Rohwerte), text (UTF-8, bevorzugt text/plain), anhaenge (Anzahl), anhang_namen
 */
function pf_mime_parse(string $roh): array {
    [$kopf, $rumpf] = pf_kopf_trennen($roh);
    $ergebnis = ['kopf' => $kopf, 'plain' => '', 'html' => '', 'anhaenge' => 0, 'anhang_namen' => []];
    pf_teil_auswerten($kopf, $rumpf, $ergebnis, 0);
    $text = $ergebnis['plain'] !== '' ? $ergebnis['plain'] : pf_html_zu_text($ergebnis['html']);
    $text = str_replace(["\r\n", "\r"], "\n", $text);
    return ['kopf' => $kopf, 'text' => $text, 'anhaenge' => $ergebnis['anhaenge'], 'anhang_namen' => $ergebnis['anhang_namen']];
}

function pf_teil_auswerten(array $kopf, string $rumpf, array &$e, int $tiefe): void {
    if ($tiefe > 10) return;
    [$typ, $param] = pf_kopf_parameter($kopf['content-type'][0] ?? 'text/plain; charset=us-ascii');
    [$disp, $dparam] = pf_kopf_parameter($kopf['content-disposition'][0] ?? '');
    $cte = $kopf['content-transfer-encoding'][0] ?? '7bit';

    if (strpos($typ, 'multipart/') === 0 && !empty($param['boundary'])) {
        $grenze = '--' . $param['boundary'];
        $teile = preg_split('/\r?\n?^' . preg_quote($grenze, '/') . '(?:--)?[ \t]*\r?$\n?/m', $rumpf) ?: [];
        array_shift($teile); // Vorspann
        if (count($teile) > 0 && preg_match('/^' . preg_quote($grenze, '/') . '--/m', $rumpf)) array_pop($teile); // Nachspann
        // multipart/alternative: Reihenfolge egal, text/plain wird beim Zusammensetzen bevorzugt
        foreach ($teile as $teil) {
            [$k, $r] = pf_kopf_trennen($teil);
            pf_teil_auswerten($k, $r, $e, $tiefe + 1);
        }
        return;
    }
    if ($typ === 'message/rfc822') { $e['anhaenge']++; return; }

    $name = $dparam['filename'] ?? $param['name'] ?? '';
    // Nur text/plain und text/html (ohne „attachment“) zählen als Nachrichtentext, alles andere als Anhang
    $istAnhang = $disp === 'attachment' || !in_array($typ, ['text/plain', 'text/html'], true);
    if ($istAnhang) {
        $e['anhaenge']++;
        if ($name !== '') $e['anhang_namen'][] = pf_kopf_dekodieren($name);
        return;
    }
    $inhalt = pf_nach_utf8(pf_cte_dekodieren($rumpf, $cte), $param['charset'] ?? '');
    if ($typ === 'text/html') { if ($e['html'] === '') $e['html'] = $inhalt; }
    elseif ($e['plain'] === '') $e['plain'] = $inhalt;
}

/** Adressliste ("Name" <a@b>, c@d) → [[name, adresse], …] */
function pf_adressen(string $wert): array {
    $wert = pf_kopf_dekodieren($wert);
    // Kodiert eingeschleuste Zeilenumbrüche/Steuerzeichen (z. B. im Anzeigenamen) dürfen die Adresse nicht verdrängen
    $wert = preg_replace('/[\x00-\x1f\x7f]+/', ' ', $wert) ?? $wert;
    $liste = [];
    // Kommas in Anführungszeichen nicht als Trenner werten
    preg_match_all('/(?:"(?:[^"\\\\]|\\\\.)*"|[^,"])+/', $wert, $teile);
    foreach ($teile[0] as $teil) {
        $teil = trim($teil);
        if ($teil === '') continue;
        if (preg_match('/^(.*)<([^>]+)>\s*$/', $teil, $m)) {
            $name = trim(stripcslashes(trim($m[1])), " \"'\t");
            $adr = trim($m[2]);
        } else {
            $name = '';
            $adr = trim(preg_replace('/\(.*\)/', '', $teil) ?? $teil);
        }
        if (filter_var($adr, FILTER_VALIDATE_EMAIL)) $liste[] = [$name, strtolower($adr)];
    }
    return $liste;
}

function pf_kopf(array $kopf, string $name): string {
    return trim((string) ($kopf[strtolower($name)][0] ?? ''));
}

/* ===================================================================================================
   4. Klassifikation
   =================================================================================================== */

const PF_KATEGORIEN = [
    'besichtigung' => 'Besichtigung/Objektanfrage',
    'verkauf'      => 'Verkauf/Bewertung',
    'mieter'       => 'Mieter/Hausverwaltung',
    'rueckruf'     => 'Rückrufbitte',
    'termin'       => 'Termin/Absage',
    'rechnung'     => 'Rechnung/Unterlagen',
    'sonstiges'    => 'Sonstiges',
    'newsletter'   => 'Newsletter/Werbung',
    'auto'         => 'Automatische Antwort',
];

/** Für robusten Vergleich: klein, Umlaute als ae/oe/ue, ß als ss, Leerraum vereinheitlicht. */
function pf_normalisieren(string $s): string {
    $s = mb_strtolower($s, 'UTF-8');
    $s = strtr($s, ['ä' => 'ae', 'ö' => 'oe', 'ü' => 'ue', 'ß' => 'ss', 'é' => 'e', 'è' => 'e', '–' => '-', '—' => '-']);
    return preg_replace('/\s+/u', ' ', $s) ?? $s;
}

/** Zitierten Verlauf (Zeilen mit „>“, „Am … schrieb …:“, „-----Original“) abschneiden. */
function pf_ohne_zitat(string $text): string {
    $zeilen = explode("\n", $text);
    $aus = [];
    foreach ($zeilen as $z) {
        if (preg_match('/^\s*(Am .{4,120} schrieb .{0,120}:|On .{4,120} wrote:|-{2,}\s*(Original|Ursprüngliche)|Von:\s.+@)/iu', $z)) break;
        if (preg_match('/^\s*>/', $z)) continue;
        $aus[] = $z;
    }
    return trim(implode("\n", $aus));
}

/** Regeln: Kategorie => [Muster (auf normalisiertem Text) => Punkte]. Betreff zählt doppelt. */
function pf_regeln(): array {
    return [
        'besichtigung' => [
            '/besichtig/' => 3, '/\bexpose/' => 3, '/objektanfrage|kontaktanfrage|anfrage zu (ihrem|ihrer|dem|der) (inserat|angebot|objekt|anzeige)/' => 3,
            '/interesse an (der|dem|ihrer|ihrem|ihren) (wohnung|haus|objekt|immobilie|inserat|angebot|grundstueck)/' => 3,
            '/(noch )?(verfuegbar|zu haben|frei)\b/' => 1, '/immo ?scout|immobilienscout|immowelt|immonet|kleinanzeigen|scout-id/' => 2,
            '/\binserat|\banzeige\b/' => 1, '/kaltmiete|warmmiete|kaufpreis|wohnflaeche|zimmer-wohnung|\bzimmer\b/' => 1,
            '/(ansehen|anschauen|ansehen moechte|anschauen moechte)/' => 1,
        ],
        'verkauf' => [
            '/\bverkaufen|verkauf (meiner|meines|unserer|unseres|der|des)|\bverkauf\b/' => 3, '/bewertung|wertermittlung|marktwert|verkehrswert/' => 3,
            '/was (ist|waere) (mein|meine|unser|unsere) .{0,20}wert|wert (meiner|meines|unserer|unseres)/' => 3,
            '/vermarkt|maklerauftrag|alleinauftrag|verkaufsabsicht/' => 2, '/geerbt|erbschaft|nachlass/' => 2, '/grundstueck/' => 1,
        ],
        'mieter' => [
            '/\bmieter|vermieter|hausverwaltung|hausmeister/' => 2, '/nebenkosten|betriebskosten|heizkosten/' => 3,
            '/wasserschaden|rohrbruch|schimmel|undicht|verstopf|heizung|warmwasser|kein wasser/' => 3,
            '/defekt|kaputt|reparatur|handwerker|maengel|\bmangel\b|ausgefallen/' => 2, '/mietvertrag|mieterhoehung|kaution|wohnungsuebergabe/' => 2,
            '/treppenhaus|aufzug|klingel|briefkasten/' => 1, '/einbruch|eingebrochen/' => 2,
        ],
        'rueckruf' => [
            '/rueckruf/' => 4, '/zurueckrufen|rufen sie (mich|uns)? ?(bitte )?(zurueck|an)\b/' => 4,
            '/bitte um (einen )?anruf|telefonisch (erreichbar|melden|besprechen)|erreichen (sie )?mich (unter|telefonisch|am besten)/' => 3,
            '/melden sie sich (bitte )?(telefonisch|kurz)/' => 2,
        ],
        'termin' => [
            '/\babsage|absagen|stornier/' => 4, '/(termin|besichtigung)\w* (verschieben|verlegen|absagen)|verschieben|terminaenderung/' => 4,
            '/terminbestaetigung|termin (bestaetig|zusage)|bestaetige (den|unseren) termin/' => 4,
            '/(kann|koennen) (den|unseren|ihren|am) .{0,30}(termin|besichtigung)?.{0,20}nicht (wahrnehmen|kommen)|leider verhindert|nicht wahrnehmen/' => 4,
            '/\btermin/' => 1,
        ],
        'rechnung' => [
            '/rechnung|zahlung|ueberweisung|mahnung|gutschrift|provision|lastschrift/' => 3,
            '/unterlagen|dokumente|anbei|im anhang|anhaenge|beigefuegt/' => 2,
            '/energieausweis|grundbuch|grundriss|teilungserklaerung|flurkarte|lageplan|wohnflaechenberechnung/' => 2,
        ],
        'newsletter' => [
            '/newsletter|abmelden|abbestellen|unsubscribe|vom verteiler/' => 3, '/rabatt|gutschein|sonderangebot|angebote? der woche|% sparen|jetzt (kaufen|bestellen|sichern|entdecken|testen)/' => 2,
            '/webinar|gewinnspiel|\baktion\b|black friday|cyber week/' => 2, '/im browser (ansehen|anzeigen)|webansicht/' => 2,
        ],
    ];
}

/** Erkennt automatische Antworten (Abwesenheit, Zustellfehler). */
function pf_ist_automatisch(array $kopf, string $betreffN): bool {
    $auto = strtolower(pf_kopf($kopf, 'auto-submitted'));
    if ($auto !== '' && $auto !== 'no') return true;
    if (pf_kopf($kopf, 'x-autoreply') !== '' || pf_kopf($kopf, 'x-autorespond') !== '' || pf_kopf($kopf, 'x-auto-response-suppress') === 'All') return true;
    return (bool) preg_match('/^(abwesenheit|automatische antwort|out of office|autoreply|auto-reply|automatic reply|abwesend|zustellung fehlgeschlagen|undeliverable|delivery status)/', $betreffN)
        || (bool) preg_match('/(abwesenheitsnotiz|ich bin (derzeit|zur zeit|bis) .{0,40}(nicht im buero|abwesend|im urlaub))/', $betreffN);
}

function pf_ist_noreply(string $adresse): bool {
    return (bool) preg_match('/^(no-?reply|do-?not-?reply|donotreply|noreply|newsletter|mailer-daemon|postmaster|news|info-?mail|marketing)[@.+-]/i', $adresse);
}

/**
 * Kategorie und Dringlichkeit bestimmen.
 * Rückgabe ['kategorie' => Schlüssel, 'dringend' => bool, 'punkte' => [...]]
 */
function pf_klassifizieren(array $kopf, string $betreff, string $text, string $absender, bool $hatReplyTo, int $anhaenge): array {
    $b = pf_normalisieren($betreff);
    $t = pf_normalisieren(mb_substr($text, 0, 8000));
    $tAuto = pf_normalisieren(mb_substr($text, 0, 600));

    if (pf_ist_automatisch($kopf, $b) || preg_match('/(abwesenheitsnotiz|ich bin (derzeit|zur zeit|bis zum|bis) .{0,40}(nicht im buero|abwesend|im urlaub))/', $tAuto)) {
        return ['kategorie' => 'auto', 'dringend' => false, 'punkte' => []];
    }

    $punkte = array_fill_keys(array_keys(pf_regeln()), 0);
    foreach (pf_regeln() as $kat => $muster) {
        foreach ($muster as $re => $p) {
            if (preg_match($re, $b)) $punkte[$kat] += 2 * $p;
            if (preg_match($re, $t)) $punkte[$kat] += $p;
        }
    }
    // Kopfzeilen von Verteilern und Werbung
    if (pf_kopf($kopf, 'list-unsubscribe') !== '') $punkte['newsletter'] += 8;
    if (pf_kopf($kopf, 'list-id') !== '') $punkte['newsletter'] += 3;
    if (preg_match('/^(bulk|list|junk)$/i', pf_kopf($kopf, 'precedence'))) $punkte['newsletter'] += 8;
    if (pf_kopf($kopf, 'x-campaign') !== '' || pf_kopf($kopf, 'x-mailchimp-campaign') !== '' || pf_kopf($kopf, 'feedback-id') !== '') $punkte['newsletter'] += 2;
    // noreply-Absender ohne Antwortadresse spricht für Werbung; Portal-Anfragen haben ein Reply-To
    if (pf_ist_noreply($absender) && !$hatReplyTo) $punkte['newsletter'] += 4;
    if ($anhaenge > 0) $punkte['rechnung'] += 2;

    // Höchste Punktzahl gewinnt; bei Gleichstand gilt die Reihenfolge (spezifischere Anliegen zuerst)
    $reihenfolge = ['newsletter', 'termin', 'mieter', 'rueckruf', 'verkauf', 'besichtigung', 'rechnung'];
    $beste = 'sonstiges'; $max = 3; // unter 4 Punkten: Sonstiges
    foreach ($reihenfolge as $kat) {
        if ($punkte[$kat] > $max) { $beste = $kat; $max = $punkte[$kat]; }
    }
    // Newsletter nur bei deutlichen Hinweisen (Kopfzeile oder viele Werbewörter)
    if ($beste === 'newsletter' && $punkte['newsletter'] < 8) {
        $punkte['newsletter'] = 0;
        $beste = 'sonstiges'; $max = 3;
        foreach ($reihenfolge as $kat) if ($punkte[$kat] > $max) { $beste = $kat; $max = $punkte[$kat]; }
    }

    $dringend = false;
    if ($beste !== 'newsletter') {
        $alles = $b . ' ' . $t;
        $verneint = preg_replace('/(nicht|kein|keine) (so |besonders )?(dringend|eilig|notfall)|eilt nicht|kein notfall/', ' ', $alles) ?? $alles;
        $dringend = (bool) preg_match('/wasserschaden|rohrbruch|wasser (laeuft|tritt|steht)|ueberschwemm|heizung (ist |komplett |ganz )?(ausgefallen|defekt|kaputt|aus\b)|heizung (funktioniert|geht|laeuft) (nicht|gar nicht)|kein (warm)?wasser|notfall|einbruch|eingebrochen|gasgeruch|riecht nach gas|stromausfall|schimmel.{0,40}(akut|stark|ausbreit|gesundheit)|akut.{0,30}schimmel|\bdringend|\beilt\b|heute noch|\bsofort\b|umgehend/', $verneint);
    }
    return ['kategorie' => $beste, 'dringend' => $dringend, 'punkte' => $punkte];
}

/* ===================================================================================================
   5. Extraktion
   =================================================================================================== */

/** Telefonnummern im deutschen Format; Rückgabe normalisiert (Leerzeichen-Gruppen), höchstens drei. */
function pf_telefonnummern(string $text): array {
    $gefunden = [];
    // Vorwahl (+49, 0049 oder 0), optional „(0)“ oder Klammern, Trenner Leerzeichen, „/“ oder „-“, dann 5–11 Ziffern
    preg_match_all('/(?<![\w\/.+])(?:\+49|0049|0)[ \t]?(?:\(0\)[ \t]?)?\(?\d{2,5}\)?(?:[ \t]?[\/\-][ \t]?|[ \t])?\d(?:[ \t\-]?\d){4,10}(?![\w.\/]*\d)/', $text, $m);
    foreach ($m[0] as $roh) {
        $ziffern = preg_replace('/\D/', '', $roh) ?? '';
        if (strncmp($ziffern, '0049', 4) === 0) $ziffern = '0' . substr($ziffern, 4);
        elseif (strncmp($roh, '+49', 3) === 0) $ziffern = '0' . substr($ziffern, 2);
        $ziffern = preg_replace('/^00?(?=[1-9])/', '0', $ziffern) ?? $ziffern;
        if (strlen($ziffern) < 9 || strlen($ziffern) > 14 || $ziffern[0] !== '0' || $ziffern[1] === '0') continue;
        $anzeige = trim(preg_replace('/\s+/', ' ', $roh) ?? $roh);
        if (strpos($anzeige, ')') !== false && strpos($anzeige, '(') === false) $anzeige = '(' . $anzeige; // „(030) …“
        $gefunden[$ziffern] = $anzeige;
    }
    return array_slice(array_values($gefunden), 0, 3);
}

/** Objekt-, Exposé- oder Inseratsnummern. */
function pf_objektnummern(string $text): array {
    $treffer = [];
    $muster = [
        '/(?:Objekt|Exposé|Expose|Exposee|Inserat|Angebots|Anzeigen|Immobilien)[\s-]*(?:Nr\.?|Nummer|ID|-ID|Kennung)\s*[:.#]?\s*([A-Z0-9][A-Z0-9\-\/_.]{1,24}[A-Z0-9])/iu',
        '/(?:Scout|ImmoScout24|ImmobilienScout24|Immowelt|Immonet|Online)[\s-]*(?:ID|Nr\.?)\s*[:.#]?\s*(\d{4,12})/iu',
        '/\b(?:ID|Ref\.?|Referenz)\s*[:.#]\s*([A-Z0-9][A-Z0-9\-\/]{2,20})/u',
    ];
    foreach ($muster as $re) {
        if (preg_match_all($re, $text, $m)) {
            foreach ($m[1] as $nr) {
                $nr = rtrim($nr, '.-/');
                if (preg_match('/\d/', $nr)) $treffer[$nr] = true;
            }
        }
    }
    return array_slice(array_keys($treffer), 0, 3);
}

/** Straße + Hausnummer und/oder PLZ + Ort. */
function pf_adresse(string $text): string {
    $strasse = '';
    if (preg_match('/\b((?:(?:Alte|Neue|Große|Kleine|Obere|Untere|Hohe|Lange|Breite|Hintere|Vordere)[ ])?[A-ZÄÖÜ][\wäöüß\-]*(?:straße|strasse|str\.|weg|allee|platz|gasse|ring|damm|ufer|chaussee|steig|pfad|markt)|(?:Am|An der|An den|Auf dem|Auf der|Im|In der|In den|Zum|Zur) [A-ZÄÖÜ][\wäöüß\-]+)[ ]+(\d{1,4}[ ]?[a-zA-Z]?(?:[ ]?[-\/][ ]?\d{1,4})?)(?![\wäöüß])/u', $text, $m)) {
        $strasse = trim($m[1]) . ' ' . str_replace(' ', '', $m[2]);
    }
    $ort = '';
    if (preg_match('/\b(\d{5})[ \t]+([A-ZÄÖÜ][\wäöüß]+(?:[ \-](?:am|an der|im|bei|[A-ZÄÖÜ])[\wäöüß.]*){0,2})/u', $text, $m)) {
        $ort = $m[1] . ' ' . trim($m[2]);
    }
    return trim($strasse . ($strasse !== '' && $ort !== '' ? ', ' : '') . $ort);
}

/** Terminwünsche: Wochentage, Datumsangaben, Uhrzeiten, Tageszeiten (kurze Fundstellen). */
function pf_terminwuensche(string $text): array {
    $funde = [];
    $re = '/(?:(?:am |ab |nächsten |kommenden |diesen )?(?:Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)s?(?:,?\s*(?:den\s*)?\d{1,2}\.\s?\d{1,2}\.(?:\d{2,4})?)?(?:\s*(?:vormittags?|nachmittags?|abends?|morgens?|mittags?))?(?:,?\s*(?:ab|um|gegen|zwischen|von)\s*\d{1,2}(?:[:.]\d{2})?(?:\s*(?:und|bis|-|–)\s*\d{1,2}(?:[:.]\d{2})?)?\s*Uhr)?'
        . '|(?:am |den )?\d{1,2}\.\s?\d{1,2}\.(?:\d{2,4})?(?:,?\s*(?:ab|um|gegen)?\s*\d{1,2}(?:[:.]\d{2})?\s*Uhr)?'
        . '|(?:ab|um|gegen|nach|zwischen)\s*\d{1,2}(?:[:.]\d{2})?(?:\s*(?:und|bis|-|–)\s*\d{1,2}(?:[:.]\d{2})?)?\s*Uhr'
        . '|(?:morgen|übermorgen|heute)\s+(?:vormittag|nachmittag|abend|früh)'
        . '|(?:nächste|kommende) Woche)/u';
    if (preg_match_all($re, $text, $m)) {
        foreach ($m[0] as $f) {
            $f = trim(preg_replace('/\s+/', ' ', $f) ?? $f, " ,");
            if (mb_strlen($f) < 4) continue;
            // Datumsangaben ohne Bezug (z. B. Rechnungsdatum in Signatur) bleiben drin; der Makler prüft
            $funde[$f] = true;
        }
    }
    return array_slice(array_keys($funde), 0, 3);
}

/** Name aus Anzeigename, sonst aus Grußformel/Signatur oder „mein Name ist …“. */
function pf_name(string $anzeigename, string $adresse, string $text): string {
    $n = trim($anzeigename, " \"'");
    if ($n !== '' && strpos($n, '@') === false && !preg_match('/\b(noreply|no-reply|info|team|service|newsletter|anfrage|anfragen|portal|kontakt|support|immo)/i', $n)) {
        // „Nachname, Vorname“ umdrehen
        if (preg_match('/^([^,]+),\s*([^,]+)$/u', $n, $m)) $n = $m[2] . ' ' . $m[1];
        return pf_name_kuerzen($n);
    }
    if (preg_match('/mein Name ist ([A-ZÄÖÜ][a-zäöüß\-]+(?: [A-ZÄÖÜ][a-zäöüß\-]+){1,2})/u', $text, $m)) return $m[1];
    if (preg_match('/(?:freundlichen Grüßen|freundlichem Gruß|besten Grüßen|herzlichen Grüßen|viele Grüße|beste Grüße|liebe Grüße|schöne Grüße|Gruß|MfG|VG|LG)[,.]?\s*\n+\s*([A-ZÄÖÜ][a-zäöüß\-]+(?: [A-ZÄÖÜ][a-zäöüß\-]+){1,2})\s*(?:\n|$)/iu', $text, $m)) {
        return $m[1];
    }
    return '';
}

function pf_name_kuerzen(string $n): string {
    $n = preg_replace('/\s+/', ' ', $n) ?? $n;
    return mb_substr(trim($n), 0, 60);
}

/* ===================================================================================================
   6. Antwortentwürfe und Übersicht
   =================================================================================================== */

/** Textkörper des Entwurfs (ohne Zitat). Platzhalter in eckigen Klammern ergänzt der Makler. */
function pf_entwurf_text(array $info, array $cfg): string {
    $anrede = $info['name'] !== '' ? 'Guten Tag ' . $info['name'] . ',' : 'Guten Tag,';
    $bezugTeile = [];
    if ($info['objekt'] !== []) $bezugTeile[] = 'Objekt-Nr. ' . $info['objekt'][0];
    if ($info['adresse'] !== '') $bezugTeile[] = $info['adresse'];
    $bezug = $bezugTeile ? ' (' . implode(', ', $bezugTeile) . ')' : '';
    $telefon = $info['telefon'][0] ?? '';
    $wunsch = $info['termine'] ? (count($info['termine']) > 1 ? 'Ihre Angaben „' : 'Ihre Angabe „')
        . implode('“ und „', $info['termine']) . '“ haben wir notiert. ' : '';

    switch ($info['kategorie']) {
        case 'besichtigung':
            $absaetze = [
                'vielen Dank für Ihre Anfrage und Ihr Interesse an der Immobilie' . $bezug . '.',
                'Gern vereinbaren wir einen Besichtigungstermin. ' . $wunsch . 'Folgende Termine können wir Ihnen anbieten: [Terminvorschlag].',
                '[Exposé anhängen oder Hinweis zu weiteren Unterlagen ergänzen.]',
                $telefon !== '' ? 'Für Rückfragen erreichen wir Sie unter ' . $telefon . '.'
                    : 'Damit wir Sie bei kurzfristigen Änderungen erreichen, senden Sie uns gern Ihre Telefonnummer.',
            ];
            break;
        case 'verkauf':
            $absaetze = [
                'vielen Dank für Ihre Nachricht' . ($info['adresse'] !== '' ? ' zu Ihrer Immobilie (' . $info['adresse'] . ')' : '') . '.',
                'Für eine fundierte Einschätzung sehen wir uns die Immobilie gern vor Ort an. Hilfreich sind vorab Angaben zu Wohn- und '
                    . 'Grundstücksfläche, Baujahr und Zustand sowie vorhandene Unterlagen wie Grundriss oder Energieausweis.',
                'Für ein erstes Gespräch schlagen wir vor: [Terminvorschlag]. ' . $wunsch,
            ];
            break;
        case 'mieter':
            $absaetze = $info['dringend']
                ? [
                    'vielen Dank für Ihre Meldung' . $bezug . '. Wir kümmern uns umgehend darum.',
                    '[Ansprechperson bzw. Handwerker und Zeitpunkt eintragen]',
                    'Bitte begrenzen Sie den Schaden nur, soweit das gefahrlos möglich ist. Bei Gefahr für Personen wählen Sie bitte den Notruf 112.',
                    $telefon !== '' ? 'Wir rufen Sie unter ' . $telefon . ' zurück.' : 'Bitte nennen Sie uns eine Telefonnummer, unter der wir Sie heute erreichen.',
                ]
                : [
                    'vielen Dank für Ihre Nachricht' . $bezug . '.',
                    'Wir haben Ihr Anliegen aufgenommen und melden uns [Zeitraum] mit einer Rückmeldung bei Ihnen. [Antwort ergänzen]',
                ];
            break;
        case 'rueckruf':
            $absaetze = [
                'vielen Dank für Ihre Nachricht' . $bezug . '.',
                'Gern rufen wir Sie' . ($telefon !== '' ? ' unter ' . $telefon : '') . ' zurück. ' . $wunsch
                    . 'Passt Ihnen [Rückrufzeit]?',
                $telefon === '' ? 'Bitte teilen Sie uns noch mit, unter welcher Nummer wir Sie am besten erreichen.' : '',
            ];
            break;
        case 'termin':
            $absaetze = [
                'vielen Dank für Ihre Nachricht zu unserem Termin' . $bezug . '.',
                $wunsch . '[Bestätigung oder neuen Terminvorschlag eintragen]',
            ];
            break;
        case 'rechnung':
            $absaetze = [
                'vielen Dank für Ihre Nachricht' . ($info['anhaenge'] > 0 ? ' und die übersandten Unterlagen' : '') . '.',
                'Wir sehen uns alles an und melden uns, falls wir Rückfragen haben. [Antwort ergänzen]',
            ];
            break;
        default:
            $absaetze = [
                'vielen Dank für Ihre Nachricht' . $bezug . '.',
                '[Antwort ergänzen]',
            ];
    }
    $absaetze = array_values(array_filter(array_map('trim', $absaetze), fn($a) => $a !== ''));
    $text = $anrede . "\n\n" . implode("\n\n", $absaetze) . "\n\n" . trim($cfg['signatur']);
    // Hausregel: keine Ausrufezeichen
    return str_replace('!', '.', $text);
}

/** Originaltext zitieren (gekürzt), mit „Am … schrieb …:“. */
function pf_zitat(array $info): string {
    $zeilen = explode("\n", rtrim($info['text_voll']));
    $gekuerzt = count($zeilen) > 40;
    $zeilen = array_slice($zeilen, 0, 40);
    $datum = $info['datum_ts'] ? date('d.m.Y \u\m H:i', $info['datum_ts']) : 'unbekanntem Datum';
    $wer = $info['von_name'] !== '' ? $info['von_name'] . ' <' . $info['von'] . '>' : $info['von'];
    $aus = 'Am ' . $datum . ' schrieb ' . $wer . ":\n";
    foreach ($zeilen as $z) $aus .= '>' . ($z === '' ? '' : ' ' . rtrim($z)) . "\n";
    if ($gekuerzt) $aus .= "> […]\n";
    return $aus;
}

function pf_kopf_kodieren(string $s): string {
    $s = str_replace(["\r", "\n"], ' ', $s);
    return preg_match('/[^\x20-\x7e]/', $s) ? mb_encode_mimeheader($s, 'UTF-8', 'Q', "\r\n") : $s;
}

function pf_adresse_kopf(string $name, string $adresse): string {
    if ($name === '') return $adresse;
    if (preg_match('/[^\x20-\x7e]/', $name)) return mb_encode_mimeheader($name, 'UTF-8', 'Q', "\r\n") . ' <' . $adresse . '>';
    return '"' . addcslashes($name, "\"\\") . '" <' . $adresse . '>';
}

/** Vollständige RFC-5322-Nachricht für den Entwürfe-Ordner. */
function pf_entwurf_nachricht(array $info, array $cfg): string {
    $betreff = trim($info['betreff']);
    if (!preg_match('/^\s*(re|aw|antw)\s*:/i', $betreff)) $betreff = 'Re: ' . ($betreff !== '' ? $betreff : 'Ihre Nachricht');
    $domain = substr(strrchr($cfg['email'], '@') ?: '@localhost', 1);
    $refs = trim($info['references'] . ' ' . $info['message_id']);
    // References kürzen (höchstens 10 Kennungen)
    preg_match_all('/<[^<>\s]+>/', $refs, $m);
    $refs = implode(' ', array_slice(array_unique($m[0]), -10));

    $kopf = [
        'From: ' . pf_adresse_kopf((string) $cfg['absender_name'], $cfg['email']),
        'To: ' . pf_adresse_kopf($info['antwort_name'], $info['antwort_an']),
        'Subject: ' . pf_kopf_kodieren($betreff),
        'Date: ' . date('r'),
        'Message-ID: <' . bin2hex(random_bytes(12)) . '.entwurf@' . $domain . '>',
    ];
    if ($info['message_id'] !== '') {
        $kopf[] = 'In-Reply-To: ' . $info['message_id'];
        $kopf[] = 'References: ' . $refs;
    }
    $kopf[] = 'MIME-Version: 1.0';
    $kopf[] = 'Content-Type: text/plain; charset=UTF-8';
    $kopf[] = 'Content-Transfer-Encoding: quoted-printable';
    $kopf[] = 'X-Ruftakt-Postfach: entwurf';

    $text = pf_entwurf_text($info, $cfg) . "\n\n" . pf_zitat($info);
    $text = str_replace("\n", "\r\n", $text);
    return implode("\r\n", $kopf) . "\r\n\r\n" . quoted_printable_encode($text) . "\r\n";
}

/** Übersicht an den Inhaber (nur Kennzahlen, keine Mailtexte). */
function pf_uebersicht_senden(array $liste, array $cfg): bool {
    $n = count($liste);
    $dringend = count(array_filter($liste, fn($i) => $i['dringend']));
    $betreff = 'Postfach: ' . $n . ' neue E-Mail' . ($n === 1 ? '' : 's') . ($dringend > 0 ? ', ' . $dringend . ' dringend' : '');
    $zeilen = ['Neue E-Mails in ' . $cfg['email'] . ' (Stand ' . date('d.m.Y, H:i') . ' Uhr)', ''];
    // Dringende zuerst
    usort($liste, fn($a, $b) => (int) $b['dringend'] <=> (int) $a['dringend']);
    foreach ($liste as $i => $info) {
        $zeilen[] = ($i + 1) . '. ' . PF_KATEGORIEN[$info['kategorie']] . ' | dringend: ' . ($info['dringend'] ? 'JA' : 'nein');
        $zeilen[] = '   Von: ' . ($info['von_name'] !== '' ? $info['von_name'] . ' <' . $info['von'] . '>' : $info['von']);
        $zeilen[] = '   Betreff: ' . mb_substr($info['betreff'] !== '' ? $info['betreff'] : '(ohne Betreff)', 0, 120);
        $angaben = [];
        if ($info['telefon']) $angaben[] = 'Telefon: ' . implode(', ', $info['telefon']);
        if ($info['objekt']) $angaben[] = 'Objekt: ' . implode(', ', $info['objekt']);
        if ($info['adresse'] !== '') $angaben[] = 'Adresse: ' . $info['adresse'];
        if ($info['termine']) $angaben[] = 'Terminwunsch: ' . implode(', ', $info['termine']);
        if ($angaben) $zeilen[] = '   ' . implode(' | ', $angaben);
        $zeilen[] = '   ' . $info['ergebnis'];
        $zeilen[] = '';
    }
    $zeilen[] = '—';
    $zeilen[] = 'Automatisch erstellt von der Ruftakt-E-Mail-Automatisierung. Entwürfe liegen im Entwürfe-Ordner und werden nicht gesendet.';
    $text = implode("\n", $zeilen);

    $von = trim((string) $cfg['uebersicht_von']);
    if (!filter_var($von, FILTER_VALIDATE_EMAIL)) {
        $host = preg_replace(['/^www\./i', '/:\d+$/'], '', strtolower((string) ($_SERVER['HTTP_HOST'] ?? ''))) ?: '';
        $von = $host !== '' && strpos($host, '.') !== false && filter_var('noreply@' . $host, FILTER_VALIDATE_EMAIL) ? 'noreply@' . $host : $cfg['email'];
    }
    $kopf = [
        'From: ' . mb_encode_mimeheader('Ruftakt Postfach', 'UTF-8') . ' <' . $von . '>',
        'MIME-Version: 1.0',
        'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: base64',
        'Auto-Submitted: auto-generated',
        'X-Ruftakt-Postfach: uebersicht',
    ];
    return @mail($cfg['uebersicht_an'], mb_encode_mimeheader($betreff, 'UTF-8', 'B', "\r\n"),
        chunk_split(base64_encode($text)), implode("\r\n", $kopf), '-f' . $von);
}

/* ===================================================================================================
   7. Stand-Datei und Ablauf
   =================================================================================================== */

function pf_stand_pfad(): string {
    $dir = __DIR__ . '/data';
    if (!is_dir($dir)) @mkdir($dir, 0750, true);
    return $dir . '/postfach-stand.php';
}

/** Stand lesen: ['gesehen' => [schlüssel => 'JJJJ-MM-TT']]. Schlüssel sind Hashwerte bzw. UIDVALIDITY:UID. */
function pf_stand_lesen(): array {
    $pfad = pf_stand_pfad();
    $roh = is_file($pfad) ? (string) @file_get_contents($pfad) : '';
    if (strpos($roh, NALVO_STORE_HEADER) === 0) $roh = substr($roh, strlen(NALVO_STORE_HEADER));
    $stand = json_decode($roh, true);
    if (!is_array($stand) || !is_array($stand['gesehen'] ?? null)) $stand = ['gesehen' => []];
    // Einträge nach 60 Tagen löschen
    $grenze = date('Y-m-d', strtotime('-60 days'));
    $stand['gesehen'] = array_filter($stand['gesehen'], fn($d) => is_string($d) && $d >= $grenze);
    return $stand;
}

function pf_stand_schreiben(array $stand): void {
    $pfad = pf_stand_pfad();
    $tmp = $pfad . '.tmp';
    $ok = @file_put_contents($tmp, NALVO_STORE_HEADER . json_encode($stand, JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT), LOCK_EX);
    if ($ok === false || !@rename($tmp, $pfad)) throw new PostfachFehler('Stand-Datei in api/data/ ist nicht beschreibbar.');
}

/** Message-ID nicht im Klartext speichern: gekürzter SHA-256-Hash genügt zum Wiedererkennen. */
function pf_id_schluessel(string $messageId): string {
    return 'm:' . substr(hash('sha256', strtolower(trim($messageId))), 0, 32);
}

/**
 * Ein vollständiger Lauf. Rückgabe Zähler für das Protokoll (ohne Inhalte).
 * Ablauf: anmelden → INBOX: UNSEEN SINCE → je Mail holen (PEEK), auswerten → Dringende \Flagged
 *         → Entwürfe-Ordner: vorhandene Antworten prüfen, Entwurf anhängen → abmelden → Übersicht → Stand speichern.
 */
function pf_lauf(array $cfg): array {
    $zaehler = ['neu' => 0, 'dringend' => 0, 'entwuerfe' => 0, 'markiert' => 0, 'uebersprungen' => 0,
                'entwurf_vorhanden' => 0, 'fehler' => 0, 'uebersicht' => false];
    $stand = pf_stand_lesen();
    $heute = date('Y-m-d');
    $imap = new PfImap($cfg['imap_host'], $cfg['imap_port'], $cfg['tls'], $cfg['tls_zertifikat_pruefen'], $cfg['zeitlimit']);
    $liste = [];
    try {
        $imap->anmelden($cfg['imap_benutzer'], (string) $cfg['passwort']);
        $entwuerfe = $cfg['entwuerfe_anlegen'] ? $imap->entwuerfeOrdner() : null;
        if ($cfg['entwuerfe_anlegen'] && $entwuerfe === null) throw new PostfachFehler('Kein Entwürfe-Ordner gefunden (weder \\Drafts noch „Drafts“/„Entwürfe“).');

        $uidValidity = $imap->waehlen('INBOX');
        $seit = date('j-M-Y', strtotime('-' . $cfg['tage'] . ' days'));
        $uids = $imap->uidSuchen(['UNSEEN', 'SINCE', $seit]);
        $eigene = strtolower($cfg['email']);

        foreach ($uids as $uid) {
            $uidSchluessel = 'u:' . $uidValidity . ':' . $uid;
            if (isset($stand['gesehen'][$uidSchluessel])) continue;
            if (count($liste) >= $cfg['max_pro_lauf']) break; // Rest im nächsten Lauf
            $roh = $imap->nachrichtHolen($uid);
            if ($roh === null) { $zaehler['fehler']++; continue; }
            $mail = pf_mime_parse($roh);
            $kopf = $mail['kopf'];
            $messageId = '';
            if (preg_match('/<[^<>\s]+>/', pf_kopf($kopf, 'message-id'), $m)) $messageId = $m[0];
            $idSchluessel = $messageId !== '' ? pf_id_schluessel($messageId) : '';

            $von = pf_adressen(pf_kopf($kopf, 'from'))[0] ?? ['', ''];
            $replyTo = pf_adressen(pf_kopf($kopf, 'reply-to'))[0] ?? null;
            // Eigene Mails, eigene Übersichten/Entwürfe und bereits bearbeitete überspringen
            if ($von[1] === $eigene || pf_kopf($kopf, 'x-ruftakt-postfach') !== ''
                || ($idSchluessel !== '' && isset($stand['gesehen'][$idSchluessel]))) {
                $stand['gesehen'][$uidSchluessel] = $heute;
                $zaehler['uebersprungen']++;
                continue;
            }

            $betreff = pf_kopf_dekodieren(pf_kopf($kopf, 'subject'));
            $textNeu = pf_ohne_zitat($mail['text']);
            $kl = pf_klassifizieren($kopf, $betreff, $textNeu, $von[1], $replyTo !== null && $replyTo[1] !== $von[1], $mail['anhaenge']);
            $suchText = $betreff . "\n" . $textNeu;
            $antwort = $replyTo ?? $von;
            $info = [
                'uid' => $uid, 'uid_schluessel' => $uidSchluessel, 'id_schluessel' => $idSchluessel,
                'message_id' => $messageId, 'references' => pf_kopf($kopf, 'references'),
                'betreff' => trim(preg_replace('/\s+/', ' ', $betreff) ?? $betreff),
                'von' => $von[1], 'von_name' => pf_name_kuerzen($von[0]),
                'antwort_an' => $antwort[1], 'antwort_name' => pf_name_kuerzen($antwort[0]),
                'datum_ts' => strtotime(pf_kopf($kopf, 'date')) ?: 0,
                'kategorie' => $kl['kategorie'], 'dringend' => $kl['dringend'],
                'name' => pf_name($replyTo[0] ?? $von[0], $antwort[1], $textNeu),
                'telefon' => pf_telefonnummern($suchText), 'objekt' => pf_objektnummern($suchText),
                'adresse' => pf_adresse($suchText), 'termine' => pf_terminwuensche($textNeu),
                'anhaenge' => $mail['anhaenge'], 'text_voll' => $mail['text'], 'ergebnis' => '',
            ];
            if ($info['antwort_name'] === '' && $info['name'] !== '') $info['antwort_name'] = $info['name'];
            $liste[] = $info;
        }

        // Dringende in der INBOX markieren (\Flagged ändert den Ungelesen-Status nicht)
        foreach ($liste as &$info) {
            if ($info['dringend']) {
                $zaehler['dringend']++;
                if ($cfg['dringende_markieren'] && $imap->markieren($info['uid'], '\\Flagged')) $zaehler['markiert']++;
            }
        }
        unset($info);

        // Entwürfe: nicht für Newsletter, automatische Antworten und Absender ohne Antwortmöglichkeit
        if ($entwuerfe !== null) {
            $imap->waehlen($entwuerfe, true);
            foreach ($liste as &$info) {
                if (in_array($info['kategorie'], ['newsletter', 'auto'], true)) { $info['ergebnis'] = 'kein Entwurf (' . PF_KATEGORIEN[$info['kategorie']] . ')'; continue; }
                if ($info['antwort_an'] === '') { $info['ergebnis'] = 'kein Entwurf (keine gültige Absenderadresse)'; continue; }
                if (pf_ist_noreply($info['antwort_an'])) { $info['ergebnis'] = 'kein Entwurf (Absender nimmt keine Antworten an)'; continue; }
                if ($info['message_id'] !== '' && $imap->uidSuchen(['HEADER', 'In-Reply-To', PfImap::zitieren($info['message_id'])]) !== []) {
                    $info['ergebnis'] = 'Entwurf war schon vorhanden';
                    $zaehler['entwurf_vorhanden']++;
                    continue;
                }
                if ($imap->anhaengen($entwuerfe, pf_entwurf_nachricht($info, $cfg), ['\\Draft', '\\Seen'])) {
                    $info['ergebnis'] = 'Entwurf angelegt';
                    $zaehler['entwuerfe']++;
                } else {
                    $info['ergebnis'] = 'Entwurf konnte nicht angelegt werden';
                    $info['fehlgeschlagen'] = true;
                    $zaehler['fehler']++;
                }
            }
            unset($info);
        } else {
            foreach ($liste as &$info) $info['ergebnis'] = 'Entwürfe ausgeschaltet';
            unset($info);
        }
    } finally {
        $imap->abmelden();
        // Verarbeitete Mails merken (fehlgeschlagene Entwürfe werden im nächsten Lauf erneut versucht)
        foreach ($liste as $info) {
            if (!empty($info['fehlgeschlagen']) || $info['ergebnis'] === '') continue;
            $stand['gesehen'][$info['uid_schluessel']] = $heute;
            if ($info['id_schluessel'] !== '') $stand['gesehen'][$info['id_schluessel']] = $heute;
        }
        pf_stand_schreiben($stand);
    }

    $liste = array_values(array_filter($liste, fn($i) => $i['ergebnis'] !== ''));
    $zaehler['neu'] = count($liste);
    if ($liste && $cfg['uebersicht_senden']) $zaehler['uebersicht'] = pf_uebersicht_senden($liste, $cfg);
    return $zaehler;
}
