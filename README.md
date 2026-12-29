# Wichtel

Hält einen Ubuntu-Rechner (24.04 oder neuer) von selbst aktuell, geschützt und gesichert. Er arbeitet unsichtbar, nur ein kleines Symbol in der Leiste zeigt, dass er da ist.

![Die Auswahl vor dem ersten Lauf und das Fenster, hell und dunkel, breit und schmal](bilder/wichtel.png)

## Installieren mit einem Befehl

Auf einem frischen Ubuntu ein Terminal öffnen (Strg+Alt+T) und eingeben:

```bash
bash <(wget -qO- https://raw.githubusercontent.com/florianbottermann-noga/systempflege_ubuntu/main/installieren.sh)
```

1. **Passwort:** Das Terminal fragt einmal nach dem sudo-Passwort.
2. **Auswählen:** Es öffnet sich ein Fenster. Dort wählst du Programme, Datensicherung, Energiemodus und Pflege aus. Bis zum Speichern wird nichts verändert.
3. **„Speichern und loslegen“:** Ab da läuft alles von allein, das Fenster zeigt den Fortschritt. Am Ende steht dort, wo du dich noch einmal selbst anmelden musst, zum Beispiel bei Google.

- **Später:** Derselbe Befehl bringt Wichtel auf den neuesten Stand und gleicht das System mit deiner Auswahl ab. Die Auswahl erscheint nur beim ersten Mal. Noch einmal zeigen: `bash ~/Projekte/Wichtel/einrichten.sh --auswahl`
- **Ordner:** Das Repository liegt danach in `~/Projekte/Wichtel`. Ein Ordner mit dem früheren Namen `systempflege_ubuntu` zieht dabei um.
- **Ubuntu Pro (optional):** Privat kostenlos, verlängert die Sicherheitsupdates auf alle Pakete. In der Auswahl einschalten, am Ende zeigt das Fenster einen Kurzcode für ubuntu.com/pro/attach. Später geht es mit `sudo pro attach`.

## Was ab dann automatisch passiert

| Was | Wann |
|---|---|
| Ubuntu-Updates (Sicherheit und normale Updates) sowie Claude Desktop und Google Chrome über Ubuntus `unattended-upgrades`, danach Aufräumen | alle 6 Stunden, am Netzteil oder bei mindestens 40 % Akku |
| Snaps (z. B. Firefox) und Flatpaks aktualisieren, alte Versionen löschen | mit jedem Update-Lauf |
| Datensicherung in Google Drive und in einen Ordner deiner Wahl | täglich oder wöchentlich, sobald im Fenster eingeschaltet |
| Virendatenbank (ClamAV/freshclam) | mehrmals täglich |
| Virenprüfung von Home, /tmp und /var/tmp | täglich, wöchentlich, monatlich oder von Hand, du wählst |
| Sicherheitsprüfung und Wächter | einmal am Tag und kurz nach dem Hochfahren, dauert Sekunden |
| Neue Belege mit der lokalen KI lesen | um 3 Uhr nachts, nur wenn unter „Belege“ eingeschaltet |
| Neustart, wenn ein Update ihn verlangt | in der folgenden Nacht um 04:30 (abschaltbar) |
| Sitzungseinstellungen (Energiemodus, nie Sperre) erneut setzen | zweimal täglich und nach dem Anmelden |

**Was nur gemeldet wird:**
- eine Lücke im Schutz, zum Beispiel eine abgeschaltete Firewall
- alles, was sich neu einnistet: Autostarts, Dienste, Zeitpläne, Verwalterrechte, Zertifikate, Paketquellen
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
| `UPDATES` | `ja` | `nein` = nur Ubuntus eigene Sicherheitsupdates |
| `VIRENSCAN` | `woechentlich` | `taeglich`, `monatlich` oder `nie` (nur von Hand) |
| `NETZWERKDRUCKER` | `nein` | `ja` = Drucker im Heimnetz automatisch finden |
| `BLUETOOTH` | `ja` | `nein` = Bluetooth-Dienst abschalten |
| `ZUSATZ_QUELLEN` | leer | Weitere fremde Paketquellen, deren Updates automatisch kommen (Claude und Chrome sind immer dabei) |

`UPDATES`, `AUTO_NEUSTART` und `VIRENSCAN` stellst du bequemer im Fenster ein. Nach einer Änderung in der Datei `einrichten.sh` erneut ausführen. Deine Werte bleiben dabei erhalten.

## Programme

Auf der Seite „Programme“ stehen alle Programme mit einem Haken. Die Zeile aufklappen zeigt „Mit dem System starten“.

