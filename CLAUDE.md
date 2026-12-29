# Regeln für dieses Repository

Dieses Repository ist **öffentlich**. Alles hier ist auf Deutsch.

- **Keine privaten Daten:** keine Namen, E-Mail-Adressen, Rechnernamen, IP-Adressen, Zugangsdaten, Token, Protokolle oder Diagnoseberichte – weder in Dateien noch in Commit-Texten. Einzige Ausnahme ist die Adresse des Repositorys selbst.
- **Vor jedem Commit und Push:** `bash pruefen.sh` muss ohne Fund durchlaufen.
- **Neue Dateien** müssen in `.gitignore` ausdrücklich erlaubt werden.
- **Absender der Commits** ist immer eine anonyme noreply-Adresse.
- **Geheimnisse** nimmt kein Skript entgegen, auch nicht als Befehlsargument oder über `sudo VARIABLE=…`: Das landet im Systemprotokoll.
- **Was auf dem Rechner entsteht** (Protokolle, Berichte), liegt in `~/.local/state/systempflege/`, nie im Projektordner.
- **Software** kommt nur aus Ubuntus Quellen oder direkt vom Hersteller, mit geprüftem Schlüssel. Keine inoffiziellen Nachbauten.
- **Jeder Schritt** prüft zuerst, was schon da ist. Ein erneuter Lauf darf nichts kaputt machen und keine eigenen Einstellungen überschreiben.
