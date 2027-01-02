# Security

[Deutsch weiter unten](#sicherheit)

Wichtel works with administrator rights. That is why every hole matters.

### Report a hole

Please do **not** open a public issue. Use the tab **Security** on GitHub and there **Report a vulnerability**. Only the maintainers of Wichtel can see the report.

The versions of Wichtel and Ubuntu, the single steps and what happens are helpful. Please do not send real names, addresses, passwords or logs.

If the button is missing, open an issue that only says “I want to report a security hole”, without details.

### Which version gets fixes

Only the latest. The install command brings Wichtel up to date, your settings stay.

### How Wichtel limits his rights

- Everything that needs administrator rights goes through a single command (`systempflege-verwalten`). It only accepts fixed words and asks for the password.
- Only switching the energy mode, turning the local AI on and off and starting a scan are allowed without a password.
- The AI chooses from a fixed list. Its answers never become commands, and it has no access to files.
- The language model has no internet (`IPAddressDeny=any` in systemd) and only answers with a key. Before Wichtel sends it anything, he checks that the service at the port really belongs to it.
- Files from others are read by a process without network, without your other files and with fixed limits (Landlock, seccomp, rlimits). If the kernel cannot do that, the file stays closed.
- Texts from others only reach the AI through one check. Every answer passes a second one. `gestaltung/leitplanken.py` tries both with attacks in four languages before every commit.
- The virus scanner may not write anything and has no network access.
- Third-party package sources are only added with a verified key.

### What does not belong here

Please report holes in Ubuntu, Claude, Chrome, ClamAV and other programs to their makers.

---

## Sicherheit

Wichtel arbeitet mit Verwalterrechten. Deshalb ist jede Lücke wichtig.

### Eine Lücke melden

Bitte **nicht** als öffentliches Issue. Nutze stattdessen auf GitHub den Reiter **Security** und dort **Report a vulnerability**. So sieht die Meldung nur, wer Wichtel pflegt.

Hilfreich sind die Fassung von Wichtel und von Ubuntu, die einzelnen Schritte und was dabei passiert. Bitte keine echten Namen, Adressen, Passwörter oder Protokolle mitschicken.

Fehlt der Knopf dort, eröffne ein Issue nur mit dem Satz „Ich möchte eine Sicherheitslücke melden“, ohne Einzelheiten.

### Welche Fassung Korrekturen bekommt

Nur die neueste. Der Befehl zum Installieren bringt Wichtel auf den aktuellen Stand, deine Einstellungen bleiben.

### Wie Wichtel seine Rechte begrenzt

- Alles, was Verwalterrechte braucht, läuft über einen einzigen Befehl (`systempflege-verwalten`). Er nimmt nur feste Wörter an und fragt nach dem Passwort.
- Ohne Passwort erlaubt sind nur Energiemodus, die lokale KI an und aus und das Starten einer Prüfung.
- Die KI wählt aus einer festen Liste. Aus ihren Antworten entstehen nie Befehle, und sie hat keinen Zugriff auf Dateien.
- Das Sprachmodell hat kein Internet (`IPAddressDeny=any` in systemd) und antwortet nur mit einem Schlüssel. Bevor Wichtel ihm etwas schickt, prüft er, ob der Dienst am Anschluss wirklich dazugehört.
- Fremde Dateien liest ein Prozess ohne Netz, ohne deine anderen Dateien und mit festen Grenzen (Landlock, seccomp, rlimits). Kann der Kernel das nicht, bleibt die Datei zu.
- Fremde Texte erreichen die KI nur durch eine Prüfung. Jede Antwort geht durch eine zweite. `gestaltung/leitplanken.py` probiert beide vor jedem Commit mit Angriffen in vier Sprachen aus.
- Der Virenscanner darf nichts schreiben und nicht ins Netz.
- Fremde Paketquellen werden nur mit geprüftem Schlüssel eingetragen.

### Was nicht dazugehört

Lücken in Ubuntu, Claude, Chrome, ClamAV und anderen fremden Programmen meldest du bitte bei deren Herstellern.
