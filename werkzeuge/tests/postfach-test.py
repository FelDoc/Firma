#!/usr/bin/env python3
"""Test der E-Mail-Automatisierung (nalvo/api/postfach.php) gegen einen lokalen Dovecot.

Aufruf (als root, Dovecot muss installiert sein: apt-get install -y dovecot-imapd):
    python3 werkzeuge/tests/postfach-test.py [Arbeitsordner]

Der Arbeitsordner (Standard: $POSTFACH_TESTDIR oder /tmp/postfach-test) enthält Dovecot-Konfiguration,
Passwortdatei, Maildir, Zertifikat und Test-Konfigurationen. Er wird bei jedem Lauf neu angelegt.
Dovecot lauscht nur auf 127.0.0.1: 1143 ohne TLS, 1993 mit selbstsigniertem Zertifikat.
Es werden keine E-Mails verschickt: mail() schreibt über fakesendmail.sh in werkzeuge/tests/mails.log.
"""
import base64, email, email.policy, imaplib, json, os, re, shutil, signal, socket, subprocess, sys, time, urllib.request, urllib.error

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
API = os.path.join(REPO, 'nalvo', 'api')
MAILS = os.path.join(REPO, 'werkzeuge', 'tests', 'postfach-mails')
LOG = os.path.join(REPO, 'werkzeuge', 'tests', 'mails.log')
STAND = os.path.join(API, 'data', 'postfach-stand.php')
SPERRE = os.path.join(API, 'data', 'postfach.lock')
WD = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('POSTFACH_TESTDIR', '/tmp/postfach-test'))
# Das Maildir liegt außerhalb des Arbeitsordners, weil Dovecot Postfächer nicht als root öffnet
# und der Arbeitsordner (z. B. im Scratchpad) für andere Benutzer oft nicht erreichbar ist.
MAILDIR = os.environ.get('POSTFACH_MAILDIR', '/var/tmp/ruftakt-postfach-test')
BENUTZER = 'makler@example.com'
PASSWORT = 'Te"st\\pass wort'  # mit Anführungszeichen, Backslash und Leerzeichen: prüft das LOGIN-Quoting
SCHLUESSEL = 'testschluessel-0123456789abcdef'

# Erwartung je Test-Mail: Kategorie (None = darf nicht verarbeitet werden), dringend, Entwurf
ERWARTET = {
    '01': ('Besichtigung/Objektanfrage', False, True),
    '02': ('Verkauf/Bewertung', False, True),
    '03': ('Mieter/Hausverwaltung', True, True),
    '04': ('Rückrufbitte', False, True),
    '05': ('Termin/Absage', False, True),
    '06': ('Rechnung/Unterlagen', False, True),
    '07': ('Newsletter/Werbung', False, False),
    '08': ('Automatische Antwort', False, False),
    '09': ('Sonstiges', False, True),
    '10': (None, False, False),   # eigene Mail
    '11': ('Mieter/Hausverwaltung', False, True),
    '12': ('Besichtigung/Objektanfrage', False, True),
    '13': (None, False, False),   # schon gelesen
}

fehler = []
def pruefe(bedingung, text):
    print(('  ok    ' if bedingung else '  FEHLER ') + text)
    if not bedingung: fehler.append(text)

# ---------------------------------------------------------------- Dovecot vorbereiten
def dovecot_stoppen():
    pidfile = os.path.join(WD, 'run', 'master.pid')
    if os.path.exists(pidfile):
        try:
            os.kill(int(open(pidfile).read().strip()), signal.SIGTERM)
            time.sleep(1)
        except (ProcessLookupError, ValueError):
            pass

