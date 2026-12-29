# Systempflege – Einrichtung für jeden eigenen Linux-Rechner (Ubuntu 24.04 oder neuer)

## Installieren mit einem Befehl

Auf einem frischen Ubuntu ein Terminal öffnen (Strg+Alt+T) und eingeben:

```bash
bash <(wget -qO- https://raw.githubusercontent.com/florianbottermann-noga/systempflege_ubuntu/main/installieren.sh)
```

- **Was der Befehl tut:** Er installiert bei Bedarf `git`, holt dieses Repository nach `~/Projekte/systempflege_ubuntu` und startet `einrichten.sh`.
- **sudo-Passwort:** Du gibst es einmal ein.
- **Ubuntu Pro (optional):** Das Skript fragt nach einem Token. Ubuntu Pro ist privat kostenlos (ubuntu.com/pro) und verlängert die Sicherheitsupdates auf alle Pakete. Mit Enter überspringst du die Frage.
- **Nach dem ersten Lauf:** Einmal ab- und wieder anmelden, damit Claude Cowork die Virtualisierung nutzen kann.
- **Später:** Derselbe Befehl bringt die Systempflege auf den neuesten Stand und gleicht das System ab. Das Skript prüft jeden Teil vorher und ergänzt nur, was fehlt.

## Was ab dann automatisch passiert

| Was | Wann |
|---|---|
| Ubuntu-Updates (Sicherheit und normale Updates) und Claude Desktop über Ubuntus `unattended-upgrades`, danach Aufräumen | alle 6 Stunden, am Netzteil oder bei mindestens 40 % Akku |
| Snaps (z. B. Firefox) und Flatpaks aktualisieren, alte Versionen löschen | mit jedem Update-Lauf |
| Virendatenbank (ClamAV/freshclam) | mehrmals täglich |
| Virenscan von Home, /tmp und /var/tmp | sonntags nachts |
| Neustart, wenn ein Update ihn verlangt | in der folgenden Nacht um 04:30 (abschaltbar) |
| Sitzungseinstellungen (nie Standby, nie Sperre) erneut setzen | zweimal täglich und nach dem Anmelden |

**Was nur gemeldet wird:**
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
| `ZUSATZ_QUELLEN` | `downloads.claude.ai` | Fremde Paketquellen, deren Updates ebenfalls automatisch kommen |

Nach einer Änderung `einrichten.sh` erneut ausführen. Deine Werte bleiben dabei erhalten.

## Sitzung

Der Rechner geht nie in Standby oder Ruhezustand und nutzt nie das Energiespar-Profil. Er sperrt sich nie von selbst. Der Bildschirm geht nach `BILDSCHIRM_AUS` Minuten aus, ohne Sperre. Bei fast leerem Akku fährt er sauber herunter. Wenn die Hardware es kann, laden die Akkus nur bis 80 %.

## Claude Desktop

- **Installation:** über Anthropics offizielle apt-Quelle, mit geprüftem Signaturschlüssel.
- **Updates:** kommen mit den normalen Systemupdates. Nach einem Update die App bei Gelegenheit neu starten.
- **Cowork:** Für die Virtualisierung kommt der Benutzer in die Gruppe `kvm`, und das Modul `vhost_vsock` wird geladen. Ohne `/dev/kvm` im BIOS/UEFI „Intel VT-x“ bzw. „AMD-V“ einschalten.

## PDF-Programm

- **Leser:** Ubuntus Dokumentenbetrachter (Evince), unter KDE Okular.
- **Doppelklick auf DOCX, ODT oder RTF:** öffnet das Dokument als PDF. Speichern mit **Datei → Speichern unter**.
- **Rechtsklick → Skripte → „Als PDF speichern“:** legt die PDF neben das Original, auch für Excel und PowerPoint. Nichts wird überschrieben. Unter KDE heißt der Eintrag direkt „Als PDF speichern“.
- **Im Hintergrund:** LibreOffice ohne Oberfläche wandelt unsichtbar um. Ersatzschriften für Calibri, Cambria, Arial und Times halten das Layout originalgetreu.

## Sicherheit

- **Firewall (ufw):** eingehend gesperrt, schon genutzte Ports bleiben offen.
- **Kernel und SSH:** maßvolle Kernel-Härtung, kein root-Login per SSH.
- **Telemetrie und Werbung:** keine Absturzberichte und Nutzungsstatistik an Ubuntu, keine Werbung in apt und im Terminal.

## Abgeschaltete Autostarts (nur wenn vorhanden)

**System:**
- Warten aufs Netz beim Hochfahren
- Handbuch-Index
- Ubuntu-Werbenachrichten und Update-Hinweise
- Fernzugriff auf den Desktop
- Ubuntu-Pro-Dienst
- Druckersuche im Netz (Drucken selbst startet nur noch bei Bedarf)
- Modem-Dienst
- rsyslog
- Avahi
- Bluetooth, falls kein Gerät gekoppelt ist
- **Entfernt:** apport, whoopsie, kerneloops, Nutzungsstatistik, plocate und der Energieprofil-Dienst (jeweils nur, wenn dabei nichts anderes mitgeht, sonst abgeschaltet)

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
