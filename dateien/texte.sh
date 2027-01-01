# shellcheck shell=bash disable=SC2059
# texte.sh – Texte der Bash-Skripte in der Sprache des Benutzers. Wird mit „.“ eingelesen, nie allein gestartet.
#
# Im Skript steht immer der deutsche Text, die Übersetzung kommt aus sprachen/*.po. Werte stehen als %s im Text und dahinter:
#   ok "Ubuntu %s ist da." "$neu"          mit Werten wird % zu %%, ohne Werte bleibt es %
declare -A T=()
TEXTE_ORDNER=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
texte_laden() { # texte_laden [benutzer] – root nennt den Benutzer, wenn /etc/systempflege.conf ihn noch nicht kennt
  local vorher nachher; T=()
  while IFS= read -r -d '' vorher && IFS= read -r -d '' nachher; do T["$vorher"]=$nachher; done < <(python3 -B "$TEXTE_ORDNER/sprache.py" --tabelle "$@" 2>/dev/null)
}
t() { local form="${T["$1"]:-$1}"; shift; if [ $# -gt 0 ]; then printf -- "$form" "$@"; else printf '%s' "$form"; fi; }
ok()      { printf '  ✓ %s\n' "$(t "$@")"; }
warn()    { printf '  ! %s\n' "$(t "$@")"; }
sag()     { printf '%s\n' "$(t "$@")"; }
tut()     { printf '  … %s\n' "$(t "$@")"; }        # was gerade geschieht und länger dauern kann. Steht im Fenster unter dem Balken
schritt() { printf '\n▶ %s\n' "$(t "$@")"; }      # das Zeichen liest die Fortschrittsanzeige im Fenster mit
texte_laden "${BENUTZER:-}"
warte_auf_ubuntu() { # warte_auf_ubuntu [sudo] – ein frisches Ubuntu holt oft gerade selbst Updates. Ohne Meldung sähe das Warten nach Stillstand aus
  local i; for i in $(seq 1 400); do
    "$@" timeout 10 fuser /var/lib/dpkg/lock-frontend /var/lib/apt/lists/lock </dev/null >/dev/null 2>&1 || return 0
    [ "$i" -ne 1 ] || { printf '  '; sag "Ubuntu lädt gerade selbst Updates. Ich warte, bis das fertig ist. Das kann einige Minuten dauern …"; }
    sleep 3
  done
}
