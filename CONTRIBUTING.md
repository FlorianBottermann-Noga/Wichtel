# Mitmachen

Schön, dass du Wichtel besser machen willst. Fehlerberichte und Ideen sind genauso willkommen wie Code.

## Keine echten Daten

Bitte nie Namen, E-Mail-Adressen, Rechnernamen, IP-Adressen oder Protokolle mit solchen Angaben veröffentlichen, auch nicht auf Bildern. Erfundene Beispiele reichen völlig.

## Fehler melden

- **Sicherheitslücken** nicht öffentlich melden, siehe [SECURITY.md](SECURITY.md).
- **Alles andere** als [Issue](https://github.com/florianbottermann-noga/systempflege_ubuntu/issues): Was hast du gemacht, was sollte passieren, was ist passiert? Dazu die Fassung von Wichtel und von Ubuntu.

## Code beitragen

1. Die Regeln stehen in [CLAUDE.md](CLAUDE.md). Sie gelten für Menschen genauso.
2. Vor jedem Commit muss `bash pruefen.sh` ohne Fund durchlaufen. Der Hook dafür wird mit `git config core.hooksPath .githooks` eingeschaltet.
3. Probiere Änderungen in einer virtuellen Maschine mit Ubuntu 24.04 aus, nicht auf deinem eigenen Rechner.
4. Ein erneuter Lauf darf nichts kaputt machen, und `systempflege-entfernen` muss alles wieder zurücknehmen.
5. Neue Texte sind auf Deutsch, kurz und ohne Fachwörter.

## Rechte an Beiträgen

Wichtel steht unter der PolyForm Noncommercial License 1.0.0 ([LICENSE.md](LICENSE.md)). Gewerbliche Lizenzen vergibt der Urheber auf Anfrage. Damit das auch für Beiträge geht:

Mit einem Beitrag bestätigst du, dass du ihn selbst geschaffen hast oder ihn beitragen darfst. Du räumst Florian Bottermann-Noga (SlowAutomatics), dem Urheber von Wichtel, ein einfaches, zeitlich und räumlich unbeschränktes, unwiderrufliches und kostenloses Recht ein, ihn zu nutzen, zu ändern, zu veröffentlichen und unter der Lizenz von Wichtel **oder jeder anderen Lizenz, auch gewerblich**, weiterzugeben. Deine eigenen Rechte an deinem Beitrag bleiben dir. Beiträge zu `dateien/leiste-unten` stehen unter der GPL, Version 2 oder später.

Ohne dieses Einverständnis kann ein Beitrag leider nicht übernommen werden.
