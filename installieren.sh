#!/usr/bin/env bash
# Installs Wichtel with one command on Ubuntu 24.04 or newer. The command is in the README.
#
# Holt die aktuelle Fassung (oder bringt sie auf den neuesten Stand) und startet die Einrichtung. Derselbe Befehl
# aktualisiert später auch Wichtel selbst. Was dahinter steht, wird weitergereicht, zum Beispiel --auswahl.
set -u
REPO=https://github.com/FlorianBottermann-Noga/Wichtel.git
ZIEL="${XDG_DATA_HOME:-$HOME/.local/share}/systempflege/quelle"
[ -d "$HOME/Projekte/Wichtel/.git" ] && ZIEL="$HOME/Projekte/Wichtel"      # wer es dort schon hat, behält es dort

# Hier stehen die vier Sprachen gleich dabei, denn dieses Skript läuft allein. Eine frühere Wahl im Fenster geht vor
sprache=$(tail -c4 "${XDG_CONFIG_HOME:-$HOME/.config}/systempflege/sprache" 2>/dev/null | tr -d ' \n'); [ -n "$sprache" ] || sprache="${LC_ALL:-${LC_MESSAGES:-${LANG:-}}}"
case "$sprache" in de*) nr=0 ;; es*) nr=2 ;; fr*) nr=3 ;; *) nr=1 ;; esac
sag() { # sag <deutsch> <englisch> <spanisch> <französisch> [wert]
  local form=("$1" "$2" "$3" "$4"); shift 4; printf -- "${form[$nr]}\n" "$@"
}

warte_auf_ubuntu() { # Ein frisches Ubuntu holt oft gerade selbst Updates. So lange lässt sich nichts installieren, und ohne Meldung sähe es nach Stillstand aus
  local i; for i in $(seq 1 400); do
    sudo timeout 10 fuser /var/lib/dpkg/lock-frontend /var/lib/apt/lists/lock </dev/null >/dev/null 2>&1 || return 0
    [ "$i" -ne 1 ] || sag "  Ubuntu lädt gerade selbst Updates. Ich warte, bis das fertig ist. Das kann einige Minuten dauern …" \
      "  Ubuntu is installing updates itself right now. I am waiting until it is done. This can take a few minutes …" \
      "  Ubuntu está instalando actualizaciones por su cuenta. Espero a que termine. Puede tardar unos minutos …" \
      "  Ubuntu installe ses propres mises à jour en ce moment. J’attends la fin. Cela peut prendre quelques minutes …"
    sleep 3
  done
}

haupt() { # als Funktion, damit nichts halb Geladenes ausgeführt wird, falls die Verbindung abbricht
  [ "$(id -u)" -ne 0 ] || { sag "Bitte ohne sudo starten. Das Skript fragt selbst nach dem Passwort." "Please start without sudo. The script asks for the password itself." \
    "Inícialo sin sudo. El script pide la contraseña por sí mismo." "Lance-le sans sudo. Le script demande lui-même le mot de passe."; return 1; }
  grep -qi ubuntu /etc/os-release || { sag "Wichtel ist für Ubuntu gedacht." "Wichtel is made for Ubuntu." "Wichtel está hecho para Ubuntu." "Wichtel est fait pour Ubuntu."; return 1; }

  if ! command -v git >/dev/null; then
    sag "▶ git wird installiert, dafür braucht es einmal dein Passwort:" "▶ Installing git. This needs your password once:" \
      "▶ Se instala git. Para eso hace falta tu contraseña una vez:" "▶ Installation de git. Ton mot de passe est nécessaire une fois :"
    sudo true || { sag "Ohne Passwort geht es nicht." "It does not work without the password." "Sin la contraseña no es posible." "Sans mot de passe, ce n’est pas possible."; return 1; }
    sag "  Danke. git wird geladen …" "  Thank you. Downloading git …" "  Gracias. Descargando git …" "  Merci. Téléchargement de git …"
    # </dev/null, sonst kann sudo-rs apt anhalten, siehe dateien/gemeinsam.sh. Und hier bleibt alles sichtbar: Hängt die Verbindung zu Ubuntus Servern, sieht man, woran
    warte_auf_ubuntu; sudo apt-get update -o Acquire::http::Timeout=20 -o Acquire::https::Timeout=20 -o Acquire::Retries=1 </dev/null || true
    warte_auf_ubuntu
    sudo apt-get install -y -o DPkg::Lock::Timeout=600 git </dev/null || { sag "git ließ sich nicht installieren." "Could not install git." "No se pudo instalar git." "Impossible d’installer git."; return 1; }
  fi
  GIT_TERMINAL_PROMPT=0 git ls-remote -q --exit-code "$REPO" HEAD >/dev/null 2>&1 || { sag "GitHub ist gerade nicht erreichbar. Bitte später noch einmal versuchen." "GitHub cannot be reached right now. Please try again later." \
    "GitHub no responde en este momento. Inténtalo más tarde." "GitHub est injoignable pour le moment. Réessaie plus tard."; return 1; }

  if [ -d "$ZIEL/.git" ]; then
    sag "▶ Wichtel wird aktualisiert …" "▶ Updating Wichtel …" "▶ Actualizando Wichtel …" "▶ Mise à jour de Wichtel …"
    git -C "$ZIEL" remote set-url origin "$REPO"      # auch wer Wichtel noch aus dem früheren Repository hat, bekommt ihn ab jetzt von hier
    git -C "$ZIEL" pull --ff-only -q || { sag "Aktualisieren fehlgeschlagen. Wurde in %s etwas geändert?" "The update failed. Was something changed in %s?" \
      "La actualización ha fallado. ¿Se ha cambiado algo en %s?" "La mise à jour a échoué. Quelque chose a-t-il été modifié dans %s ?" "$ZIEL"; return 1; }
  else
    sag "▶ Wichtel wird geholt …" "▶ Downloading Wichtel …" "▶ Descargando Wichtel …" "▶ Téléchargement de Wichtel …"
    mkdir -p "$(dirname "$ZIEL")"
    git clone -q "$REPO" "$ZIEL" || { sag "Herunterladen fehlgeschlagen." "The download failed." "La descarga ha fallado." "Le téléchargement a échoué."; return 1; }
  fi
  git -C "$ZIEL" config core.hooksPath .githooks      # prüft vor jedem eigenen Commit, dass nichts Privates hineingerät
  exec bash "$ZIEL/einrichten.sh" "$@"
}
haupt "$@"
