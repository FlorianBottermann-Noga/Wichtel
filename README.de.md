<p align="center"><img src="bilder/de/wichtel.png" width="960" alt="Zwei Fenster von Wichtel: die Programme nach Themen, daneben die Übersicht in einem schmalen Fenster im dunklen Design"></p>

<p align="center"><a href="README.md">English</a> · <b>Deutsch</b> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a></p>

# Wichtel

**Der gute Geist für deinen Ubuntu-Rechner.** Er spielt Updates ein, schützt, sichert und hilft, wenn du etwas brauchst. Du richtest ihn einmal ein und vergisst ihn dann.

- **Aktuell:** Ubuntu und deine Programme auf dem neuesten Stand, ohne einen Klick
- **Geschützt:** Firewall, Virenprüfung, acht tägliche Prüfungen und ein Wächter, der meldet, wenn sich etwas heimlich einnistet
- **Gesichert:** deine Ordner auf einer externen Festplatte oder verschlüsselt in Google Drive, mit älteren Fassungen
- **Hilfsbereit:** Super + W drücken und in normalen Worten schreiben, was du möchtest
- **Ordentlich:** eine Werkstatt, die deine Dateien sortiert und benennt, auf Vorschlag und auf Knopfdruck

Kein Konto, keine Statistik, kein Terminal-Wissen nötig. Open Source und kostenlos für alle. Spricht Deutsch, Englisch, Spanisch und Französisch.

## Installieren

Du brauchst Ubuntu 24.04 oder neuer. Öffne ein Terminal (Strg + Alt + T), füge diese Zeile ein und drücke Enter:

```bash
bash <(wget -qO- https://raw.githubusercontent.com/FlorianBottermann-Noga/Wichtel/main/installieren.sh)
```

Das Terminal fragt einmal nach deinem Passwort. Danach öffnet sich ein Fenster. Dort liest du die [Nutzungsbedingungen](hilfe/bedingungen.de.md) und die [Lizenz](hilfe/lizenz.md), stimmst zu und wählst aus, was Wichtel tun soll. Ohne deine Zustimmung geht es nicht weiter. Erst wenn du auf „Speichern und loslegen“ klickst, wird etwas umgestellt. Was gerade geschieht, siehst du im selben Fenster. Lass das Terminal so lange offen. Beim ersten Mal kann es über eine Stunde dauern, weil Ubuntu auch seine eigenen Updates lädt und installiert. Du kannst weiterarbeiten und das Fenster im Hintergrund lassen.

