# Anrufprotokoll-Vorschau (KI-Telefonie) für die Nalvo-Leistungsseite
from nalvo_shell import I

SPARK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/></svg>'
GREET = ('ai', 'Guten Tag, hier spricht der KI-Assistent von Muster Immobilien. Wie kann ich Ihnen helfen?')

STATUS = {
    'termin': ('teal', 'Termin eingetragen'),
    'rueckruf': ('warn', 'Rückruf offen'),
    'durch': ('warn', 'Durchgestellt'),
    'done': ('teal', 'Erledigt'),
}
FILTERS = [('alle', 'Alle'), ('termin', 'Termine'), ('rueckruf', 'Rückruf'), ('durch', 'Durchgestellt'), ('done', 'Erledigt')]

CALLS = [
    dict(id='anna', ini='AB', who='Anna Berger', time='16:42', when='Mobil · heute, 16:42 · 2:18 min',
         title='Besichtigung 3-Zimmer-Wohnung', topic=('Besichtigung', ''), status='termin',
         lines=[GREET,
                ('caller', 'Ich interessiere mich für die 3-Zimmer-Wohnung in der Gartenstraße. Kann ich sie diese Woche noch ansehen?'),
                ('sys', 'Nalvo prüft freie Besichtigungstermine'),
                ('ai', 'Gern. Am Donnerstag um 17:30 Uhr ist noch ein Termin frei. Passt Ihnen das?'),
                ('caller', 'Ja, Donnerstag um halb sechs passt gut.'),
                ('ai', 'Dann habe ich Sie für Donnerstag um 17:30 Uhr eingetragen. Bis dann, Frau Berger.')],
         facts=[('Name', 'Anna Berger'), ('Rückrufnummer', 'Mobil, erfasst'), ('Objekt', '3-Zimmer-Wohnung, Gartenstraße'), ('Anliegen', 'Besichtigung'), ('Ergebnis', 'Besichtigung Do, 17:30 Uhr eingetragen'), ('Wortlaut', 'Mit Einwilligung gespeichert')],
         result='Termin eingetragen: Do, 17:30 Uhr', rcls='teal',
         note='Anna Berger möchte die 3-Zimmer-Wohnung in der Gartenstraße besichtigen. Besichtigung am Donnerstag um 17:30 Uhr eingetragen, Rückrufnummer liegt vor.',
         action=None, why='Notiz und Termin wurden Ihnen per E-Mail geschickt.'),
    dict(id='thomas', ini='TK', who='Thomas Keller', time='15:58', when='Festnetz · heute, 15:58 · 1:34 min',
         title='Exposé Einfamilienhaus Waldweg', topic=('Exposé', ''), status='done',
         lines=[GREET,
                ('caller', 'Ich hätte gern das Exposé für das Einfamilienhaus am Waldweg.'),
                ('ai', 'Gern. Ich schicke es Ihnen per E-Mail. Ist die Adresse aus Ihrer letzten Nachricht an uns noch aktuell?'),
                ('caller', 'Ja, genau die.'),
                ('ai', 'Danke, Herr Keller. Das Exposé ist unterwegs. Möchten Sie auch einen Besichtigungstermin?'),
                ('caller', 'Erst einmal nicht, danke.')],
         facts=[('Name', 'Thomas Keller'), ('Rückrufnummer', 'Festnetz, erfasst'), ('Objekt', 'Einfamilienhaus, Waldweg'), ('Anliegen', 'Exposé anfordern'), ('Ergebnis', 'Exposé per E-Mail verschickt'), ('Wortlaut', 'Mit Einwilligung gespeichert')],
         result='Erledigt: Exposé verschickt', rcls='teal',
         note='Thomas Keller hat das Exposé für das Einfamilienhaus am Waldweg angefordert. Es wurde an die bekannte E-Mail-Adresse geschickt. Besichtigung vorerst nicht gewünscht.',
         action=None, why='Die Notiz wurde Ihnen per E-Mail geschickt.'),
    dict(id='miriam', ini='MS', who='Miriam Sommer', time='14:20', when='Mobil · heute, 14:20 · 0:48 min',
         title='Wasserschaden im Bad', topic=('Dringend', 'danger'), status='durch',
         lines=[GREET,
                ('caller', 'Bei mir im Bad tropft Wasser von der Decke. Das muss sich heute noch jemand ansehen.'),
                ('ai', 'Das ist dringend. Ich verbinde Sie sofort mit einem Mitarbeiter. Bleiben Sie bitte dran.'),
                ('sys', 'An Ihr Mobiltelefon durchgestellt')],
         facts=[('Name', 'Miriam Sommer'), ('Rückrufnummer', 'Mobil, erfasst'), ('Objekt', 'Mietobjekt Lindenweg'), ('Anliegen', 'Wasserschaden, dringend'), ('Ergebnis', 'An Sie durchgestellt'), ('Wortlaut', 'Mit Einwilligung gespeichert')],
         result='An Sie durchgestellt um 14:21', rcls='warn',
         note='Miriam Sommer meldet einen Wasserschaden im Bad (Wasser tropft von der Decke). Anruf wurde als dringend erkannt und an Ihr Mobiltelefon durchgestellt.',
         action=('Als erledigt markieren', 'done', 'Erledigt', 'Als erledigt markiert um'), why='Wann Nalvo durchstellt und an wen, legen wir bei der Einrichtung gemeinsam mit Ihnen fest.'),
    dict(id='jonas', ini='JW', who='Jonas Weber', time='12:05', when='Mobil · heute, 12:05 · 1:52 min',
         title='Beratung Gewerbefläche', topic=('Gewerbe', ''), status='rueckruf',
         lines=[GREET,
                ('caller', 'Ich suche eine Bürofläche, etwa 200 Quadratmeter, und hätte gern eine Beratung.'),
                ('ai', 'Dafür ruft Sie ein Kollege gern zurück. Wann passt es Ihnen am besten?'),
                ('caller', 'Morgen zwischen 9 und 11 Uhr.'),
                ('ai', 'Ich habe den Rückruf für morgen zwischen 9 und 11 Uhr eingetragen. Vielen Dank, Herr Weber.')],
         facts=[('Name', 'Jonas Weber'), ('Rückrufnummer', 'Mobil, erfasst'), ('Objekt', 'Gewerbefläche, Bürohaus am Markt'), ('Anliegen', 'Beratung, ca. 200 m² Bürofläche'), ('Ergebnis', 'Rückruf im Kalender eingetragen'), ('Wortlaut', 'Mit Einwilligung gespeichert')],
         result='Rückruf morgen, 9–11 Uhr', rcls='warn',
         note='Jonas Weber sucht eine Bürofläche mit etwa 200 m² und wünscht eine Beratung. Rückruf morgen zwischen 9 und 11 Uhr im Kalender eingetragen.',
         action=('Als erledigt markieren', 'done', 'Erledigt', 'Rückruf erledigt um'), why='Der Rückruf steht in Ihrem Kalender.'),
    dict(id='lena', ini='LH', who='Lena Hoffmann', time='10:31', when='Mobil · heute, 10:31 · 1:40 min',
         title='Besichtigung Einfamilienhaus Waldweg', topic=('Besichtigung', ''), status='termin',
         lines=[GREET,
                ('caller', 'Ist das Einfamilienhaus am Waldweg noch zu haben? Ich würde es gern ansehen.'),
                ('ai', 'Ja, das Haus ist noch verfügbar. Am Mittwoch um 10:00 Uhr ist ein Besichtigungstermin frei. Passt Ihnen das?'),
                ('caller', 'Mittwochvormittag passt.'),
                ('ai', 'Dann habe ich Sie eingetragen. Bis Mittwoch, Frau Hoffmann.')],
         facts=[('Name', 'Lena Hoffmann'), ('Rückrufnummer', 'Mobil, erfasst'), ('Objekt', 'Einfamilienhaus, Waldweg'), ('Anliegen', 'Besichtigung'), ('Ergebnis', 'Besichtigung Mi, 10:00 Uhr eingetragen'), ('Wortlaut', 'Mit Einwilligung gespeichert')],
         result='Termin eingetragen: Mi, 10:00 Uhr', rcls='teal',
         note='Lena Hoffmann interessiert sich für das Einfamilienhaus am Waldweg. Besichtigung am Mittwoch um 10:00 Uhr eingetragen.',
         action=None, why='Notiz und Termin wurden Ihnen per E-Mail geschickt.'),
    dict(id='peter', ini='PS', who='Peter Schulz', time='09:12', when='Festnetz · heute, 09:12 · 1:05 min',
         title='Frage zu Bewerbungsunterlagen', topic=('Standardfrage', ''), status='done',
         lines=[GREET,
                ('caller', 'Welche Unterlagen brauche ich für eine Mietbewerbung bei Ihnen?'),
                ('ai', 'Wir benötigen eine Selbstauskunft, die letzten drei Gehaltsnachweise und eine Kopie Ihres Ausweises. Soll ich Ihnen die Liste per E-Mail schicken?'),
                ('caller', 'Ja, gern.'),
                ('ai', 'Die Liste ist unterwegs. Vielen Dank für Ihren Anruf, Herr Schulz.')],
         facts=[('Name', 'Peter Schulz'), ('Rückrufnummer', 'Festnetz, erfasst'), ('Objekt', 'kein bestimmtes'), ('Anliegen', 'Frage zu Bewerbungsunterlagen'), ('Ergebnis', 'Aus der Wissensbasis beantwortet'), ('Wortlaut', 'Mit Einwilligung gespeichert')],
         result='Erledigt: Frage beantwortet', rcls='teal',
         note='Peter Schulz hat nach den Unterlagen für eine Mietbewerbung gefragt. Antwort aus der Wissensbasis gegeben, Liste per E-Mail geschickt.',
         action=None, why='Die Antworten auf Standardfragen legen wir bei der Einrichtung gemeinsam mit Ihnen an.'),
]


