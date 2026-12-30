# Sicherheit

Wichtel arbeitet mit Verwalterrechten. Deshalb ist jede Lücke wichtig.

## Eine Lücke melden

Bitte **nicht** als öffentliches Issue. Nutze stattdessen auf GitHub den Reiter **Security** und dort **Report a vulnerability**. So sieht die Meldung nur, wer Wichtel pflegt.

Hilfreich sind die Fassung von Wichtel und von Ubuntu, die einzelnen Schritte und was dabei passiert. Bitte keine echten Namen, Adressen, Passwörter oder Protokolle mitschicken.

Fehlt der Knopf dort, eröffne ein Issue nur mit dem Satz „Ich möchte eine Sicherheitslücke melden“, ohne Einzelheiten.

## Welche Fassung Korrekturen bekommt

Nur die neueste. Der Befehl zum Installieren bringt Wichtel auf den aktuellen Stand, deine Einstellungen bleiben.

## Wie Wichtel seine Rechte begrenzt

- Alles, was Verwalterrechte braucht, läuft über einen einzigen Befehl (`systempflege-verwalten`). Er nimmt nur feste Wörter an und fragt nach dem Passwort.
- Ohne Passwort erlaubt sind nur Energiemodus, die lokale KI an und aus und das Starten einer Prüfung.
- Die KI wählt aus einer festen Liste. Aus ihren Antworten entstehen nie Befehle, und sie hat keinen Zugriff auf Dateien.
- Der Virenscanner darf nichts schreiben und nicht ins Netz.
- Fremde Paketquellen werden nur mit geprüftem Schlüssel eingetragen.

## Was nicht dazugehört

Lücken in Ubuntu, Claude, Chrome, ClamAV und anderen fremden Programmen meldest du bitte bei deren Herstellern.
