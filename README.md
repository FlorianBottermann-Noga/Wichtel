# Wichtel

Hält einen Ubuntu-Rechner (24.04 oder neuer) von selbst aktuell, geschützt und gesichert. Er arbeitet unsichtbar, nur ein kleines Symbol in der Leiste zeigt, dass er da ist.

![Das Fenster von Wichtel, hell und dunkel, breit und schmal](bilder/wichtel.png)

## Installieren mit einem Befehl

Auf einem frischen Ubuntu ein Terminal öffnen (Strg+Alt+T) und eingeben:

```bash
bash <(wget -qO- https://raw.githubusercontent.com/florianbottermann-noga/systempflege_ubuntu/main/installieren.sh)
```

- **Was der Befehl tut:** Er installiert bei Bedarf `git`, holt dieses Repository nach `~/Projekte/Wichtel` und startet `einrichten.sh`.
- **sudo-Passwort:** Du gibst es einmal ein.
- **Ubuntu Pro (optional):** Privat kostenlos, verlängert die Sicherheitsupdates auf alle Pakete. Mit `j` zeigt das Skript am Ende einen Kurzcode, den du auf ubuntu.com/pro/attach eingibst. Enter überspringt es, später geht es mit `sudo pro attach`.
- **Google-Konto für Drive:** Beim ersten Lauf öffnen sich die Einstellungen bei „Online-Konten“. Dort meldest du dich einmal bei Google an, danach steht Drive links im Dateimanager.
- **Nach dem ersten Lauf:** Einmal ab- und wieder anmelden, damit Claude Cowork die Virtualisierung nutzen kann.
- **Später:** Derselbe Befehl bringt Wichtel auf den neuesten Stand und gleicht das System ab. Ein Ordner mit dem früheren Namen `systempflege_ubuntu` zieht dabei um. Das Skript prüft jeden Teil vorher und ergänzt nur, was fehlt.

## Was ab dann automatisch passiert

| Was | Wann |
|---|---|
| Ubuntu-Updates (Sicherheit und normale Updates) sowie Claude Desktop und Google Chrome über Ubuntus `unattended-upgrades`, danach Aufräumen | alle 6 Stunden, am Netzteil oder bei mindestens 40 % Akku |
| Snaps (z. B. Firefox) und Flatpaks aktualisieren, alte Versionen löschen | mit jedem Update-Lauf |
| Datensicherung in Google Drive und in einen Ordner deiner Wahl | täglich oder wöchentlich, sobald im Fenster eingeschaltet |
| Virendatenbank (ClamAV/freshclam) | mehrmals täglich |
| Virenscan von Home, /tmp und /var/tmp | sonntags nachts |
| Neustart, wenn ein Update ihn verlangt | in der folgenden Nacht um 04:30 (abschaltbar) |
| Sitzungseinstellungen (Energiemodus, nie Sperre) erneut setzen | zweimal täglich und nach dem Anmelden |

**Was nur gemeldet wird:**
- eine Datensicherung, die länger als eine Woche überfällig ist
- Firmware-Updates (`fwupdmgr update`)
- eine neue Ubuntu-Version (Umstieg bewusst selbst starten: `sudo do-release-upgrade`)
- Fehler beim Update

**Überblick:** `systempflege-status` · **Protokoll:** `journalctl -u systempflege-update`

## Einstellungen: `/etc/systempflege.conf`

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `AUTO_NEUSTART` | `nachts` | `nein` = nur melden |
| `NEUSTART_UHRZEIT` | `04:30` | Uhrzeit für den Neustart |
| `BILDSCHIRM_AUS` | `10` | Minuten bis der Bildschirm ausgeht, ohne Sperre; `0` = nie |
| `AUTO_ANMELDUNG` | `nein` | `ja` = nach dem Hochfahren ohne Passwort angemeldet |
| `WEB_APPS` | `ja` | Chrome mit Muse, Gemini, Drive und WhatsApp; `nein` = Einträge entfernen |
| `NETZWERKDRUCKER` | `nein` | `ja` = Drucker im Heimnetz automatisch finden |
| `BLUETOOTH` | `ja` | `nein` = Bluetooth-Dienst abschalten |
| `ZUSATZ_QUELLEN` | leer | Weitere fremde Paketquellen, deren Updates automatisch kommen (Claude und Chrome sind immer dabei) |

Nach einer Änderung `einrichten.sh` erneut ausführen. Deine Werte bleiben dabei erhalten.

## Fenster und Symbol in der Leiste

Rechts in der Leiste sitzt immer ein kleiner Wichtel. Er startet mit der Anmeldung.