| Programm | Was es ist |
|---|---|
| **Claude** | Claude Desktop aus Anthropics offizieller Paketquelle |
| **Meta Muse, Google Gemini, Google Drive, WhatsApp Web** | Web-Apps mit eigenem Fenster, siehe unten |
| **Lokale KI** | Gemma 4 von Google als fertiges Paket von Ubuntu, anfangs abgeschaltet, siehe unten |
| **Dokument als PDF** | öffnet Word-Dateien als PDF und wandelt sie um |
| **Virenscanner** | ClamAV, wie oft er prüft, stellst du unter „Schutz“ ein |

- **Haken setzen** installiert das Programm und richtet es ein.
- **Haken entfernen** fragt nach. Bei „Deinstallieren“ verschwinden das Programm, seine Paketquelle, die Anmeldung und alle lokalen Dateien. Was in deinem Konto beim Anbieter liegt, bleibt.
- **Claude:** Der Ordner `~/Claude` mit Arbeitsdateien bleibt immer. `~/.claude` mit Skills und Verläufen von Claude Code geht nur mit, wenn du es in der Rückfrage ankreuzt.
- **Google Chrome** geht mit der letzten Web-App, aber nur, wenn Wichtel es mitgebracht hat und du es nicht als Browser benutzt.
- **Passwort:** Wo Pakete installiert oder entfernt werden, fragt das System nach deinem Passwort.
- **Im Terminal:** `systempflege-programme --status`, `systempflege-programme hinzufuegen muse`, `systempflege-programme entfernen muse` (ohne Rückfrage).

## Frag Wichtel

Auf der Seite „Allgemein“ steht die Zeile „Was soll ich tun?“. Mit **Super + W** öffnet sie sich von überall. Schreib hinein, was du möchtest, zum Beispiel:

| Du schreibst | Wichtel macht |
|---|---|
| „Akku schonen“, „volle Leistung“ | Energiemodus umschalten |
| „mach dunkel“, „Helligkeit 40 %“, „Ton aus“, „Bluetooth aus“, „nicht stören“ | die passende Einstellung ändern |
| „öffne Firefox“, „neuen Drucker einrichten“ | Programm oder Einstellungsseite öffnen |
| „wo ist der Mietvertrag“ | Dateien nach ihrem Namen suchen |
| „erinner mich in 20 Minuten an die Nudeln“, „weck mich um 7 Uhr“ | sich rechtzeitig melden |
| „Backup starten“, „auf Viren prüfen“, „was braucht so viel Platz“, „ist alles in Ordnung?“ | Sicherung, Prüfung, Überblick |
| „bin kurz weg, sperr ab“ | Bildschirm sperren |

- **Du behältst die Kontrolle:** Was etwas verändert, zeigt Wichtel erst als Satz mit „Ja“ und „Nein“. Noch einmal Enter bestätigt.
- **Ohne KI:** Übliche Formulierungen versteht Wichtel sofort und ohne Sprachmodell.
- **Mit der lokalen KI** (falls eingeschaltet) versteht er auch umständliche Sätze. Sie wird nur dann geladen, wenn es nötig ist, und geht drei Minuten nach der letzten Frage wieder aus. Die erste Antwort kann eine Minute dauern. Sie versteht nicht alles und nicht immer richtig, deshalb die Rückfrage.
- **Feste Liste:** Auch die KI kann nur aus diesen Aktionen wählen. Löschen, Programme installieren, Geld, Nachrichten und das Abschalten des Schutzes gibt es nicht.
- **Im Terminal:** `systempflege-helfer "mach dunkel"` zeigt, was Wichtel tun würde, mit `--tu` davor macht er es.

### Belege

![Vorschläge für Namen und Ordner, mit Haken zum Bestätigen](bilder/belege.png)

Mit eingeschalteter lokaler KI liest Wichtel Rechnungen, Quittungen, Verträge und Briefe und schlägt Namen und Ordner vor. Aus `doc_20260314.pdf` wird zum Beispiel `Ablage/Rechnungen/2026/2026-03-14 Stadtwerke Musterstadt GmbH Rechnung 84,81 EUR.pdf`.

- **Öffnen:** „Belege“ auf der Seite „Allgemein“. Dort liest „Jetzt lesen“ neue PDF-Dateien und Fotos aus dem Eingang, normalerweise „Downloads“. Auf Wunsch geschieht das jede Nacht um 3 Uhr.
- **Nichts ohne dich:** Abgelegt wird erst, was angehakt ist, wenn du auf „Belege ablegen“ drückst. Namen und Ordner kannst du vorher ändern.
- **Gegenprüfung:** Datum, Absender und Betrag müssen so im Schreiben stehen. Sonst, und immer bei Fotos und Scans, steht „Bitte prüfen“ dabei, und der Haken fehlt.
- **Rückgängig:** „Zurücklegen“ bringt eine Datei wieder an ihren alten Ort. Überschrieben wird nie etwas.
- **Versteckte Anweisungen** in einem Schreiben laufen ins Leere: Die KI hat keinen Zugriff auf Dateien. Schlimmstenfalls ist ein Vorschlag falsch.
- **Dauer:** ohne Grafikkarte etwa eine halbe bis eine Minute pro Datei, höchstens 40 Dateien in einer Nacht.