def _line(kind, text, step, typing=''):
    t = f' data-typing="{typing}"' if typing else ''
    if kind == 'sys':
        return f'<div class="sys" data-step="{step}"{t}>{I["search"] if "prüft" in text else I["forward"]}{text}</div>'
    who = 'Nalvo' if kind == 'ai' else 'Anrufer'
    return f'<div class="msg-row {kind}" data-step="{step}"{t}><span class="who">{who}</span><div class="bubble">{text}</div></div>'


def _item(c, first):
    cls, label = STATUS[c['status']]
    topic, tcls = c['topic']
    return f'''              <li data-status="{c['status']}" data-id="{c['id']}" data-arrive="Klingelt"><button type="button" class="mail-item" aria-controls="cv-{c['id']}"{' aria-current="true"' if first else ''}>
                <span class="avatar" aria-hidden="true">{c['ini']}</span>
                <span class="mi-main"><span class="mi-top"><b>{c['who']}</b><time>{c['time']}</time></span><span class="mi-subj">{c['title']}</span><span class="mi-tags"><span class="tag {tcls}" data-topic>{topic}</span><span class="tag {cls}" data-status-tag>{label}</span></span></span>
              </button></li>'''


def _view(c, first, female):
    lines = []
    for n, (kind, text) in enumerate(c['lines'], 1):
        html = _line(kind, text, n, 'Gespräch läuft' if n == 1 else '')
        if kind == 'caller' and female:
            html = html.replace('<span class="who">Anrufer</span>', '<span class="who">Anruferin</span>')
        lines.append(html)
    n = len(c['lines'])
    facts = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c['facts'])
    actions = ''
    if c['action']:
        label, to, slabel, done = c['action']
        actions = f'<button type="button" class="btn" data-approve data-keep-actions data-to="{to}" data-label="{slabel}" data-done="{done}">{label}</button>'
    actions = f'<div class="mv-actions">{actions}<button type="button" class="btn ghost" data-edit aria-pressed="false">Notiz bearbeiten</button></div>'
    why = f'<p class="mv-why"{" data-why" if c["action"] else ""}>{c["why"]}</p>'
    return f'''                <article class="mail-view" id="cv-{c['id']}" data-view="{c['id']}" data-typing0="Eingehender Anruf, Nalvo nimmt ab" aria-labelledby="cv-{c['id']}-t"{'' if first else ' hidden'}>
                  <h3 id="cv-{c['id']}-t">{c['title']}</h3>
                  <p class="mv-from"><span class="avatar" aria-hidden="true">{c['ini']}</span><span><b>{c['who']}</b><small>{c['when']}</small></span></p>
                  <div class="mv-text call-transcript">{''.join(lines)}</div>
                  <div class="mv-nalvo" data-step="{n + 1}" data-typing="Nalvo schreibt die Gesprächsnotiz">
                    <p class="mv-detect"><span class="mini-icon">{SPARK}</span><b>Nalvo hat erfasst</b></p>
                    <dl class="mv-facts call-facts">{facts}</dl>
                  </div>
                  <div class="mv-reply" data-step="{n + 2}">
                    <div class="mv-reply-head"><b>Gesprächsnotiz</b><span class="tag {c['rcls']}" data-reply-tag>{c['result']}</span></div>
                    <div class="mv-draft" data-draft><p>{c['note']}</p></div>
                    {actions}{why}
                  </div>
                </article>'''


