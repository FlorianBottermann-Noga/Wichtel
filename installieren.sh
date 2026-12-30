#!/usr/bin/env bash
# Installiert Wichtel mit einem Befehl auf Ubuntu 24.04 oder neuer. Der Befehl steht in der README.
#
# Holt die aktuelle Fassung (oder bringt sie auf den neuesten Stand) und startet die Einrichtung. Derselbe Befehl
# aktualisiert später auch Wichtel selbst. Was dahinter steht, wird weitergereicht, zum Beispiel --auswahl.
set -u
KONTO=https://github.com/florianbottermann-noga
NAMEN=(wichtel systempflege_ubuntu)      # der künftige und der heutige Name des Repositorys
ZIEL="${XDG_DATA_HOME:-$HOME/.local/share}/systempflege/quelle"
[ -d "$HOME/Projekte/Wichtel/.git" ] && ZIEL="$HOME/Projekte/Wichtel"      # wer es dort schon hat, behält es dort

haupt() { # als Funktion, damit nichts halb Geladenes ausgeführt wird, falls die Verbindung abbricht
  local n repo=""
  [ "$(id -u)" -ne 0 ] || { echo "Bitte ohne sudo starten. Das Skript fragt selbst nach dem Passwort."; return 1; }
  grep -qi ubuntu /etc/os-release || { echo "Wichtel ist für Ubuntu gedacht."; return 1; }

  if ! command -v git >/dev/null; then
    echo "▶ git wird installiert, dafür braucht es einmal dein Passwort:"
    sudo apt-get update -qq || true      # läuft vielleicht gerade schon im Hintergrund
    sudo apt-get install -y -qq -o DPkg::Lock::Timeout=600 git || { echo "git ließ sich nicht installieren."; return 1; }
  fi
  for n in "${NAMEN[@]}"; do
    GIT_TERMINAL_PROMPT=0 git ls-remote -q "$KONTO/$n.git" HEAD >/dev/null 2>&1 && { repo="$KONTO/$n.git"; break; }
  done
  [ -n "$repo" ] || { echo "GitHub ist gerade nicht erreichbar. Bitte später noch einmal versuchen."; return 1; }

  if [ -d "$ZIEL/.git" ]; then
    echo "▶ Wichtel wird aktualisiert …"
    git -C "$ZIEL" remote set-url origin "$repo"
    git -C "$ZIEL" pull --ff-only -q || { echo "Aktualisieren fehlgeschlagen. Wurde in $ZIEL etwas geändert?"; return 1; }
  else
    echo "▶ Wichtel wird geholt …"
    mkdir -p "$(dirname "$ZIEL")"
    git clone -q "$repo" "$ZIEL" || { echo "Herunterladen fehlgeschlagen."; return 1; }
  fi
  git -C "$ZIEL" config core.hooksPath .githooks      # prüft vor jedem eigenen Commit, dass nichts Privates hineingerät
  exec bash "$ZIEL/einrichten.sh" "$@"
}
haupt "$@"
