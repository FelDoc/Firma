# Postfach-Vorschau (E-Mail-Automatisierung) für die Nalvo-Startseite
from nalvo_shell import I

CLIP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m21.4 11.1-9.2 9.2a6 6 0 0 1-8.5-8.5l9.2-9.2a4 4 0 0 1 5.7 5.7l-9.2 9.2a2 2 0 0 1-2.8-2.8l8.5-8.5"/></svg>'
SPARK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.8 2.8L16.5 9.5"/></svg>'

STATUS = {
    'auto': ('teal', 'Beantwortet'),
    'review': ('warn', 'Zur Freigabe'),
    'filed': ('', 'Aussortiert'),
}

# id, Initialen, Absender, Zeit, Betreff, Thema-Tag (Text, Klasse), Status, Mailtext, erkannt (Liste), Antwort, Antwort-Status, Anhang, Begründung
MAILS = [
    dict(id='expose', ini='AB', who='Anna Berger', time='09:12', when='heute, 09:12',
         subj='Exposé-Anfrage: 3-Zimmer-Wohnung Gartenstraße', topic=('Exposé', ''), status='auto',
         text=['Guten Tag,', 'ich habe Ihre Anzeige für die 3-Zimmer-Wohnung in der Gartenstraße gesehen. Können Sie mir das Exposé schicken? Gibt es diese Woche noch einen Besichtigungstermin?', 'Viele Grüße<br>Anna Berger'],
         facts=[('Thema', 'Exposé-Anfrage'), ('Objekt', '3-Zimmer-Wohnung, Gartenstraße'), ('Priorität', 'Normal'), ('Nächster Schritt', 'Exposé senden, Termine anbieten')],
         reply=['Guten Tag Frau Berger,', 'vielen Dank für Ihr Interesse an der 3-Zimmer-Wohnung in der Gartenstraße. Das Exposé finden Sie im Anhang. Für eine Besichtigung sind diese Woche noch Termine frei: Donnerstag um 17:30 Uhr oder Freitag um 10:00 Uhr. Antworten Sie einfach auf diese Mail, dann trage ich den Termin für Sie ein.', 'Freundliche Grüße<br>Muster Immobilien'],
         sent='Automatisch gesendet um 09:13', attach='Exposé_Gartenstraße.pdf', why=''),
    dict(id='wasser', ini='MS', who='Miriam Sommer', time='07:58', when='heute, 07:58',
         subj='Wasserschaden im Bad', topic=('Dringend', 'danger'), status='review',
         text=['Guten Morgen,', 'im Bad tropft seit heute Nacht Wasser von der Decke. Bitte melden Sie sich so schnell wie möglich, ich bin den ganzen Tag zu Hause.', 'Miriam Sommer'],
         facts=[('Thema', 'Schadensmeldung'), ('Objekt', 'Mietobjekt Lindenweg'), ('Priorität', 'Dringend, markiert'), ('Nächster Schritt', 'Rückruf, Handwerker beauftragen')],
         reply=['Guten Morgen Frau Sommer,', 'danke für Ihre schnelle Meldung. Wir kümmern uns heute darum und rufen Sie innerhalb der nächsten Stunde an, um einen Termin mit dem Handwerker abzustimmen.', 'Freundliche Grüße<br>Muster Immobilien'],
         sent='', attach='', why='Dringende Anliegen bleiben immer bei Ihnen. Nalvo schickt nichts ohne Ihre Freigabe.'),
    dict(id='nebenkosten', ini='TK', who='Thomas Keller', time='08:47', when='heute, 08:47',
         subj='Frage zur Nebenkostenabrechnung 2025', topic=('Verwaltung', ''), status='review',
         text=['Hallo,', 'in der Abrechnung ist die Position Hausmeister deutlich höher als im Vorjahr. Können Sie mir erklären, woran das liegt?', 'Gruß<br>Thomas Keller'],
         facts=[('Thema', 'Nebenkostenabrechnung'), ('Objekt', 'Mietobjekt Waldweg'), ('Priorität', 'Normal'), ('Nächster Schritt', 'Position prüfen, Rückmeldung geben')],
         reply=['Guten Tag Herr Keller,', 'vielen Dank für Ihre Nachricht. Ich prüfe die Position Hausmeister in der Nebenkostenabrechnung 2025 und melde mich bis Freitag mit einer Erklärung bei Ihnen.', 'Freundliche Grüße<br>Muster Immobilien'],
         sent='', attach='', why='Inhaltliche Rückfrage: Der Entwurf wartet, bis Sie ihn geprüft haben.'),
    dict(id='angebot', ini='JW', who='Jonas Weber', time='08:20', when='heute, 08:20',
         subj='Kaufpreisangebot Einfamilienhaus Waldweg', topic=('Wichtig', 'warn'), status='review',
         text=['Sehr geehrte Damen und Herren,', 'nach der Besichtigung am Samstag möchten wir ein Angebot für das Einfamilienhaus abgeben. Die Finanzierungsbestätigung unserer Bank liegt vor und kann nachgereicht werden.', 'Mit freundlichen Grüßen<br>Jonas Weber'],
         facts=[('Thema', 'Kaufangebot'), ('Objekt', 'Einfamilienhaus, Waldweg'), ('Priorität', 'Hoch'), ('Nächster Schritt', 'Mit Eigentümern abstimmen')],
         reply=['Sehr geehrter Herr Weber,', 'vielen Dank für Ihr Angebot für das Einfamilienhaus am Waldweg. Ich bespreche es mit den Eigentümern und melde mich bis Mittwoch bei Ihnen.', 'Freundliche Grüße<br>Muster Immobilien'],
         sent='', attach='', why='Verhandlungen gehen nur mit Ihrer Freigabe raus.'),
    dict(id='termin', ini='LH', who='Lena Hoffmann', time='Gestern', when='gestern, 18:05',
         subj='Besichtigung am Donnerstag verschieben', topic=('Termin', ''), status='auto',
         text=['Hallo,', 'ich schaffe es am Donnerstag um 17:30 Uhr leider nicht. Geht auch ein anderer Tag?', 'Viele Grüße<br>Lena Hoffmann'],
         facts=[('Thema', 'Terminänderung'), ('Objekt', '3-Zimmer-Wohnung, Gartenstraße'), ('Priorität', 'Normal'), ('Nächster Schritt', 'Neue Termine vorschlagen')],
         reply=['Hallo Frau Hoffmann,', 'kein Problem. Ich kann Ihnen Freitag um 16:00 Uhr oder Montag um 18:00 Uhr anbieten. Welcher Termin passt Ihnen?', 'Freundliche Grüße<br>Muster Immobilien'],
         sent='Automatisch gesendet um 18:06', attach='', why=''),
    dict(id='newsletter', ini='IM', who='Immobilienmarkt-Newsletter', time='Gestern', when='gestern, 07:00',
         subj='Marktbericht Dezember', topic=('Newsletter', ''), status='filed',
         text=['Die wichtigsten Entwicklungen auf dem regionalen Immobilienmarkt im Überblick. Jetzt lesen.'],
         facts=[('Thema', 'Newsletter'), ('Objekt', 'kein Bezug'), ('Priorität', 'Niedrig'), ('Nächster Schritt', 'In Ordner „Newsletter“ verschoben')],
         reply=[], sent='', attach='', why=''),
]