def block():
    female = {'anna', 'miriam', 'lena'}
    fl = '\n'.join(
        f'                <button type="button" class="mail-filter" data-filter="{k}" aria-pressed="{"true" if k == "alle" else "false"}">{t} <span data-count="{k}">{len(CALLS) if k == "alle" else sum(1 for c in CALLS if c["status"] == k)}</span></button>'
        for k, t in FILTERS)
    items = '\n'.join(_item(c, i == 0) for i, c in enumerate(CALLS))
    views = '\n'.join(_view(c, i == 0, c['id'] in female) for i, c in enumerate(CALLS))
    logo = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#0F2A44"/><path d="M10 34 L21 24 L32 34 V47 H10 Z" fill="#14B8A6"/><path d="M38.5 26.6 A7 7 0 0 1 38.5 37.4" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round"/><path d="M43 21.3 A14 14 0 0 1 43 42.7" fill="none" stroke="#FFF" stroke-width="5" stroke-linecap="round" opacity=".7"/></svg>'
    return f'''    <section class="section alt calls-band" id="anrufe" aria-labelledby="anrufe-t">
      <div class="wrap">
        <div class="sec-head">
          <h2 id="anrufe-t">Ein Tag am Telefon mit Nalvo</h2>
          <p>Jeder Anruf landet mit fertiger Notiz in der Übersicht, je nach Anliegen mit eingetragenem Termin, geplantem Rückruf oder Hinweis aufs Durchstellen. Den Wortlaut speichert Nalvo nur, wenn Sie das beauftragt haben und der Anrufer eingewilligt hat. Klicken Sie sich durch das Beispiel.</p>
          <a class="text-link" href="../sprechtest/"><span>Typische Sätze im Sprechtest anhören</span>{I['arrow']}</a>
        </div>
        <div class="app mail-app call-app" id="call-app" data-inbox data-pace="1000">
          <div class="app-bar" aria-hidden="true">
            <div class="app-title">{logo}Nalvo · Anrufe heute</div>
            <div class="app-status"><span class="live-dot"></span><span class="long">Beispiel mit Musterdaten</span></div>
          </div>
          <div class="mail-body">
            <div class="mail-side">
              <div class="mail-filters" role="group" aria-label="Anrufe filtern">
{fl}
              </div>
              <ul class="mail-list" aria-label="Anrufe von heute">
{items}
              </ul>
            </div>
            <div class="mail-main">
{views}
            </div>
          </div>
        </div>
      </div>
    </section>'''