- **Öffnen:** Klick auf das Symbol und „Wichtel öffnen“, Doppelklick oder über das Startmenü.
- **X im Fenster:** schließt nur das Fenster, das Symbol bleibt.
- **Beenden:** Rechtsklick auf das Symbol, dann „Beenden“. Updates, Virenschutz und Sicherungen laufen als Systemdienste trotzdem weiter. Beim nächsten Anmelden oder Öffnen ist das Symbol wieder da.
- **Leiste unten:** Ubuntus Leiste sitzt normalerweise oben. Die Einrichtung setzt sie einmalig an den unteren Rand, im Fenster unter „Allgemein“ schaltest du das um. Das gilt für GNOME 46 (Ubuntu 24.04), auf anderen Versionen bleibt die Leiste oben.
- **Auf einen Blick:** Oben steht, ob alles aktuell ist, ein Neustart ansteht oder der Virenscan etwas gefunden hat.
- **Größe und Farben:** Das Fenster passt sich jeder Breite an und folgt dem hellen oder dunklen Design des Systems.
- **Anderer Name:** nur die Datei `dateien/programmname` ändern und die Einrichtung erneut ausführen.

## Energiemodus

| | Maximale Leistung | Ausgewogen (Standard) | Energie sparen |
|---|---|---|---|
| **Prozessor** | volle Leistung | nach Bedarf | gedrosselt |
| **Bildschirm** | bleibt an | aus nach `BILDSCHIRM_AUS` Minuten | dunkler, aus nach 3 Minuten |
| **Standby** | nie | nie | nach 15 Minuten auf Akku, 30 am Netzteil |
| **Deckel zu** | läuft weiter | läuft weiter | Standby |
| **Neustart nach Updates** | nie von selbst, nur Hinweis | nachts um `NEUSTART_UHRZEIT` | nachts um `NEUSTART_UHRZEIT` |

- **In jedem Modus:** keine automatische Sperre, kein Ruhezustand. Können die Akkus es, laden sie nur bis 80 %.
- **Fast leerer Akku:** Der Rechner fährt in jedem Modus sauber herunter, sonst ginge er einfach aus und Daten könnten verloren gehen.
- **Im Standby** ruhen Updates und Sicherungen. Sie werden nach dem Aufwachen nachgeholt.
- **Im Terminal:** `systempflege-energie leistung`, `ausgewogen` oder `sparen`.

## Claude Desktop

- **Installation:** über Anthropics offizielle apt-Quelle, mit geprüftem Signaturschlüssel.
- **Updates:** kommen mit den normalen Systemupdates. Nach einem Update die App bei Gelegenheit neu starten.
- **Cowork:** Für die Virtualisierung kommt der Benutzer in die Gruppe `kvm`, und das Modul `vhost_vsock` wird geladen. Ohne `/dev/kvm` im BIOS/UEFI „Intel VT-x“ bzw. „AMD-V“ einschalten.

## Datensicherung

Beim ersten Lauf öffnet sich das Fenster von selbst, später über das Symbol in der Leiste. Unter „Sicherung“ wählst du aus, welche Ordner gesichert werden und wohin.

| | Google Drive | Eigener Ordner |
|---|---|---|
| **Womit** | Déjà Dup, Ubuntus eigenes Sicherungsprogramm | `rsync` |
| **Form** | verschlüsselt, nur mit Déjà Dup lesbar | normale Kopie, überall lesbar |
| **Ältere Fassungen** | mindestens 90 Tage | 90 Tage unter „Frühere Fassungen“ |
| **Einmalig nötig** | Anmeldung bei Google und ein Passwort | Ordner auswählen, am besten auf einer externen Festplatte |

- **Passwort aufschreiben:** Ohne das Passwort lässt sich die Drive-Sicherung nicht mehr öffnen. Wichtel kennt es nicht.
- **Zugriff:** Déjà Dup sieht in Google Drive nur die Dateien, die es selbst angelegt hat.
- **Externe Festplatte:** Fehlt sie, passiert nichts. Innerhalb einer Stunde nach dem Anschließen wird eine fällige Sicherung nachgeholt.
- **Neuer Rechner:** Zuerst über „Zurückholen“ wiederherstellen, dann die Sicherung einschalten. Eine vorhandene Ordnersicherung wird nie überschrieben, der neue Rechner legt einen eigenen Unterordner an.

## Meta Muse, Google Gemini, Google Drive und WhatsApp Web

Für keinen dieser Dienste gibt es eine offizielle Linux-App. Wichtel richtet sie deshalb als Web-Apps ein: eigenes Fenster, eigenes Symbol, eigener Eintrag im Startmenü. Inoffizielle Nachbauten Dritter kommen bewusst nicht zum Einsatz, weil sie Zugriff auf die Anmeldungen hätten.

