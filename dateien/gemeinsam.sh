# shellcheck shell=bash disable=SC2034,SC1090
# gemeinsam.sh – was mehrere Skripte von Wichtel brauchen. Wird mit „.“ eingelesen, nie allein gestartet.
KONF=/etc/systempflege.conf; STAND=/var/lib/systempflege; GETEILT=/usr/local/share/systempflege
[ -r "$KONF" ] && . "$KONF"
BENUTZER="${BENUTZER:-}"
export DEBIAN_FRONTEND=noninteractive
export LC_ALL=C.UTF-8      # Programmausgaben werden ausgewertet, auf einem deutschen System wären sie übersetzt
APT=(apt-get -y -q -o DPkg::Lock::Timeout=900 -o Acquire::http::Timeout=20 -o Acquire::https::Timeout=20 -o Acquire::Retries=2 -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold)
[ -z "${APT_FORTSCHRITT:-}" ] || APT+=(-o "APT::Status-Fd=$APT_FORTSCHRITT")      # nur während der Einrichtung, siehe root-einrichtung.sh

# Als root nie vom Terminal lesen: Geht die Ausgabe woandershin und die Eingabe hängt am Terminal, hält sudo-rs (ab Ubuntu 25.10) apt nach
# dem letzten Paket an, und es läuft nie weiter. Eingaben braucht hier ohnehin nichts
[ "$(id -u)" -ne 0 ] || exec </dev/null

. "$(dirname "${BASH_SOURCE[0]}")/texte.sh"      # t, ok, warn, sag, schritt
hat() { dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q 'install ok installed'; }      # hat <paket>

strom_ok() { # strom_ok <prozent> – Netzteil dran oder Akkus im Schnitt mindestens so voll
  systemd-ac-power && return 0
  local s=0 n=0 c
  for c in /sys/class/power_supply/BAT*/capacity; do [ -r "$c" ] || continue; s=$((s+$(cat "$c"))); n=$((n+1)); done
  [ "$n" -eq 0 ] || [ $((s/n)) -ge "$1" ]
}
melde() { # melde <normal|critical> <titel> <text> – Meldung auf dem Bildschirm des Benutzers, falls er angemeldet ist
  [ -n "$BENUTZER" ] || return 0
  local uid; uid=$(id -u "$BENUTZER" 2>/dev/null) || return 0
  [ -S "/run/user/$uid/bus" ] || return 0
  runuser -u "$BENUTZER" -- env DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$uid/bus" \
    notify-send -a Wichtel -u "$1" -i de.systempflege.Zeichen-symbolic "$2" "$3" 2>/dev/null || true
}