def dovecot_starten():
    dovecot_stoppen()
    shutil.rmtree(WD, ignore_errors=True)
    os.makedirs(os.path.join(WD, 'run'))
    shutil.rmtree(MAILDIR, ignore_errors=True)
    os.makedirs(MAILDIR)
    shutil.chown(MAILDIR, 'nobody', 'nogroup')
    subprocess.run(['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '2', '-subj', '/CN=localhost',
                    '-keyout', os.path.join(WD, 'key.pem'), '-out', os.path.join(WD, 'cert.pem')],
                   check=True, capture_output=True)
    hash_ = subprocess.run(['doveadm', 'pw', '-s', 'SHA512-CRYPT', '-p', PASSWORT], check=True, capture_output=True, text=True).stdout.strip()
    with open(os.path.join(WD, 'passwd'), 'w') as f:
        f.write(f'{BENUTZER}:{hash_}::::::\n')
    conf = f"""
protocols = imap
listen = 127.0.0.1
base_dir = {WD}/run
state_dir = {WD}/run/state
log_path = {WD}/dovecot.log
mail_location = maildir:{MAILDIR}/%u
disable_plaintext_auth = no
auth_mechanisms = plain login
ssl = yes
ssl_cert = <{WD}/cert.pem
ssl_key = <{WD}/key.pem
passdb {{
  driver = passwd-file
  args = scheme=SHA512-CRYPT {WD}/passwd
}}
userdb {{
  driver = static
  args = uid=nobody gid=nogroup home={MAILDIR}/%u
}}
service imap-login {{
  inet_listener imap {{
    address = 127.0.0.1
    port = 1143
  }}
  inet_listener imaps {{
    address = 127.0.0.1
    port = 1993
    ssl = yes
  }}
}}
service auth {{
  user = root
}}
service auth-worker {{
  user = root
}}
service anvil {{
  chroot =
}}
service imap-login {{
  chroot =
}}
namespace inbox {{
  inbox = yes
  separator = /
  mailbox "Entwürfe" {{
    special_use = \\Drafts
    auto = subscribe
  }}
  mailbox Sent {{
    special_use = \\Sent
    auto = subscribe
  }}
}}
"""
    with open(os.path.join(WD, 'dovecot.conf'), 'w') as f:
        f.write(conf)
    subprocess.run(['dovecot', '-c', os.path.join(WD, 'dovecot.conf')], check=True)
    for _ in range(50):
        try:
            socket.create_connection(('127.0.0.1', 1143), 0.2).close()
            return
        except OSError:
            time.sleep(0.1)
    raise SystemExit('Dovecot startet nicht, siehe ' + WD + '/dovecot.log')

def imap():
    m = imaplib.IMAP4('127.0.0.1', 1143)
    m.login(BENUTZER, PASSWORT)
    return m

def mails_einliefern():
    m = imap()
    for name in sorted(os.listdir(MAILS)):
        daten = open(os.path.join(MAILS, name), 'rb').read().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
        flags = r'(\Seen)' if name.startswith('13-') else '()'
        typ, _ = m.append('INBOX', flags, imaplib.Time2Internaldate(time.time()), daten)
        assert typ == 'OK', name
    m.logout()

# ---------------------------------------------------------------- Konfigurationen und Aufrufe
def konfig(name, **werte):
    basis = {'email': BENUTZER, 'passwort': PASSWORT, 'schluessel': SCHLUESSEL, 'absender_name': 'Makler Test',
             'signatur': 'Mit freundlichen Grüßen\nMakler Test', 'tage': 7, 'entwuerfe_anlegen': True,
             'dringende_markieren': True, 'uebersicht_senden': True, 'imap_host': '127.0.0.1', 'imap_port': 1143,
             'tls': False, 'uebersicht_an': 'inhaber@example.com', 'uebersicht_von': 'postfach@example.com'}
    basis.update(werte)
    pfad = os.path.join(WD, name)
    with open(pfad, 'w') as f:
        f.write('<?php\nreturn ' + php_wert(basis) + ';\n')
    return pfad

def php_wert(v):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, int): return str(v)
    if isinstance(v, dict): return '[' + ', '.join(php_wert(k) + ' => ' + php_wert(w) for k, w in v.items()) + ']'
    return "'" + str(v).replace('\\', '\\\\').replace("'", "\\'") + "'"