CSS = '''
/* ---------- Anrufprotokoll-Vorschau (KI-Telefonie) ---------- */
/* Gesprächsverlauf als gesetztes Protokoll wie im Hero: Sprecher in Mono am Rand, Sätze in der Serife */
.call-transcript { display: flex; flex-direction: column; gap: 12px; padding: 18px 0; background: transparent; border: 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); border-radius: 0; }
.call-transcript .msg-row { display: grid; grid-template-columns: 84px minmax(0, 1fr); gap: 2px 14px; max-width: none; align-self: stretch; align-items: baseline; }
.call-transcript .msg-row .who { margin: 0; font-size: 11.5px; }
.call-app .call-transcript .bubble, .call-app .call-transcript .msg-row.ai .bubble { padding: 0; border: 0; border-radius: 0; background: none; color: var(--ink); font-family: var(--serif); font-size: 17px; line-height: 1.45; letter-spacing: -.003em; }
.call-transcript .sys { align-self: flex-start; margin-left: 98px; }
.call-transcript .mv-typing { margin: 0 0 0 98px; }
.call-facts { grid-template-columns: repeat(3, minmax(0, 1fr)); }
@media (max-width: 1100px) { .call-facts { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 520px) {
  .call-facts { grid-template-columns: 1fr; }
  .call-transcript .msg-row { grid-template-columns: 1fr; }
  .call-transcript .sys, .call-transcript .mv-typing { margin-left: 0; }
  .call-app .app-bar { flex-wrap: wrap; gap: 4px 14px; padding: 10px 14px; }
  .call-app .app-status { margin-left: 0; }
  .call-app .app-status span.long { display: inline; }
}
'''
