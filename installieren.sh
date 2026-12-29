#!/usr/bin/env bash
# Wichtel – Installation mit einem Befehl auf einem frischen Ubuntu (24.04 oder neuer). Der Befehl steht in der README.
#
# Holt die aktuelle Fassung nach ~/Projekte/Wichtel (oder bringt sie dort auf den neuesten Stand) und startet
# die Einrichtung. Derselbe Befehl aktualisiert später auch Wichtel selbst.
set -u
KONTO=https://github.com/florianbottermann-noga
NAMEN=(Wichtel systempflege_ubuntu)      # der heutige und der frühere Name des Repositorys
ZIEL="${SYSTEMPFLEGE_ORDNER:-$HOME/Projekte/Wichtel}"
FRUEHER="$HOME/Projekte/systempflege_ubuntu"

[ "$(id -u)" -ne 0 ] || { echo "Bitte ohne sudo starten – das Skript fragt selbst nach dem Passwort."; exit 1; }
grep -qi ubuntu /etc/os-release || { echo "Wichtel ist für Ubuntu gedacht."; exit 1; }

if ! command -v git >/dev/null; then
  echo "▶ git wird installiert (einmal das sudo-Passwort eingeben):"
  sudo apt-get update -qq || true      # läuft evtl. gerade schon im Hintergrund
  sudo apt-get install -y -qq -o DPkg::Lock::Timeout=600 git || { echo "git ließ sich nicht installieren."; exit 1; }
fi

REPO=""
for n in "${NAMEN[@]}"; do
  GIT_TERMINAL_PROMPT=0 git ls-remote -q "$KONTO/$n.git" HEAD >/dev/null 2>&1 && { REPO="$KONTO/$n.git"; break; }
done
[ -n "$REPO" ] || { echo "GitHub ist gerade nicht erreichbar. Bitte später noch einmal versuchen."; exit 1; }

# Der Ordner hieß früher anders: einmalig umziehen statt einen zweiten anzulegen
if [ ! -e "$ZIEL" ] && [ -d "$FRUEHER/.git" ]; then
  mkdir -p "$(dirname "$ZIEL")"; mv "$FRUEHER" "$ZIEL" && echo "▶ Ordner umbenannt: $ZIEL"
fi

if [ -d "$ZIEL/.git" ]; then
  echo "▶ Wichtel in $ZIEL wird aktualisiert …"
  git -C "$ZIEL" remote set-url origin "$REPO"
  git -C "$ZIEL" pull --ff-only -q || { echo "Aktualisieren fehlgeschlagen – lokale Änderungen in $ZIEL?"; exit 1; }
else
  echo "▶ Wichtel wird nach $ZIEL geholt …"
  mkdir -p "$(dirname "$ZIEL")"
  git clone -q "$REPO" "$ZIEL" || { echo "Herunterladen fehlgeschlagen."; exit 1; }
fi

# Prüfung vor jedem Commit einschalten: nichts Privates gelangt versehentlich ins Repository
git -C "$ZIEL" config core.hooksPath .githooks

exec bash "$ZIEL/einrichten.sh"
