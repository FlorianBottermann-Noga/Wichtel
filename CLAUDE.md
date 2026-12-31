# Regeln für dieses Repository

Dieses Repository ist **öffentlich**. Code, Kommentare, Commits und diese Regeln sind deutsch. Was Benutzer sehen, gibt es immer in vier Sprachen.

- **Keine privaten Daten:** keine Namen, E-Mail-Adressen, Rechnernamen, IP-Adressen, Zugangsdaten, Token, Protokolle oder Diagnoseberichte – weder in Dateien noch in Commit-Texten. Ausgenommen sind nur die Adresse des Repositorys und der Name des Urhebers in Lizenz- und Rechtehinweisen, dazu seine Kontaktdaten in `hilfe/lizenz.md`, `hilfe/bedingungen.*.md` und den README-Dateien (seine Entscheidung vom 30. und 31.12.2026). Das Fenster liest sie aus `hilfe/lizenz.md`.
- **Vor jedem Commit und Push:** `bash pruefen.sh` muss ohne Fund durchlaufen.
- **Neue Dateien** müssen in `.gitignore` ausdrücklich erlaubt werden.
- **Absender der Commits** ist immer eine anonyme noreply-Adresse.
- **Geheimnisse** nimmt kein Skript entgegen, auch nicht als Befehlsargument oder über `sudo VARIABLE=…`: Das landet im Systemprotokoll.
- **Was auf dem Rechner entsteht** (Protokolle, Berichte), liegt in `~/.local/state/systempflege/`, nie im Projektordner.
- **Software** kommt nur aus Ubuntus Quellen oder direkt vom Hersteller, mit geprüftem Schlüssel. Keine inoffiziellen Nachbauten. Einzige Ausnahme ist Alias mit geprüfter Prüfsumme von GitHub. Was keine Unterschrift trägt, wird nie von allein aktualisiert.
- **Jeder Schritt** prüft zuerst, was schon da ist. Ein erneuter Lauf darf nichts kaputt machen und keine eigenen Einstellungen überschreiben.
- **sudo:** Wer als root läuft, liest nie vom Terminal (`</dev/null`). Sonst hält sudo-rs, ab Ubuntu 25.10 Standard, `apt` für immer an, sobald die Ausgabe umgeleitet ist. Abläufe im Terminal deshalb immer mit sudo-rs, mit Passwort und in einem echten Terminal prüfen (`script -qec …`), nicht nur mit abgeschalteter Eingabe.
- **Name:** Das Programm heißt Wichtel. Befehle, Dienste und Pfade behalten den technischen Namen `systempflege`.
- **Symbole** nur in `gestaltung/symbole.py` zeichnen, nie einzeln und nie aus fremden Sätzen. **Fenster:** jede Änderung hell und dunkel sowie in 340, 680 und 1100 Punkten Breite ansehen.
- **Programme** stehen nur in `dateien/programme.json`. Jedes nennt in `mehr` die offizielle Seite seines Anbieters, wo es geht in der Sprache des Benutzers, und sagt im Text, was es mitbringt. Was root braucht, macht allein `systempflege-verwalten` mit festen Wörtern, alles im Benutzerkonto `systempflege-programme`. Jedes Programm muss sich restlos entfernen lassen, und vor dem Löschen wird gefragt.
- **Schutz:** `systempflege-sicherheit` liest nur und ändert nichts. Eine Prüfung, die nicht zu Ende lief, darf nie als „alles gut“ erscheinen.
- **Frag Wichtel:** Aktionen stehen nur in `AKTIONEN` in `systempflege-helfer`, der Wortschatz je Sprache in `dateien/sprachen/regeln_*.py`. Jede Regel bekommt Beispiele in `gestaltung/saetze.py`, in allen Sprachen. Befehle entstehen nie aus Text oder aus einer Antwort der KI, jeder Wert wird geprüft, und was etwas verändert, wird erst bestätigt. Löschen, Installieren, Geld, Nachrichten und das Abschalten des Schutzes kommen nicht dazu.
- **Belege:** Die KI bekommt nur Text oder Bild und liefert Angaben, nie Zugriff auf Dateien. Verschoben wird erst nach Bestätigung, nie überschrieben, und alles lässt sich zurücknehmen.
- **Rückweg:** Was Wichtel am System ändert, nimmt `systempflege-entfernen` wieder zurück. Jede neue Änderung gehört in beide Richtungen.
- **Texte:** kurz, in einfacher Sprache, ohne Gedankenstriche, per Du. Hilfe, Bedingungen, fremde Programme und Lizenz stehen nur in `hilfe/` und `LICENSE`, das Fenster zeigt dieselben Dateien.
- **Sprachen:** Deutsch, Englisch, Spanisch, Französisch. Im Code steht der deutsche Text in `_("…{}…").format(wert)` (Python) oder `t`, `ok`, `warn`, `sag`, `schritt "…%s…" "$wert"` (Bash), nie mit Variablen im Text. Danach `python3 gestaltung/texte.py` und alle drei `.po`-Dateien füllen. Gespeichert werden Kennungen oder der deutsche Text mit seinen Werten, übersetzt wird erst beim Anzeigen. Ändert sich eine Hilfe- oder README-Datei, dann alle vier.
- **Bedingungen:** `hilfe/bedingungen.*.md` mit Haftungsausschluss, Lizenz und Datenschutz. Ohne Zustimmung zu Bedingungen und Lizenz (zwei Haken, nie vorab gesetzt) richtet `einrichten.sh` nichts ein und öffnet sich kein Fenster. Ändert sich der Inhalt, dann den Stand (`<!-- stand: … -->` und im Text) in allen vier Sprachen erhöhen, dann wird jeder neu gefragt. Die Bedingungen dürfen Rechte aus der GPL 3 nicht einschränken.
- **Kontakt:** Das Formular schreibt nur die E-Mail, abgeschickt wird sie im Mailprogramm. Ohne den Haken zur Einwilligung geht es nicht. Kein Server, kein Passwort, kein Versand durch Wichtel.
- **Lizenz:** Open Source unter GPL 3 (`LICENSE`, unveränderter Originaltext, damit GitHub ihn erkennt). Nur `dateien/leiste-unten` steht als GNOME-Erweiterung unter GPL 2 oder später. Fremder Code kommt nicht ins Repository, neue fremde Programme gehören in `hilfe/dritte.*.md`.
- **Neue Version:** `dateien/version` erhöhen, in `CHANGELOG.md` eintragen, nach dem Push nach `main` ein Release mit derselben Nummer anlegen.
