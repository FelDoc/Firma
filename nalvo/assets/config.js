/*
  Ruftakt – Einstellungen der Website
  ---------------------------------
  contactEmail: wird auf der Terminseite als Alternative zur Online-Buchung angezeigt.
  apiBase:      Pfad zum Buchungs-Skript, von der Terminseite aus gesehen. Normalerweise nicht ändern.
  demo:         true  = Vorschau ohne Server: Beispieltermine, keine Speicherung, keine E-Mails.
                false = echte Buchung über api/slots.php und api/book.php (auf der Live-Website so einstellen).

  Die Einstellungen der Terminbuchung selbst (Uhrzeiten, E-Mail-Empfänger, gesperrte Tage)
  stehen in api/config.php.
*/
window.NALVO_CONFIG = {
  contactEmail: "felixdocter@icloud.com",
  apiBase: "../api/",
  demo: true
};