def _item(m, first):
    cls, label = STATUS[m['status']]
    topic, tcls = m['topic']
    return f'''              <li data-status="{m['status']}" data-id="{m['id']}" data-arrive="Neu"><button type="button" class="mail-item" aria-controls="mv-{m['id']}"{' aria-current="true"' if first else ''}>
                <span class="avatar" aria-hidden="true">{m['ini']}</span>
                <span class="mi-main"><span class="mi-top"><b>{m['who']}</b><time>{m['time']}</time></span><span class="mi-subj">{m['subj']}</span><span class="mi-tags"><span class="tag {tcls}" data-topic>{topic}</span><span class="tag {cls}" data-status-tag>{label}</span></span></span>
              </button></li>'''


def _view(m, first):
    facts = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in m['facts'])
    text = ''.join(f'<p>{p}</p>' for p in m['text'])
    if m['status'] == 'filed':
        reply = f'''                  <div class="mv-reply" data-state="filed" data-step="2">
                    <div class="mv-reply-head"><b>Keine Antwort nötig</b><span class="tag">Aussortiert</span></div>
                    <p class="mv-why">Werbung und Newsletter sortiert Nalvo aus, damit sie Ihren Posteingang nicht füllen.</p>
                  </div>'''
    else:
        draft = ''.join(f'<p>{p}</p>' for p in m['reply'])
        attach = f'<div class="mv-attach">{CLIP}{m["attach"]}</div>' if m['attach'] else ''
        if m['status'] == 'auto':
            head = f'<b>Antwort von Nalvo</b><span class="tag teal" data-reply-tag>{m["sent"]}</span>'
            actions = ''
        else:
            head = '<b>Antwortentwurf von Nalvo</b><span class="tag warn" data-reply-tag>Wartet auf Ihre Freigabe</span>'
            actions = '<div class="mv-actions"><button type="button" class="btn" data-approve data-to="auto" data-label="Beantwortet" data-done="Von Ihnen freigegeben und gesendet um">Freigeben und senden</button><button type="button" class="btn ghost" data-edit aria-pressed="false">Bearbeiten</button></div>'
        why = f'<p class="mv-why" data-why>{m["why"]}</p>' if m['why'] else ''
        reply = f'''                  <div class="mv-reply" data-state="{m['status']}" data-step="2">
                    <div class="mv-reply-head">{head}</div>
                    <div class="mv-draft" data-draft>{draft}</div>
                    {attach}{actions}{why}
                  </div>'''
    return f'''                <article class="mail-view" id="mv-{m['id']}" data-view="{m['id']}" data-typing0="Nalvo liest die Mail" aria-labelledby="mv-{m['id']}-t"{'' if first else ' hidden'}>
                  <h3 id="mv-{m['id']}-t">{m['subj']}</h3>
                  <p class="mv-from"><span class="avatar" aria-hidden="true">{m['ini']}</span><span><b>{m['who']}</b><small>{m['when']}</small></span></p>
                  <div class="mv-text">{text}</div>
                  <div class="mv-nalvo" data-step="1" data-typing="Nalvo schreibt die Antwort">
                    <p class="mv-detect"><span class="mini-icon">{SPARK}</span><b>Nalvo hat erkannt</b></p>
                    <dl class="mv-facts">{facts}</dl>
                  </div>
{reply}
                </article>'''


