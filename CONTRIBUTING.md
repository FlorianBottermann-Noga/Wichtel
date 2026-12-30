# Contributing

[Deutsch weiter unten](#mitmachen)

Great that you want to make Wichtel better. Bug reports and ideas are just as welcome as code. You can write in English, German, Spanish or French.

### No real data

Please never publish names, email addresses, computer names, IP addresses or logs with such details, not even in pictures. Made-up examples are all we need.

### Report a bug

- **Security holes:** not in public, see [SECURITY.md](SECURITY.md).
- **Everything else:** as an [issue](https://github.com/florianbottermann-noga/systempflege_ubuntu/issues). What did you do, what should have happened, what happened instead? Please add the versions of Wichtel and Ubuntu.

### Contribute code

1. The rules are in [CLAUDE.md](CLAUDE.md) (in German). They apply to people as well.
2. Before every commit, `bash pruefen.sh` has to pass without findings. Turn on the hook for it with `git config core.hooksPath .githooks`.
3. Try changes in a virtual machine with Ubuntu 24.04, not on your own computer.
4. Running the setup again must not break anything, and `systempflege-entfernen` has to undo everything.
5. Code, comments and commits are in German. Texts that users see are short, without technical terms, and exist in all four languages.

### Translations

- The texts of the program are in `dateien/sprachen/en.po`, `es.po` and `fr.po`. Open them with [Poedit](https://poedit.net/) or a text editor and change only `msgstr`. Placeholders such as `{}` and `%s` have to stay.
- Help and third-party software are in `hilfe/`, the summary of the license is in `LICENSE.md`.
- Which sentences “Ask Wichtel” understands is defined in `dateien/sprachen/regeln_*.py`. Examples for testing are in `gestaltung/saetze.py`.
- New texts in the code are added to all files by `python3 gestaltung/texte.py`.
- Another language? Please open an issue, then we can work it out together.

### Rights to contributions

Wichtel is under the PolyForm Noncommercial License 1.0.0 ([LICENSE.md](LICENSE.md)). The author grants commercial licenses on request. So that this also works for contributions:

By contributing you confirm that you created the contribution yourself or are allowed to contribute it. You grant Florian Bottermann-Noga (SlowAutomatics), the author of Wichtel, a simple, irrevocable, free right, unlimited in time and place, to use, change and publish it and to pass it on under the license of Wichtel **or any other license, including commercial ones**. You keep your own rights to your contribution. Contributions to `dateien/leiste-unten` are under the GPL, version 2 or later. If the two versions differ, the German text below counts.

Without this agreement a contribution can unfortunately not be accepted.

---

## Mitmachen

Schön, dass du Wichtel besser machen willst. Fehlerberichte und Ideen sind genauso willkommen wie Code.

### Keine echten Daten

Bitte nie Namen, E-Mail-Adressen, Rechnernamen, IP-Adressen oder Protokolle mit solchen Angaben veröffentlichen, auch nicht auf Bildern. Erfundene Beispiele reichen völlig.

### Fehler melden

- **Sicherheitslücken** nicht öffentlich melden, siehe [SECURITY.md](SECURITY.md).
- **Alles andere** als [Issue](https://github.com/florianbottermann-noga/systempflege_ubuntu/issues): Was hast du gemacht, was sollte passieren, was ist passiert? Dazu die Fassung von Wichtel und von Ubuntu.

### Code beitragen

1. Die Regeln stehen in [CLAUDE.md](CLAUDE.md). Sie gelten für Menschen genauso.
2. Vor jedem Commit muss `bash pruefen.sh` ohne Fund durchlaufen. Der Hook dafür wird mit `git config core.hooksPath .githooks` eingeschaltet.
3. Probiere Änderungen in einer virtuellen Maschine mit Ubuntu 24.04 aus, nicht auf deinem eigenen Rechner.
4. Ein erneuter Lauf darf nichts kaputt machen, und `systempflege-entfernen` muss alles wieder zurücknehmen.
5. Code, Kommentare und Commits sind deutsch. Texte, die Benutzer sehen, sind kurz, ohne Fachwörter und stehen in allen vier Sprachen da.

### Übersetzungen

- Die Texte des Programms liegen in `dateien/sprachen/en.po`, `es.po` und `fr.po`. Öffne sie mit [Poedit](https://poedit.net/) oder einem Texteditor und ändere nur `msgstr`. Platzhalter wie `{}` und `%s` müssen bleiben.
- Hilfe und fremde Programme stehen in `hilfe/`, die Kurzfassung der Lizenz in `LICENSE.md`.
- Welche Sätze „Frag Wichtel“ versteht, steht in `dateien/sprachen/regeln_*.py`. Beispiele zum Prüfen sind in `gestaltung/saetze.py`.
- Neue Texte im Code trägt `python3 gestaltung/texte.py` in alle Dateien ein.
- Eine weitere Sprache? Mach gern ein Issue auf, dann überlegen wir gemeinsam.

### Rechte an Beiträgen

Wichtel steht unter der PolyForm Noncommercial License 1.0.0 ([LICENSE.md](LICENSE.md)). Gewerbliche Lizenzen vergibt der Urheber auf Anfrage. Damit das auch für Beiträge geht:

Mit einem Beitrag bestätigst du, dass du ihn selbst geschaffen hast oder ihn beitragen darfst. Du räumst Florian Bottermann-Noga (SlowAutomatics), dem Urheber von Wichtel, ein einfaches, zeitlich und räumlich unbeschränktes, unwiderrufliches und kostenloses Recht ein, ihn zu nutzen, zu ändern, zu veröffentlichen und unter der Lizenz von Wichtel **oder jeder anderen Lizenz, auch gewerblich**, weiterzugeben. Deine eigenen Rechte an deinem Beitrag bleiben dir. Beiträge zu `dateien/leiste-unten` stehen unter der GPL, Version 2 oder später.

Ohne dieses Einverständnis kann ein Beitrag leider nicht übernommen werden.
