#!/usr/bin/env bash
# Wichtel – Einrichtung für jeden eigenen Linux-Rechner mit Ubuntu 24.04 oder neuer
#
#   bash einrichten.sh             beim ersten Mal öffnen sich Begrüßung und Auswahl, danach läuft alles von allein
#   bash einrichten.sh --auswahl   die Auswahl noch einmal zeigen
#
# Fragt einmal nach dem sudo-Passwort. Prüft vorher, was schon da ist, ein erneuter Lauf schadet nicht.
set -u
HIER="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Protokoll und Diagnose enthalten Rechner- und Benutzernamen – sie bleiben im privaten Ordner, nie im Repository
BERICHTE="$HOME/.local/state/systempflege"; mkdir -p "$BERICHTE"; chmod 700 "$BERICHTE"
MASKE="$BERICHTE/maske"; LOG="$BERICHTE/einrichtung.log"; ERGEBNIS="$BERICHTE/ergebnis"      # Ergebnis: für die Fortschrittsanzeige
rm -f "$ERGEBNIS"
exec > >(tee "$LOG") 2>&1
ende() { echo; echo "=== Abgebrochen: $1 ==="; echo "$1" > "$ERGEBNIS"; exit 1; }
[ "$(id -u)" -ne 0 ] || ende "Bitte ohne sudo starten: bash $0"
grep -qi ubuntu /etc/os-release || ende "Diese Fassung ist für Ubuntu gedacht."

echo "=== Einrichtung von Wichtel $(date '+%F %T') ==="
echo; echo "Einmal das sudo-Passwort eingeben, danach läuft alles von allein:"
sudo true || ende "Ohne Passwort geht es nicht."
(while kill -0 $$ 2>/dev/null; do sudo -n true 2>/dev/null; sleep 50; done) >/dev/null 2>&1 &      # hält die Freigabe, bis das Skript fertig ist

# ---------------------------------------------------------------- Auswahl vor dem ersten Lauf
if [ ! -f "$HOME/.config/systempflege/auswahl.json" ] || [ "${1:-}" = --auswahl ]; then
  rm -f "$MASKE"      # sonst bleibt sie liegen, bis ein Lauf gelungen ist: Nach einem Abbruch gelten die Antworten noch
  if [ -z "${WAYLAND_DISPLAY:-}${DISPLAY:-}" ]; then
    echo; echo "Kein Bildschirm erreichbar, deshalb ohne Auswahl: Es wird alles eingerichtet. Ändern lässt es sich später im Fenster."
  else
    if ! python3 -c 'import gi; gi.require_version("Adw", "1"); from gi.repository import Adw' 2>/dev/null; then
      echo "▶ Bausteine für das Auswahlfenster"
      sudo apt-get update -qq || true
      sudo apt-get install -y -qq -o DPkg::Lock::Timeout=600 python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 || ende "Das Auswahlfenster lässt sich nicht öffnen."
    fi
    echo; echo "Bitte im Fenster auswählen, was eingerichtet werden soll."
    mkdir -p "$HOME/.local/share/applications"        # nur fürs Zeichen im Dock, das Fenster löscht den Eintrag wieder
    printf '[Desktop Entry]\nType=Application\nName=%s\nIcon=%s\nExec=true\nNoDisplay=true\n' "$(head -1 "$HIER/dateien/programmname")" \
      "$HIER/dateien/symbole/de.systempflege.Zeichen-symbolic.svg" > "$HOME/.local/share/applications/de.systempflege.Einrichtung.desktop"
    setsid python3 "$HIER/dateien/systempflege-app" --einrichtung "$MASKE" "$LOG" $$ >/dev/null 2>&1 &
    fenster=$!
    while [ ! -f "$MASKE" ] && kill -0 "$fenster" 2>/dev/null; do sleep 0.5; done
    [ -f "$MASKE" ] || ende "Fenster ohne Speichern geschlossen. Es wurde nichts verändert."
  fi
fi
gewaehlt() { sed -n "s/^$1=//p" "$MASKE" 2>/dev/null; }      # Antworten aus der Maske, leer ohne Maske

echo; echo "▶ Systemprüfung (vorher)"
bash "$HIER/diagnose.sh" "$BERICHTE/diagnose-vorher.txt" && echo "  ✓ $BERICHTE/diagnose-vorher.txt"

sudo bash "$HIER/lib/root-einrichtung.sh" "$USER" "$HIER" "${XDG_CURRENT_DESKTOP:-}" \
  BAUSTEINE="$(python3 -B "$HIER/dateien/systempflege-programme" --wurzel)" \
  WEG="$(python3 -B "$HIER/dateien/systempflege-programme" --wurzel-weg)" \
  ENERGIE="$(gewaehlt ENERGIE)" UPDATES="$(gewaehlt UPDATES)" NEUSTART="$(gewaehlt NEUSTART)" VIRENSCAN="$(gewaehlt VIRENSCAN)" \
  SPERRE="$(gewaehlt SPERRE)" DRUCKER="$(gewaehlt DRUCKER)" SCHLANK="$(gewaehlt SCHLANK)" \
  || ende "Details stehen in $LOG"