def section(logo_small):
    counts = {k: sum(1 for m in MAILS if m['status'] == k) for k in STATUS}
    filters = [('alle', 'Alle', len(MAILS)), ('review', 'Zur Freigabe', counts['review']), ('auto', 'Beantwortet', counts['auto']), ('filed', 'Aussortiert', counts['filed'])]
    fl = '\n'.join(f'                <button type="button" class="mail-filter" data-filter="{k}" aria-pressed="{"true" if k == "alle" else "false"}">{t} <span data-count="{k}">{n}</span></button>' for k, t, n in filters)
    items = '\n'.join(_item(m, i == 0) for i, m in enumerate(MAILS))
    views = '\n'.join(_view(m, i == 0) for i, m in enumerate(MAILS))
    return f'''    <section class="section" id="postfach" aria-labelledby="postfach-title">
      <div class="wrap">
        <div class="section-head split">
          <div>
            <h2 id="postfach-title">So sortiert Nalvo Ihr Postfach</h2>
            <p>Jede eingehende Mail bekommt ein Thema und einen Antwortentwurf. Routinefälle gehen automatisch raus, alles Wichtige wartet auf Ihre Freigabe. Klicken Sie sich durch das Beispiel.</p>
          </div>
          <a class="text-link" href="leistungen/#e-mail"><span>E-Mail-Automatisierung im Detail</span>{I['arrow']}</a>
        </div>
        <div class="app mail-app" id="mail-app" data-inbox>
          <div class="app-bar" aria-hidden="true">
            <div class="app-dots"><i></i><i></i><i></i></div>
            <div class="app-title">{logo_small}Nalvo · Postfach</div>
            <div class="app-status"><span class="live-dot"></span><span class="long">Beispiel mit Musterdaten</span></div>
          </div>
          <div class="mail-body">
            <div class="mail-side">
              <div class="mail-filters" role="group" aria-label="Postfach filtern">
{fl}
              </div>
              <ul class="mail-list" aria-label="Eingegangene E-Mails">
{items}
              </ul>
            </div>
            <div class="mail-main" id="mail-main">
{views}
            </div>
          </div>
        </div>
      </div>
    </section>'''


