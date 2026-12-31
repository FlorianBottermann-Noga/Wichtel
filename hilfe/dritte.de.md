# Fremde Programme und Rechte

Wichtel bringt fast nur eigenen Code mit. Alles andere holt er auf deinem Rechner direkt beim Hersteller oder aus den Quellen von Ubuntu. Diese Programme gehören nicht zu Wichtel und behalten ihre eigenen Lizenzen. Die genauen Texte liegen nach dem Installieren unter `/usr/share/doc`.

## Aus den Quellen von Ubuntu

- **Python** (PSF License), **PyGObject, GTK und libadwaita** (LGPL 2.1 oder später): zeichnen das Fenster
- **unattended-upgrades** (GPL 2 oder später): spielt Updates ein
- **ufw** (GPL 3): Firewall
- **ClamAV** (GPL 2): Virenscanner
- **Déjà Dup** (GPL 3 oder später), **PyDrive2** (Apache 2.0), **rclone** (MIT), **restic** (BSD 2) und **rsync** (GPL 3 oder später): Datensicherung
- **LibreOffice** (MPL 2.0): wandelt Dokumente in PDF um
- **Evince, Papers oder Okular** (GPL 2 oder später): zeigen PDF-Dateien an
- **Poppler** (GPL 2 oder 3): liest Text aus PDF-Dateien
- **Liberation, Carlito und Caladea:** freie Schriften
- **power-profiles-daemon** (GPL 3), **fwupd** (LGPL 2.1 oder später), **zram-generator** (MIT) und **curl** (curl License): Energie, Firmware, Arbeitsspeicher, Downloads

## Direkt vom Hersteller, nur wenn du es auswählst

- **Claude Desktop** von Anthropic, es gelten die Bedingungen von Anthropic
- **ChatGPT** von OpenAI, es gelten die Bedingungen von OpenAI. Der öffentliche Schlüssel, mit dem Ubuntu die Pakete prüft, liegt Wichtel bei
- **Alias** (GPL 3) vom selben Entwickler, mit eigener Liste fremder Bestandteile
- **Firefox** von Mozilla (MPL 2.0) als Snap, bei Ubuntu meist schon dabei
- **Google Chrome** von Google, es gelten die Bedingungen von Google
- **Gemma 4** von Google (Apache 2.0) im Snap „gemma4“ von Ubuntu
- **OpenCode** von Anomaly (MIT) im Snap „opencode“ von Ubuntu
- **Meta Muse, Google Gemini, GitHub, Google Drive und WhatsApp Web:** Wichtel öffnet nur die Seiten der Anbieter, es gelten deren Bedingungen. Ihre Symbole lädt er beim Einrichten von dort, sie liegen nicht in diesem Repository.
- **Wikipedia:** Erlaubst du der lokalen KI das Nachschlagen, liest sie Artikel von dort. Die Texte stehen unter CC BY-SA 4.0, der Artikel ist unter jeder Antwort verlinkt.

## Im Repository, aber unter anderer Lizenz

- **Leiste unten** (`dateien/leiste-unten`): eigener Code, als Erweiterung der GNOME Shell unter GPL 2 oder später

Die Symbole von Wichtel sind selbst gezeichnet. Beim Zeichnen hilft das Werkzeug **picosvg** (Apache 2.0), es wird nicht mitgeliefert.

## Namen und Marken

Wichtel ist ein unabhängiges Projekt. Es gehört nicht zu Canonical, Anthropic, OpenAI, Google, Meta, Mozilla, GitHub oder einem anderen genannten Unternehmen und wird von keinem davon unterstützt oder geprüft. Ubuntu, Claude, ChatGPT, Firefox, Chrome, Gemini, Gemma, GitHub, Google Drive, OpenCode, Muse, WhatsApp und alle anderen Namen gehören ihren Inhabern und stehen hier nur, um die Programme zu benennen.

Wichtel ist mit Hilfe von Claude (Anthropic) entstanden.