printf '\n▶ Deine Programme\n'
systempflege-programme --einrichten

printf '\n▶ Sitzung: Energiemodus „%s“\n' "$(cat /var/lib/systempflege/energie-modus 2>/dev/null)"
/usr/local/bin/systempflege-desktop && echo "  ✓ Desktop (${XDG_CURRENT_DESKTOP:-unbekannt}) eingestellt."

printf '\n▶ Autostarts der Sitzung\n'
if grep -qx 'SCHLANK=nein' /etc/systempflege.conf; then systempflege-autostart --zurueck; else systempflege-autostart; fi

systemctl --user daemon-reload
systemctl --user enable --now systempflege-benutzer.timer >/dev/null 2>&1 && echo "  ✓ Sitzungsteil (Einstellungen sichern, Flatpak) aktiv."

NAME=$(cat /usr/local/share/systempflege/programmname)
printf '\n▶ %s in der Leiste\n' "$NAME"
pkill -u "$(id -u)" -f 'systempflege-app --symbol' && sleep 1      # läuft es schon, dann in der neuen Fassung weiter
grep -qs '^Hidden=true' "$HOME/.config/autostart/de.systempflege.Symbol.desktop" || (setsid systempflege-app --symbol >/dev/null 2>&1 &)
# Ubuntus Leiste nach unten oder zurück nach oben, je nach Auswahl. Ohne Auswahl bleibt sie, wo sie ist
if [ -n "$(gewaehlt LEISTE)" ] && [[ "${XDG_CURRENT_DESKTOP:-}" == *GNOME* ]] && command -v gsettings >/dev/null; then
  liste=$(gsettings get org.gnome.shell enabled-extensions | sed "s/^@as //; s/'leiste-unten@systempflege'\(, \)\?//; s/, \]$/]/")
  if [ "$(gewaehlt LEISTE)" = ja ]; then
    if [ "$liste" = '[]' ]; then liste="['leiste-unten@systempflege']"; else liste="${liste%]}, 'leiste-unten@systempflege']"; fi
    echo "  ✓ Leiste mit Uhr und Symbolen steht nach dem nächsten Anmelden unten."
  fi
  gsettings set org.gnome.shell enabled-extensions "$liste"
fi
# Tastenkürzel Super + W einmalig anlegen, wenn es noch frei ist. Wer es löscht oder ändert, behält das
if [[ "${XDG_CURRENT_DESKTOP:-}" == *GNOME* ]] && [ ! -f "$BERICHTE/kuerzel-eingerichtet" ] && command -v gsettings >/dev/null; then
  s=org.gnome.settings-daemon.plugins.media-keys; pfad=/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/wichtel/
  liste=$(gsettings get $s custom-keybindings 2>/dev/null | sed 's/^@as //')
  if [ -n "$liste" ] && ! gsettings list-recursively | grep -iF "'<Super>w'" >/dev/null; then
    gsettings set "$s.custom-keybinding:$pfad" name "$NAME fragen"
    gsettings set "$s.custom-keybinding:$pfad" command "systempflege-app --frag"
    gsettings set "$s.custom-keybinding:$pfad" binding "<Super>w"
    case "$liste" in *"$pfad"*) ;; '[]') gsettings set $s custom-keybindings "['$pfad']" ;; *) gsettings set $s custom-keybindings "${liste%]}, '$pfad']" ;; esac
    echo "  ✓ Super + W öffnet die Eingabezeile."
  fi
  touch "$BERICHTE/kuerzel-eingerichtet"
fi
echo "  ✓ X schließt nur das Fenster. Beenden: Rechtsklick auf das Symbol."

printf '\n▶ Datensicherung\n'
systempflege-sicherung --uebernehmen
systemctl --user enable --now systempflege-sicherung.timer >/dev/null 2>&1
systempflege-sicherung --status | sed 's/^/  ✓ /'

echo; echo "▶ Systemprüfung (nachher)"
bash "$HIER/diagnose.sh" "$BERICHTE/diagnose-nachher.txt" && echo "  ✓ $BERICHTE/diagnose-nachher.txt"
echo; systempflege-status

if [ "$(gewaehlt PRO)" = ja ]; then
  printf '\n▶ Ubuntu Pro: den angezeigten Kurzcode auf ubuntu.com/pro/attach eingeben\n'
  sudo pro attach || echo "  ! Nicht verbunden. Später jederzeit mit: sudo pro attach"
fi
rm -f "$MASKE"
echo fertig > "$ERGEBNIS"
echo; echo "=== Fertig. Ab jetzt hält sich das System selbst aktuell. Überblick jederzeit: systempflege-status ==="