Du willst vorher wissen, was passiert? Das steht in der Hilfe unter [Was Wichtel an Ubuntu ändert](hilfe/de.md#was-wichtel-an-ubuntu-ändert). Der ganze Code liegt hier offen.

**Aktualisieren:** Wichtel sagt Bescheid, wenn es eine neue Fassung gibt. Ein Klick genügt. Derselbe Befehl von oben geht auch.

**Entfernen:** In der Hilfe ganz unten auf „Wichtel entfernen“ klicken. Danach gelten wieder die Einstellungen von Ubuntu.

## Frag Wichtel

![Frag Wichtel: tippen, und er fragt vor jeder Änderung nach](bilder/de/frag-wichtel.gif)

| Du schreibst | Wichtel macht |
|---|---|
| „die Laufwerke links stören mich“ | blendet sie in der Leiste aus |
| „die Maus ist zu schnell“, „Leiste nach unten“, „Schrift größer“ | stellt es ein |
| „Akku schonen“ | schaltet auf Energie sparen |
| „mach dunkel“, „Helligkeit 40 %“, „Hintergrund dunkelgrau“ | macht es so |
| „warum ist der Rechner langsam“ | zeigt, was ihn beschäftigt |
| „wo ist der Mietvertrag“ | findet die Datei |
| „erinner mich in 20 Minuten an die Nudeln“ | meldet sich rechtzeitig |
| „Backup starten“, „auf Viren prüfen“ | legt los |
| „ist alles in Ordnung?“ | zeigt, wie es dem Rechner geht |

Er kennt fast 200 Einstellungen und Auskünfte von Ubuntu. Du musst sie nicht beim Namen nennen, es reicht zu sagen, was dich stört. Ist etwas nicht eindeutig, stehen mehrere Vorschläge zur Wahl. Weiß er es nicht, zeigt er dir die passende Seite in der Anleitung von Ubuntu.

Bevor sich etwas ändert, fragt er nach, und danach genügt ein Klick auf „Rückgängig“. Löschen, installieren, bezahlen, Nachrichten schicken und den Schutz abschalten kann er auf diesem Weg nicht.

Wer lieber stöbert, findet alles unter „Einstellungen“, nach Themen geordnet und mit Suchfeld.

![Einstellungen: links die Themen von Ubuntu, rechts die Schalter für die Leiste](bilder/de/einstellungen.png)

## Lokale KI-Assistenz, wenn du willst

Mit einem Haken holst du dir Gemma 4 dazu, ein Sprachmodell, das ganz auf deinem Rechner läuft. Du bekommst eine Assistenz wie gewohnt: links deine Chats, rechts das Gespräch. Sie schreibt Texte, erklärt, übersetzt und liest PDF, Word-Dateien und Fotos. Fakten schlägt sie bei Wikipedia nach, wenn du es erlaubst, und nennt die Quelle. Rechnen und Tage zählen übernimmt Wichtel selbst. Deine Chats bleiben auf dem Rechner.

![Die lokale KI-Assistenz: links die Chats, rechts eine Tatsache mit Quelle, eine Frage nach Tagen und ein kurzer Brief](bilder/de/assistenz.png)

Sie sagt dir klar, was sie kann und was nicht: Sie ist klein, ihr Wissen endet Anfang 2025, und sie tut nie etwas von allein. Bittest du sie, etwas am Rechner zu ändern, schlägt sie es vor, und erst dein Klick führt es aus.

### Die KI sitzt in einem Käfig

Ein Brief oder eine Webseite kann versuchen, eine KI zu überlisten. Deshalb entscheidet bei Wichtel das Programm und nicht die KI.

- **Käfig:** Ubuntu sperrt dem Sprachmodell das Internet, und ohne Schlüssel antwortet es niemandem. PDF, Word und Fotos öffnet ein abgeschottetes Programm, das von deinen Dateien nur diese eine sieht.
- **Leitplanken:** Versteckte Anweisungen fallen heraus, bevor die KI sie liest. Jede Antwort, jeder Link und jeder Suchbegriff wird geprüft. Dein „Ja“ gilt einmal und zehn Minuten lang.
- **Zum Nachsehen:** Das Fenster zeigt, ob der Käfig steht und was aufgehalten wurde. Mit einem Klick greift Wichtel seine eigene KI an und zeigt dir das Ergebnis.

Kein Filter erkennt alles. Was geht und was nicht, steht in der [Hilfe](hilfe/de.md#so-ist-die-ki-gesichert).

### Werkstatt

Die Werkstatt bringt Ordnung in deine Dateien: Belege einsortieren, Dateien benennen, den Eingang aufräumen, Fotos nach Jahr ablegen, Doppelte finden. Aus `scan_0042.pdf` wird der Vorschlag `2026-03-14 Stadtwerke Musterstadt Rechnung 84,81 EUR.pdf` im passenden Ordner. Verschoben wird erst, wenn du zustimmst, gelöscht wird nie, und jeder Schritt lässt sich zurücknehmen.

![Vorschläge der Werkstatt mit Haken zum Bestätigen](bilder/de/werkstatt.png)

Mit einem zweiten Haken kommt OpenCode dazu, eine quelloffene Programmierhilfe mit eigenem Fenster. Sie nutzt nur dieses Modell, dein Code bleibt also auf dem Rechner. Für kleine Aufgaben reicht das gut.

## Was sonst noch drin ist

- **Programme mit einem Haken** installieren und restlos löschen, nach Themen sortiert und mit einem Link zur offiziellen Seite:
  - KI: Claude, ChatGPT, Google Gemini, Meta Muse, [Alias](https://github.com/FlorianBottermann-Noga/Alias/blob/main/README.de.md), lokale KI, OpenCode
  - Büro und Schreiben: LibreOffice, OpenOffice, [Publisher](https://github.com/FlorianBottermann-Noga/Publisher)
  - Internet und Nachrichten: Firefox, Google Chrome, Thunderbird, Signal, WhatsApp Web
  - Datenaustausch: Google Drive, Nextcloud, LocalSend
  - Bild, Ton und Video: GIMP, Inkscape, VLC
  - Programmieren: GitHub, Visual Studio Code
  - Sicherheit: KeePassXC, Virenscanner
- **Drei Energiemodi:** volle Leistung, ausgewogen, sparen
- **Word-Dateien** mit einem Doppelklick als PDF öffnen
- **Akku schonen:** lädt nur bis 80 %, wenn der Laptop es kann
- **Schlank:** Wichtel arbeitet nur, wenn es etwas zu tun gibt. Kein Virenwächter, der dauernd mitläuft und bremst

Alles ist in der [Hilfe](hilfe/de.md) erklärt, kurz und in einfachen Worten.

## Kann ich ihm vertrauen?

- **Offen:** Du kannst jede Zeile nachlesen. Es sind Skripte in Bash und Python, nichts ist vorgefertigt oder versteckt.
- **Nur geprüfte Quellen:** Programme kommen aus Ubuntu oder direkt vom Hersteller, mit geprüftem Schlüssel oder geprüfter Unterschrift. Nur Alias kommt stattdessen mit geprüfter Prüfsumme von GitHub und wird deshalb nie von allein aktualisiert.
- **Wenig Rechte:** Alles Wichtige braucht dein Passwort. Das Fenster darf nur einen einzigen Verwaltungsbefehl starten, und der kennt nur feste Wörter.
- **Keine Daten:** Wichtel hat keinen eigenen Server. Womit er sich verbindet, steht unter [Deine Daten](hilfe/de.md#deine-daten).
- **Umkehrbar:** Beim Entfernen nimmt er seine Änderungen zurück.

Eine Sicherheitslücke gefunden? Bitte so melden: [SECURITY.md](SECURITY.md)

## Gut zu wissen

- **Getestet** mit Ubuntu 24.04 und 26.04 mit der normalen GNOME-Oberfläche. Die lokale KI und OpenCode sind bisher nur mit 24.04 getestet, ChatGPT, Alias und Signal nur ohne Anmeldung, die neuen Programme aus Version 1.7 nur mit 24.04. Kubuntu und andere Varianten sind vorgesehen, aber noch nicht geprüft.
- **Sprachen:** Befehle und Einstellungsdateien behalten ihre deutschen Namen. Die englischen, spanischen und französischen Texte hat noch niemand geprüft, der die Sprache von klein auf spricht. Korrekturen sind sehr willkommen, siehe [CONTRIBUTING.md](CONTRIBUTING.md).
- **Eigene Sicherung:** Kein Programm ersetzt eine Kopie deiner wichtigsten Dateien an einem zweiten Ort.

## Mitmachen

[Fehler und Ideen](https://github.com/FlorianBottermann-Noga/Wichtel/issues) sind willkommen, Code auch. Lieber privat? In Wichtel führt der Briefumschlag oben links zum Kontaktformular. Wie das geht, steht in [CONTRIBUTING.md](CONTRIBUTING.md). Was sich geändert hat, steht in [CHANGELOG.md](CHANGELOG.md).

## Lizenz

Wichtel ist **Open Source** und steht unter der [GNU General Public License, Version 3](LICENSE). Jeder darf ihn kostenlos benutzen, verändern und weitergeben, privat und bei der Arbeit. Wer ihn weitergibt, tut das wieder unter der GPL 3 und mit dem Quelltext. Das gilt auch für alle früheren Versionen in diesem Repository. Einfach erklärt steht das in [hilfe/lizenz.md](hilfe/lizenz.md). Fremde Programme und Marken stehen in [hilfe/dritte.de.md](hilfe/dritte.de.md).

Wichtel ist ein unabhängiges Projekt und gehört nicht zu Canonical, Anthropic, OpenAI, Google oder Meta. Entstanden ist er mit Hilfe von Claude (Anthropic).

## Privates Projekt

Wichtel ist ein rein privates Projekt von Florian Bottermann-Noga. Es ist außerhalb seiner Arbeitszeit und ausschließlich mit privaten Ressourcen entstanden und hat nichts mit seiner beruflichen Tätigkeit in der öffentlichen Verwaltung zu tun.

## Haftungsausschluss

Florian Bottermann-Noga hat Wichtel nach bestem Wissen und Gewissen entwickelt, getestet und optimiert, auch mit Hilfe von künstlicher Intelligenz. Trotzdem kann der Code Fehler enthalten. **Du nutzt Wichtel auf eigenes Risiko.** Sichere deine Daten regelmäßig und prüfe wichtige Ergebnisse selbst.

Wichtel wird kostenlos und ohne Gewähr bereitgestellt. Die Haftung für Schäden aus der Nutzung ist ausgeschlossen, soweit das Gesetz das zulässt, etwa für Schäden durch Fehler im Code, Datenverlust, Ausfälle oder falsche Ergebnisse.

Nicht ausgeschlossen ist die Haftung bei Vorsatz und grober Fahrlässigkeit, bei Verletzung von Leben, Körper oder Gesundheit, für arglistig verschwiegene Mängel sowie nach dem Produkthaftungsgesetz und anderen zwingenden Vorschriften.

## Kontakt

Florian Bottermann-Noga<br>
Im Hufschmied 8<br>
45894 Gelsenkirchen<br>
Nordrhein-Westfalen, Deutschland

E-Mail: [mail@bottermann-noga.com](mailto:mail@bottermann-noga.com)<br>
Website: [bottermann-noga.com](https://bottermann-noga.com)
