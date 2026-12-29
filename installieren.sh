#!/usr/bin/env bash
# Systempflege – Installation mit einem Befehl auf einem frischen Ubuntu (24.04 oder neuer):
#
#   bash <(wget -qO- https://raw.githubusercontent.com/florianbottermann-noga/systempflege_ubuntu/main/installieren.sh)
#
# Holt die aktuelle Fassung nach ~/Projekte/systempflege_ubuntu (oder bringt sie dort auf den neuesten Stand)
# und startet die Einrichtung. Derselbe Befehl aktualisiert später auch die Systempflege selbst.
set -u
REPO=https://github.com/florianbottermann-noga/systempflege_ubuntu.git
ZIEL="${SYSTEMPFLEGE_ORDNER:-$HOME/Projekte/systempflege_ubuntu}"

[ "$(id -u)" -ne 0 ] || { echo "Bitte ohne sudo starten – das Skript fragt selbst nach dem Passwort."; exit 1; }
grep -qi ubuntu /etc/os-release || { echo "Diese Systempflege ist für Ubuntu gedacht."; exit 1; }

if ! command -v git >/dev/null; then
  echo "▶ git wird installiert (einmal das sudo-Passwort eingeben):"
  sudo apt-get update -qq || true      # läuft evtl. gerade schon im Hintergrund
  sudo apt-get install -y -qq -o DPkg::Lock::Timeout=600 git || { echo "git ließ sich nicht installieren."; exit 1; }
fi

if [ -d "$ZIEL/.git" ]; then
  echo "▶ Systempflege in $ZIEL wird aktualisiert …"
  git -C "$ZIEL" pull --ff-only -q || { echo "Aktualisieren fehlgeschlagen – lokale Änderungen in $ZIEL?"; exit 1; }
else
  echo "▶ Systempflege wird nach $ZIEL geholt …"
  mkdir -p "$(dirname "$ZIEL")"
  git clone -q "$REPO" "$ZIEL" || { echo "Herunterladen fehlgeschlagen."; exit 1; }
fi

# Prüfung vor jedem Commit einschalten: nichts Privates gelangt versehentlich ins Repository
git -C "$ZIEL" config core.hooksPath .githooks

exec bash "$ZIEL/einrichten.sh"