## Lokale KI

Ein KI-Assistent, der auf dem Rechner selbst läuft: Modell, Dienst und Gespräche bleiben hier, deine Fragen gehen nicht ins Internet. Er hilft beim Verstehen in „Frag Wichtel“, liest Belege und lässt sich in einem eigenen Chat-Fenster alles Mögliche fragen. Er beginnt abgeschaltet, ein Haken unter „Programme“ holt ihn dazu.

- **Paket:** das Snap `gemma4`, herausgegeben von Ubuntu. Es sucht sich selbst aus, was am besten passt: Prozessor, NVIDIA-, AMD- oder Intel-Grafik.
- **Voraussetzung:** 8 GB Arbeitsspeicher (mit 16 GB bleibt genug für andere Programme) und 15 GB freier Speicherplatz. Reicht es nicht, sagt Wichtel das, statt etwas zu laden.
- **Download:** rund 7 GB, das dauert je nach Leitung einige Minuten bis eine Stunde. Das Fenster darf dabei zu sein.
- **Nur bei Bedarf:** Der Dienst startet mit dem Chat-Fenster, einer Frage oder den Belegen und endet, wenn ihn niemand mehr braucht. So belegt er den Arbeitsspeicher (rund 5 GB) nur, solange du ihn brauchst. „Dauerhaft bereithalten“ lässt ihn immer laufen.
- **Start:** Das Fenster öffnet sich, sobald das Sprachmodell geladen ist. Im Test dauerte das rund 15 Sekunden.
- **Vorrang für alles andere:** Der Dienst läuft mit niedriger Priorität. Ist zu wenig Arbeitsspeicher frei, laden „Frag Wichtel“ und „Belege“ ihn gar nicht erst.
- **Tempo:** Ohne Grafikkarte schreibt sie langsam. Schneller geht es, wenn du im Chat „Thinking on“ ausschaltest, dann überspringt sie das lange Vorüberlegen.
- **Sprache:** Die Chat-Seite kommt von Ubuntu und ist englisch beschriftet. Die KI antwortet auf Deutsch.
- **Für andere Programme:** Bei laufendem Dienst gibt es auf Port 8336 eine Schnittstelle im OpenAI-Format, nur von diesem Rechner aus. Die genaue Adresse zeigt `gemma4 status`.
- **Aktuell:** kommt mit den Snap-Updates.
- **Entfernen:** löscht Modell, Dienst, alle Gespräche und offene Vorschläge. Abgelegte Belege bleiben, wo sie sind.

## Fenster und Symbol in der Leiste

Rechts in der Leiste sitzt immer ein kleiner Wichtel. Er startet mit der Anmeldung, wenn du das nicht unter „Allgemein“ abschaltest.

- **Öffnen:** Klick auf das Symbol und „Wichtel öffnen“, Doppelklick oder über das Startmenü.
- **X im Fenster:** schließt nur das Fenster, das Symbol bleibt.
- **Beenden:** Rechtsklick auf das Symbol, dann „Beenden“. Updates, Virenschutz und Sicherungen laufen als Systemdienste trotzdem weiter. Beim nächsten Anmelden oder Öffnen ist das Symbol wieder da.
- **Leiste unten:** Ubuntus Leiste sitzt normalerweise oben. Die Einrichtung setzt sie einmalig an den unteren Rand, im Fenster unter „Allgemein“ schaltest du das um. Das gilt für GNOME 46 (Ubuntu 24.04), auf anderen Versionen bleibt die Leiste oben.
- **Auf einen Blick:** Oben steht, ob alles aktuell ist, ein Neustart ansteht oder der Schutz eine Lücke hat.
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

- **Installation:** über den Haken „Claude“, aus Anthropics offizieller apt-Quelle, mit geprüftem Signaturschlüssel.
- **Updates:** kommen mit den Systemupdates, solange „Dauerhaft aktualisieren“ an ist. Nach einem Update die App bei Gelegenheit neu starten.
- **Cowork:** Für die Virtualisierung kommt der Benutzer in die Gruppe `kvm`, und das Modul `vhost_vsock` wird geladen. Ohne `/dev/kvm` im BIOS/UEFI „Intel VT-x“ bzw. „AMD-V“ einschalten.

## Datensicherung

