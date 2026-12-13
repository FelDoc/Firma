/*
  Nalvo – Einstellungen der Website
  ---------------------------------
  contactEmail: wird auf der Terminseite als Alternative zur Online-Buchung angezeigt.
  apiBase:      Pfad zum Buchungs-Skript, von der Terminseite aus gesehen. Normalerweise nicht ändern.
  demo:         true = Vorschau ohne Server (keine Speicherung, keine E-Mails). Auf der echten Website false lassen.

  Die Einstellungen der Terminbuchung selbst (Uhrzeiten, E-Mail-Empfänger, gesperrte Tage)
  stehen in api/config.php.
*/
window.NALVO_CONFIG = {
  contactEmail: "felixdocter@icloud.com",
  apiBase: "../api/",
  demo: true
};