CSS = '''
/* ---------- Postfach-Vorschau (E-Mail-Automatisierung) ---------- */
.mail-app .btn { pointer-events: auto; }
.mail-body { display: grid; grid-template-columns: 360px minmax(0, 1fr); min-height: 620px; }
.mail-side { border-right: 1px solid var(--line); background: var(--surface); display: flex; flex-direction: column; min-width: 0; }
.mail-filters { display: flex; flex-wrap: wrap; gap: 6px; padding: 12px; border-bottom: 1px solid var(--line); }
.mail-filters::-webkit-scrollbar { display: none; }
.mail-filter { flex: none; min-height: 36px; padding: 0 12px; border-radius: 999px; border: 1px solid var(--line); background: transparent; color: var(--muted); font: inherit; font-size: 13px; font-weight: 650; cursor: pointer; display: inline-flex; align-items: center; gap: 6px; transition: background .15s, color .15s, border-color .15s; }
.mail-filter span { min-width: 20px; height: 20px; padding: 0 6px; border-radius: 999px; background: var(--bg-alt); color: var(--text); font-size: 11.5px; display: inline-grid; place-items: center; font-variant-numeric: tabular-nums; }
.mail-filter:hover { border-color: var(--line-strong); color: var(--text); }
.mail-filter[aria-pressed="true"] { background: var(--text); border-color: var(--text); color: var(--bg); }
.mail-filter[aria-pressed="true"] span { background: var(--bg); color: var(--text); }
.mail-list { list-style: none; margin: 0; padding: 8px; display: grid; gap: 2px; align-content: start; }
.mail-list li[hidden] { display: none; }
.mail-item { width: 100%; text-align: left; display: grid; grid-template-columns: 34px minmax(0, 1fr); gap: 10px; padding: 10px; border-radius: 12px; border: 0; background: transparent; color: inherit; font: inherit; cursor: pointer; transition: background .15s; }
.mail-item:hover { background: var(--bg-alt); }
.mail-item[aria-current="true"] { background: var(--accent-soft); }
.mail-item[aria-current="true"] .avatar { background: var(--teal); color: #06232A; }
.mi-main { min-width: 0; display: block; }
.mi-top { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; font-size: 13.5px; }
.mi-top b { font-weight: 650; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mi-top time { flex: none; color: var(--muted); font-size: 12px; }
.mi-subj { display: block; margin-top: 1px; font-size: 13px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mi-tags { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 7px; }
.tag.danger { background: rgba(220, 38, 38, .12); color: #B42318; }
:root[data-mode="dark"] .tag.danger { color: #FCA5A5; }
@media (prefers-color-scheme: dark) { :root:not([data-mode="light"]) .tag.danger { color: #FCA5A5; } }
.mail-main { background: var(--surface-2); padding: 24px; min-width: 0; }
.mail-view h3 { font-size: 19px; line-height: 1.3; letter-spacing: -.015em; }
.mv-from { display: flex; align-items: center; gap: 10px; margin-top: 12px; font-size: 14px; }
.mv-from b { display: block; font-weight: 650; }
.mv-from small { display: block; color: var(--muted); font-size: 12.5px; }
.mv-text { margin-top: 16px; padding: 16px 18px; background: var(--surface); border: 1px solid var(--line); border-radius: 14px; font-size: 14px; line-height: 1.6; }
.mv-text p + p, .mv-draft p + p { margin-top: 8px; }
.mv-nalvo { margin-top: 14px; padding: 14px 16px; border-radius: 14px; border: 1px dashed var(--line-strong); }
.mv-detect { display: flex; align-items: center; gap: 10px; font-size: 13.5px; }
.mv-detect .mini-icon { width: 30px; height: 30px; border-radius: 9px; }
.mv-detect .mini-icon svg { width: 16px; height: 16px; }
.mv-facts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 20px; margin: 12px 0 0; }
.mv-facts dt { color: var(--muted); font-size: 12px; }
.mv-facts dd { margin: 1px 0 0; font-size: 13.5px; font-weight: 600; }
.mv-reply { margin-top: 14px; padding: 16px 18px; background: var(--surface); border: 1px solid var(--line); border-radius: 14px; box-shadow: var(--shadow); }
.mv-reply-head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 12px; font-size: 13.5px; }
.mv-draft { margin-top: 10px; font-size: 14px; line-height: 1.6; border-radius: 8px; }
.mv-draft[contenteditable="true"] { outline: 2px solid var(--accent); outline-offset: 6px; background: var(--surface-2); }
.mv-attach { display: inline-flex; align-items: center; gap: 8px; margin-top: 12px; padding: 7px 11px; border-radius: 9px; background: var(--bg-alt); font-size: 13px; font-weight: 600; }
.mv-attach svg { width: 15px; height: 15px; }
.mv-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
.mv-actions .btn { min-height: 44px; padding: 0 16px; font-size: 14px; border-radius: 11px; }
.mv-why { margin-top: 10px; font-size: 12.5px; color: var(--muted); }
.mv-typing { display: inline-flex; align-items: center; gap: 10px; margin-top: 10px; color: var(--muted); font-size: 13.5px; }
.mv-typing .typing { padding: 0; }
@media (max-width: 860px) {
  .mail-body { grid-template-columns: 1fr; min-height: 0; }
  .mail-side { border-right: 0; border-bottom: 1px solid var(--line); }
  .mail-main { padding: 18px 14px; }
}
@media (max-width: 520px) {
  .mv-facts { grid-template-columns: 1fr; }
  .mv-text, .mv-reply { padding: 14px; }
  .mv-actions .btn { flex: 1 1 100%; }
}
'''
