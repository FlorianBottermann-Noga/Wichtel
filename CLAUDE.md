# Regeln für dieses Repository

Dieses Repository ist **öffentlich**. Alles hier ist auf Deutsch.

- **Keine privaten Daten:** keine Namen, E-Mail-Adressen, Rechnernamen, IP-Adressen, Zugangsdaten, Token, Protokolle oder Diagnoseberichte – weder in Dateien noch in Commit-Texten. Ausgenommen sind nur die Adresse des Repositorys und der Name des Urhebers in Lizenz- und Rechtehinweisen.
- **Vor jedem Commit und Push:** `bash pruefen.sh` muss ohne Fund durchlaufen.
- **Neue Dateien** müssen in `.gitignore` ausdrücklich erlaubt werden.
- **Absender der Commits** ist immer eine anonyme noreply-Adresse.
- **Geheimnisse** nimmt kein Skript entgegen, auch nicht als Befehlsargument oder über `sudo VARIABLE=…`: Das landet im Systemprotokoll.
- **Was auf dem Rechner entsteht** (Protokolle, Berichte), liegt in `~/.local/state/systempflege/`, nie im Projektordner.
- **Software** kommt nur aus Ubuntus Quellen oder direkt vom Hersteller, mit geprüftem Schlüssel. Keine inoffiziellen Nachbauten.
- **Jeder Schritt** prüft zuerst, was schon da ist. Ein erneuter Lauf darf nichts kaputt machen und keine eigenen Einstellungen überschreiben.
- **Name:** Das Programm heißt Wichtel. Befehle, Dienste und Pfade behalten den technischen Namen `systempflege`.
- **Symbole** nur in `gestaltung/symbole.py` zeichnen, nie einzeln und nie aus fremden Sätzen. **Fenster:** jede Änderung hell und dunkel sowie in 340, 680 und 1100 Punkten Breite ansehen.
- **Programme** stehen nur in `dateien/programme.json`. Was root braucht, macht allein `systempflege-verwalten` mit festen Wörtern, alles im Benutzerkonto `systempflege-programme`. Jedes Programm muss sich restlos entfernen lassen, und vor dem Löschen wird gefragt.
- **Schutz:** `systempflege-sicherheit` liest nur und ändert nichts. Eine Prüfung, die nicht zu Ende lief, darf nie als „alles gut“ erscheinen.
- **Frag Wichtel:** Aktionen stehen nur in `AKTIONEN` in `systempflege-helfer`. Befehle entstehen nie aus Text oder aus einer Antwort der KI, jeder Wert wird geprüft, und was etwas verändert, wird erst bestätigt. Löschen, Installieren, Geld, Nachrichten und das Abschalten des Schutzes kommen nicht dazu.
- **Belege:** Die KI bekommt nur Text oder Bild und liefert Angaben, nie Zugriff auf Dateien. Verschoben wird erst nach Bestätigung, nie überschrieben, und alles lässt sich zurücknehmen.
- **Rückweg:** Was Wichtel am System ändert, nimmt `systempflege-entfernen` wieder zurück. Jede neue Änderung gehört in beide Richtungen.
- **Texte:** kurz, in einfacher Sprache, ohne Gedankenstriche. Hilfe, Lizenz und fremde Programme stehen nur in `HILFE.md`, `LICENSE.md` und `DRITTE.md`, das Fenster zeigt dieselben Dateien.
- **Lizenz:** PolyForm Noncommercial 1.0.0. Nur `dateien/leiste-unten` steht als GNOME-Erweiterung unter GPL 2 oder später. Fremder Code kommt nicht ins Repository, neue fremde Programme gehören in `DRITTE.md`.
- **Neue Version:** `dateien/version` erhöhen, in `CHANGELOG.md` eintragen, nach dem Push nach `main` ein Release mit derselben Nummer anlegen.