- **Unterbau:** Google Chrome aus Googles offizieller Paketquelle, mit geprüftem Schlüssel.
- **Aktuell:** Chrome kommt mit den Systemupdates, die Dienste selbst liefert der Anbieter immer in der neuesten Fassung.
- **Anmelden:** je Dienst einmal. Gemini und Drive teilen sich die Google-Anmeldung, WhatsApp koppelst du per QR-Code mit dem Handy.
- **Drive im Dateimanager:** über Ubuntus Online-Konten. Dateien werden beim Öffnen geladen, es gibt keine Offline-Kopien. Ab Ubuntu 26.04 fällt diese Funktion weg, das Drive-Fenster bleibt.
- **Weitere Web-Apps:** eine Zeile in `dateien/web-apps.liste`.

## PDF-Programm

- **Leser:** Ubuntus Dokumentenbetrachter (Evince), unter KDE Okular.
- **Doppelklick auf DOCX, ODT oder RTF:** öffnet das Dokument als PDF. Speichern mit **Datei → Speichern unter**.
- **Rechtsklick → Skripte → „Als PDF speichern“:** legt die PDF neben das Original, auch für Excel und PowerPoint. Nichts wird überschrieben. Unter KDE heißt der Eintrag direkt „Als PDF speichern“.
- **Im Hintergrund:** LibreOffice ohne Oberfläche wandelt unsichtbar um. Ersatzschriften für Calibri, Cambria, Arial und Times halten das Layout originalgetreu.

## Sicherheit

- **Firewall (ufw):** eingehend gesperrt, schon genutzte Ports bleiben offen.
- **Kernel und SSH:** maßvolle Kernel-Härtung, kein root-Login per SSH.
- **Energiemodus ohne Passwort:** Eine eng gefasste `sudo`-Regel erlaubt genau die drei Umschaltbefehle, sonst nichts.
- **Telemetrie und Werbung:** keine Absturzberichte und Nutzungsstatistik an Ubuntu, keine Werbung in apt und im Terminal.

## Abgeschaltete Autostarts (nur wenn vorhanden)

**System:**
- Warten aufs Netz beim Hochfahren
- Handbuch-Index
- Ubuntu-Werbenachrichten und Update-Hinweise
- Fernzugriff auf den Desktop
- Leistungsmessung (sysstat)
- Druckersuche im Netz (Drucken selbst startet nur noch bei Bedarf)
- Modem-Dienst, falls kein Mobilfunkmodem eingebaut ist
- rsyslog
- Avahi
- Bluetooth nur auf Wunsch (`BLUETOOTH=nein`)
- **Entfernt:** apport, whoopsie, kerneloops, Nutzungsstatistik und plocate (jeweils nur, wenn dabei nichts anderes mitgeht, sonst abgeschaltet)

**Sitzung:**
- Update-Hinweisfenster
- Evolution-Erinnerungen
- GNOME Software im Hintergrund
- Standort-Agent
- Druckersymbol
- Ordner-Abgleich
- Dateiindizierung (Tracker)
- unter KDE zusätzlich KDE Connect, Baloo, KAccess und zwei Brückendienste

**Wieder einschalten:**
- **Sitzung:** die Datei in `~/.config/autostart/` löschen, bei Diensten `~/.config/systemd/user/<dienst>.d/90-systempflege-aus.conf`
- **System:** `sudo systemctl enable --now <dienst>`, Avahi zusätzlich `sudo systemctl unmask avahi-daemon`

## Gestaltung

- **Symbole:** ein eigener Satz feiner Linien nach denselben Regeln wie im Browser Alias, ohne Flächen und ohne eigene Farbe. Gezeichnet wird nur in `gestaltung/symbole.py`, daraus entstehen die Dateien in `dateien/symbole/`.
- **Farben:** warme Grautöne und ein blauer Akzent, festgelegt am Anfang des Fenster-Teils in `dateien/systempflege-app`.
- **Technische Namen:** Befehle, Dienste und Einstellungen heißen weiter `systempflege-…`.

## Datenschutz im Repository

Das Repository ist öffentlich und enthält nur Skripte und Anleitung.

- **Protokolle und Diagnosen** bleiben auf dem Rechner in `~/.local/state/systempflege/`.
- **Sperrliste umgekehrt:** `.gitignore` sperrt alles, was nicht ausdrücklich erlaubt ist.
- **Prüfung:** `pruefen.sh` sucht vor jedem Commit nach E-Mail-Adressen, IP-Adressen, Schlüsseln, Benutzer- und Rechnernamen und bricht bei einem Fund ab.
- **Keine Geheimnisse:** Kein Skript nimmt Passwörter oder Token entgegen.