Einstellen kannst du sie schon in der Auswahl vor dem ersten Lauf, später unter „Sicherung“. Dort wählst du aus, welche Ordner gesichert werden und wohin.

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
- **Getrennt:** Jede Web-App hat ihren eigenen Ordner unter `~/.local/share/systempflege/web/`. Sie sehen einander und deinen Browser nicht und lassen sich restlos löschen.
- **Aktuell:** Chrome kommt mit den Systemupdates, die Dienste selbst liefert der Anbieter immer in der neuesten Fassung.
- **Anmelden:** je Web-App einmal, auch bei Gemini und Drive getrennt. WhatsApp koppelst du per QR-Code mit dem Handy.
- **Drive im Dateimanager:** über Ubuntus Online-Konten. Dateien werden beim Öffnen geladen, es gibt keine Offline-Kopien. Ab Ubuntu 26.04 fällt diese Funktion weg, das Drive-Fenster bleibt.
- **Weitere Web-Apps:** ein Eintrag in `dateien/programme.json`.

## PDF-Programm

- **Leser:** Ubuntus Dokumentenbetrachter (Evince), unter KDE Okular.
- **Doppelklick auf DOCX, ODT oder RTF:** öffnet das Dokument als PDF. Speichern mit **Datei → Speichern unter**.
- **Rechtsklick → Skripte → „Als PDF speichern“:** legt die PDF neben das Original, auch für Excel und PowerPoint. Nichts wird überschrieben. Unter KDE heißt der Eintrag direkt „Als PDF speichern“.
- **Im Hintergrund:** LibreOffice ohne Oberfläche wandelt unsichtbar um. Ersatzschriften für Calibri, Cambria, Arial und Times halten das Layout originalgetreu.

## Schutz

Die Seite „Schutz“ zeigt auf einen Blick, wie gut der Rechner geschützt ist, und was du noch tun kannst. Im Hintergrund läuft dafür nichts dauerhaft.

| Geprüft wird | Was dahintersteckt |
|---|---|
| **Firewall** | ufw, eingehend gesperrt. Schon genutzte Ports bleiben offen, Docker-Ports an der Firewall vorbei werden gemeldet |
| **Updates** | laufen sie, steht ein Neustart aus? |
| **Virenschutz** | Virendatenbank aktuell, Funde |
| **Abschottung** | AppArmor begrenzt, was Programme dürfen |
| **Fernzugang** | SSH: aus, nur mit Schlüssel oder mit Passwort |
| **Anmeldung** | Konten ohne Passwort oder mit unerwartet vollen Rechten |
| **Sicherer Start** | Secure Boot |
| **Verschlüsselung** | der Festplatte. Geht nur beim Installieren von Ubuntu, für tragbare Geräte sehr zu empfehlen |

### Virenprüfung

| Auswahl | Was passiert |
|---|---|
| **Täglich** | jede Nacht neue und geänderte Dateien, einmal pro Woche alles |
| **Wöchentlich** (Standard) | einmal pro Woche nachts alles |
| **Monatlich** | einmal im Monat nachts alles |
| **Von Hand** | nur mit „Jetzt prüfen“ |

- **Schont den Rechner:** niedrigste Priorität, höchstens 60 % eines Prozessorkerns. Bei knappem Arbeitsspeicher oder schwachem Akku wartet die Prüfung auf die nächste Nacht. Einen dauerhaft laufenden Virenwächter gibt es bewusst nicht, er würde rund 1 GB Arbeitsspeicher belegen.
- **Eingesperrt:** Der Scanner liest fremde Dateien und darf deshalb selbst nichts schreiben und nicht ins Netz.
- **Funde** werden gemeldet, nicht gelöscht, denn Fehlalarme kommen vor. Die Liste steht in `/var/lib/systempflege/virenfunde.txt`.

### Wächter

Schadprogramme wollen den nächsten Neustart überleben und tragen sich dafür irgendwo ein. Der Wächter vergleicht diese Stellen einmal am Tag mit dem Vortag und meldet, was dazugekommen ist und nicht aus einem installierten Paket stammt. Er löscht nichts. Was Wichtel selbst einrichtet, meldet er nicht.

### Fest eingerichtet

- **Kernel:** maßvolle Härtung, seltene Netzprotokolle gesperrt.
- **SSH (nur wenn es läuft):** kein root-Login, höchstens vier Versuche, Durchprobieren wird ausgebremst.
- **Ohne Passwort** erlaubt eine eng gefasste `sudo`-Regel nur: Energiemodus umschalten, die lokale KI ein- und ausschalten, eine Prüfung anstoßen.
- **Programme, Updates und Firewall nur mit Passwort:** Das Fenster darf einen einzigen Verwaltungsbefehl starten (`systempflege-verwalten`), und der nimmt nur feste Wörter an.
- **Telemetrie und Werbung:** keine Absturzberichte und Nutzungsstatistik an Ubuntu, keine Werbung in apt und im Terminal.
- **Bildschirmsperre:** Der Rechner sperrt nie von selbst. Beim Weggehen sperrst du mit Super + L.

Überblick im Terminal: `systempflege-sicherheit`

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