def php_lauf(konfigpfad):
    env = dict(os.environ, POSTFACH_CONFIG=konfigpfad)
    r = subprocess.run(['php', '-d', 'error_reporting=E_ALL', '-d', 'display_errors=stderr', '-d', 'log_errors=0',
                        '-d', 'sendmail_path=' + os.path.join(REPO, 'werkzeuge', 'tests', 'fakesendmail.sh'),
                        os.path.join(API, 'postfach.php')], env=env, capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr

def abruf_einfach(pfad):
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open('http://127.0.0.1:8806' + pfad, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

def ohne_warnungen(ausgabe):
    return not re.search(r'(Warning|Notice|Deprecated|Fatal error|Parse error)', ausgabe)

def zahl(ausgabe, feld):
    m = re.search(feld + r': (\d+)', ausgabe)
    return int(m.group(1)) if m else -1

def uebersichten():
    if not os.path.exists(LOG): return []
    teile = open(LOG, encoding='utf-8', errors='replace').read().split('=== MAIL ')[1:]
    aus = []
    for t in teile:
        roh = t.split('\n', 1)[1]
        msg = email.message_from_string(roh, policy=email.policy.default)
        aus.append((str(msg['Subject']), msg.get_content(), msg))
    return aus

# ---------------------------------------------------------------- Ablauf
def main():
    if not shutil.which('dovecot'):
        raise SystemExit('Dovecot fehlt: apt-get install -y dovecot-imapd')
    for p in (LOG, STAND, SPERRE):
        if os.path.exists(p): os.remove(p)
    print('Dovecot-Testumgebung in', WD)
    dovecot_starten()
    mails_einliefern()

    print('\n1. Syntax')
    for datei in ('postfach.php', 'postfach-lib.php', 'postfach-config.beispiel.php'):
        r = subprocess.run(['php', '-l', os.path.join(API, datei)], capture_output=True, text=True)
        pruefe(r.returncode == 0, 'php -l ' + datei)

    print('\n2. Fehlendes Passwort')
    code, aus = php_lauf(konfig('ohne-passwort.php', passwort=''))
    pruefe(code == 1 and 'kein Passwort' in aus and 'App-spezifisches Passwort' in aus, 'verständliche Meldung: ' + aus.strip()[:110])
    code, aus = php_lauf(konfig('falsches-passwort.php', passwort='falsch'))
    pruefe(code == 1 and 'Anmeldung am Postfach fehlgeschlagen' in aus, 'falsches Passwort gemeldet')
    code, aus = php_lauf(konfig('ohne-tls-fremd.php', imap_host='imap.example.com'))
    pruefe(code == 1 and "nur für imap_host 127.0.0.1" in aus, "tls => false bei fremdem Server abgelehnt")
    code, aus = php_lauf(konfig('fremde-domain.php', email='info@firma.example', imap_host=''))
    pruefe(code == 1 and 'imap_host' in aus, 'unbekannte Domain: Hinweis auf imap_host')

    print('\n3. Erster Lauf (ohne TLS, Port 1143)')
    test_konfig = konfig('test-config.php')
    code, aus = php_lauf(test_konfig)
    print('  ' + aus.strip())
    pruefe(code == 0 and ohne_warnungen(aus), 'Lauf ohne Fehler und ohne PHP-Warnungen')
    pruefe(zahl(aus, 'neu') == 11, 'neu: 11 (13 Mails, davon eine eigene und eine gelesene)')
    pruefe(zahl(aus, 'Entwürfe') == 9, '9 Entwürfe (ohne Newsletter und Abwesenheitsnotiz)')
    pruefe(zahl(aus, 'dringend') == 1 and 'markiert: 1' in aus, '1 dringend, markiert')
    pruefe(zahl(aus, 'übersprungen') == 1, 'eigene Mail übersprungen')
    pruefe('Betreff' not in aus and 'TESTMAIL' not in aus, 'Protokoll ohne Mailinhalte')

    # Übersicht auswerten
    ue = uebersichten()
    pruefe(len(ue) == 1, 'genau eine Übersicht-Mail im Log')
    betreff, text, msg = ue[0]
    pruefe(betreff == 'Postfach: 11 neue E-Mails, 1 dringend', 'Betreff der Übersicht: ' + betreff)
    pruefe(msg['To'] == 'inhaber@example.com', 'Übersicht an uebersicht_an')
    pruefe('TESTMAIL' not in text, 'Übersicht enthält keine Mailtexte')
    pruefe('Telefon: 0171 2345678' in text and 'Objekt: 98765432' in text, 'Telefon und Scout-ID erkannt')
    pruefe('+49 151 23456789' in text and 'Gartenstraße 7' in text, 'Telefon (+49) und Adresse bei Wasserschaden')
    pruefe('EFH-0815' in text and '21.12. um 15:30 Uhr' in text, 'Objekt-Nr. und Terminwunsch aus HTML-Mail')
    # Kategorie je Mail über den Betreff zuordnen
    bloecke = re.findall(r'^\d+\. (.+?) \| dringend: (JA|nein)\n   Von: (.+)\n   Betreff: (.+)\n(?:   (?!Entwurf|kein)(.+)\n)?   (.+)$', text, re.M)
    erkannt = {}
    for name in sorted(os.listdir(MAILS)):
        roh = open(os.path.join(MAILS, name), 'rb').read()
        b = email.message_from_bytes(roh, policy=email.policy.default)['Subject']
        b = re.sub(r'\s+', ' ', str(b)).strip()
        erkannt[name[:2]] = next((blk for blk in bloecke if blk[3].strip() == b), None)
    print('\n  Mail | erwartet                    | erkannt                     | dringend | Entwurf')
    for nr, (kat, dr, entwurf) in ERWARTET.items():
        blk = erkannt.get(nr)
        ist = blk[0] if blk else None
        ist_dr = blk is not None and blk[1] == 'JA'
        ist_entwurf = blk is not None and blk[5] == 'Entwurf angelegt'
        ok = ist == kat and ist_dr == dr and ist_entwurf == entwurf
        print(f'  {nr}   | {str(kat):27} | {str(ist):27} | {"ja" if ist_dr else "nein":8} | {"ja" if ist_entwurf else "nein"}' + ('' if ok else '   <-- FEHLER'))
        if not ok: fehler.append('Klassifikation Mail ' + nr)

    print('\n4. Postfach nach dem Lauf')
    m = imap()
    m.select('INBOX', readonly=True)
    _, d = m.uid('SEARCH', None, 'UNSEEN')
    pruefe(len(d[0].split()) == 12, 'alle 12 ungelesenen Originale weiterhin ungelesen')
    _, d = m.uid('SEARCH', None, 'FLAGGED')
    geflaggt = d[0].split()
    _, d2 = m.uid('FETCH', geflaggt[0], '(BODY.PEEK[HEADER.FIELDS (MESSAGE-ID)])') if geflaggt else (None, [(b'', b'')])
    pruefe(len(geflaggt) == 1 and b'test03.wasser' in d2[0][1], 'nur die Wasserschaden-Mail ist \\Flagged')
    m.logout()

    m = imap()
    typ, _ = m.select('"Entw&APw-rfe"', readonly=True)  # „Entwürfe“ in modifiziertem UTF-7
    pruefe(typ == 'OK', 'Entwürfe-Ordner (\\Drafts, Name „Entwürfe“) gefunden')
    _, d = m.uid('SEARCH', None, 'ALL')
    uids = d[0].split()
    pruefe(len(uids) == 9, f'{len(uids)} Entwürfe im Ordner')
    entwuerfe = {}
    alle_flags_ok = True
    for u in uids:
        _, f = m.uid('FETCH', u, '(FLAGS BODY.PEEK[])')
        flags = f[0][0].decode()
        if '\\Draft' not in flags or '\\Seen' not in flags: alle_flags_ok = False
        msg = email.message_from_bytes(f[0][1], policy=email.policy.default)
        entwuerfe[str(msg['In-Reply-To'])] = msg
    m.logout()
    pruefe(alle_flags_ok, 'alle Entwürfe mit \\Draft und \\Seen')
    e1 = entwuerfe.get('<test01.portal@immoportal.example.com>')
    pruefe(e1 is not None, 'Entwurf zur Portal-Anfrage vorhanden')
    if e1:
        body = e1.get_content().replace('\r\n', '\n')
        pruefe(e1['To'].addresses[0].addr_spec == 'jana.beispiel@example.org', 'To = Reply-To (Interessentin, nicht Portal)')
        pruefe(str(e1['Subject']) == 'Re: Kontaktanfrage zu Ihrem Inserat Scout-ID 98765432', 'Betreff „Re: …“')
        pruefe(str(e1['References']).endswith('<test01.portal@immoportal.example.com>'), 'References gesetzt')
        pruefe(e1['Message-ID'] is not None and e1['Date'] is not None, 'Message-ID und Date gesetzt')
        pruefe(e1.get_content_type() == 'text/plain' and e1.get_content_charset() == 'utf-8'
               and e1['Content-Transfer-Encoding'] == 'quoted-printable', 'text/plain; charset=UTF-8, quoted-printable')
        pruefe(body.startswith('Guten Tag Jana Beispiel,'), 'persönliche Anrede mit Namen')
        pruefe('98765432' in body and '[Terminvorschlag]' in body and 'Donnerstag ab 17 Uhr' in body, 'Bezug auf Objekt, Platzhalter, Terminwunsch')
        pruefe('Am 14.12.2026 um 09:12 schrieb' in body and '> Sie haben eine neue Kontaktanfrage' in body, 'Original zitiert')
        pruefe('Mit freundlichen Grüßen\nMakler Test' in body, 'Signatur')
        print('\n  --- Beispiel-Entwurf (Mail 01) ---\n  ' + body[:900].replace('\n', '\n  ') + '\n  ---')
    e5 = entwuerfe.get('<test05.absage@example.com>')
    pruefe(e5 is not None and str(e5['References']) == '<alt-000@example.com> <alt-001@example.com> <test05.absage@example.com>', 'References-Kette bei Antwort auf Antwort')
    e4 = entwuerfe.get('<test04.rueckruf@example.com>')
    pruefe(e4 is not None and str(e4['Subject']) == 'Re: Bitte um Rückruf' and 'Guten Tag Tom Tester,' in e4.get_content()
           and '030 / 1234567' in e4.get_content(), 'Rückruf: Name aus Signatur, Telefonnummer, RFC-2047-Betreff')
    e3 = entwuerfe.get('<test03.wasser@example.org>')
    pruefe(e3 is not None and 'Guten Tag Petra Probe,' in e3.get_content() and 'umgehend' in e3.get_content(), 'Wasserschaden: „Nachname, Vorname“ umgedreht, dringende Vorlage')
    pruefe(all('!' not in e.get_content().split('\nAm ')[0] for e in entwuerfe.values()), 'keine Ausrufezeichen in den Entwürfen')
    pruefe(not re.search(r'\d+[.,]?\d*\s?(€|Euro)', ' '.join(e.get_content().split('\nAm ')[0] for e in entwuerfe.values())), 'keine Preise in den Entwürfen')

    print('\n5. Zweiter Lauf (nichts doppelt)')
    code, aus = php_lauf(test_konfig)
    print('  ' + aus.strip())
    pruefe(code == 0 and zahl(aus, 'neu') == 0 and zahl(aus, 'Entwürfe') == 0, 'nichts neu verarbeitet')
    pruefe(len(uebersichten()) == 1, 'keine zweite Übersicht')

    print('\n6. TLS-Lauf (Port 1993, selbstsigniert) mit gelöschtem Stand')
    os.remove(STAND)
    code, aus = php_lauf(konfig('test-config-tls.php', imap_port=1993, tls=True, tls_zertifikat_pruefen=False, uebersicht_senden=False))
    print('  ' + aus.strip())
    pruefe(code == 0 and ohne_warnungen(aus), 'TLS-Verbindung funktioniert')
    pruefe(zahl(aus, 'Entwürfe') == 0 and zahl(aus, 'Entwurf schon vorhanden') == 9, 'vorhandene Entwürfe erkannt (In-Reply-To), keine Dubletten')
    code, aus = php_lauf(konfig('test-config-tls-streng.php', imap_port=1993, tls=True, uebersicht_senden=False))
    pruefe(code == 1 and 'TLS' in aus, 'selbstsigniertes Zertifikat bei strenger Prüfung abgelehnt')

    print('\n7. Aufruf über das Web (php -S)')
    srv = subprocess.Popen(['php', '-d', 'sendmail_path=' + os.path.join(REPO, 'werkzeuge', 'tests', 'fakesendmail.sh'),
                            '-S', '127.0.0.1:8806', '-t', os.path.join(REPO, 'nalvo')],
                           env=dict(os.environ, POSTFACH_CONFIG=test_konfig), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(0.8)
        def abruf(q):
            try:
                with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8806/api/postfach.php' + q), timeout=60) as r:
                    return r.status, r.read().decode()
            except urllib.error.HTTPError as e:
                return e.code, e.read().decode()
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        urllib.request.install_opener(opener)
        pruefe(abruf('')[0] == 403, 'ohne Schlüssel: 403')
        pruefe(abruf('?schluessel=falsch')[0] == 403, 'falscher Schlüssel: 403')
        s, b = abruf('?schluessel=' + SCHLUESSEL)
        daten = json.loads(b) if b.startswith('{') else {}
        pruefe(s == 200 and daten.get('ok') is True and daten.get('neu') == 0, 'richtiger Schlüssel: 200, JSON ' + b[:120])
    finally:
        srv.terminate()
    srv = subprocess.Popen(['php', '-S', '127.0.0.1:8806', '-t', os.path.join(REPO, 'nalvo')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(0.8)
        pruefe(abruf_einfach('/api/postfach-lib.php') == 404, 'postfach-lib.php direkt aufgerufen: 404 (zusätzlich .htaccess)')
    finally:
        srv.terminate()

    print('\n8. Aufräumen')
    for p in (LOG, STAND, SPERRE, STAND + '.tmp'):
        if os.path.exists(p): os.remove(p)
    dovecot_stoppen()
    shutil.rmtree(MAILDIR, ignore_errors=True)
    pruefe(not os.path.exists(STAND) and not os.path.exists(LOG), 'Testreste gelöscht (mails.log, postfach-stand.php)')

    print('\nErgebnis:', 'alle Prüfungen bestanden' if not fehler else f'{len(fehler)} Fehler: ' + '; '.join(fehler))
    sys.exit(1 if fehler else 0)

if __name__ == '__main__':
    main()
