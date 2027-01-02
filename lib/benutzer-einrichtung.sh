#!/usr/bin/env bash
# Der Teil der Einrichtung, der im Benutzerkonto läuft, ohne root. Aufgerufen von einrichten.sh und nach einem Update aus dem
# Fenster von systempflege-benutzer, dann liegt er neben texte.sh in /usr/local/share/systempflege. Ein erneuter Lauf schadet nicht.
# Aufruf: benutzer-einrichtung.sh [ja|nein]      Ubuntus Leiste nach unten oder zurück nach oben, ohne Angabe bleibt sie, wo sie ist
set -u
LEISTE="${1:-}"; BERICHTE="${XDG_STATE_HOME:-$HOME/.local/state}/systempflege"; mkdir -p "$BERICHTE"
hier=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
if [ -f "$hier/texte.sh" ]; then . "$hier/texte.sh"; else . "$hier/../dateien/texte.sh"; fi

schritt "Deine Programme"
systempflege-programme --einrichten

schritt "Energiemodus"
/usr/local/bin/systempflege-desktop && ok "Für diese Oberfläche eingestellt (%s)." "${XDG_CURRENT_DESKTOP:-?}"

schritt "Was mit der Anmeldung startet"
if grep -qx 'SCHLANK=nein' /etc/systempflege.conf; then systempflege-autostart --zurueck; else systempflege-autostart; fi

systemctl --user daemon-reload
systemctl --user enable --now systempflege-benutzer.timer >/dev/null 2>&1 && ok "Die Pflege im Benutzerkonto läuft."

schritt "Wichtel in der Leiste"
pkill -u "$(id -u)" -f 'systempflege-app --symbol' && sleep 1      # läuft es schon, dann in der neuen Fassung weiter
grep -qs '^Hidden=true' "$HOME/.config/autostart/de.systempflege.Symbol.desktop" || (setsid systempflege-app --symbol >/dev/null 2>&1 &)
# Ubuntus Leiste nach unten oder zurück nach oben, je nach Auswahl. Ohne Auswahl bleibt sie, wo sie ist
if [ -n "$LEISTE" ] && [[ "${XDG_CURRENT_DESKTOP:-}" == *GNOME* ]] && command -v gsettings >/dev/null; then
  liste=$(gsettings get org.gnome.shell enabled-extensions | sed "s/^@as //; s/'leiste-unten@systempflege'\(, \)\?//; s/, \]$/]/")
  if [ "$LEISTE" = ja ]; then
    if [ "$liste" = '[]' ]; then liste="['leiste-unten@systempflege']"; else liste="${liste%]}, 'leiste-unten@systempflege']"; fi
    ok "Leiste mit Uhr und Symbolen steht nach dem nächsten Anmelden unten."
  fi
  gsettings set org.gnome.shell enabled-extensions "$liste"
fi
# Tastenkürzel Super + W einmalig anlegen, wenn es noch frei ist. Wer es löscht oder ändert, behält das
if [[ "${XDG_CURRENT_DESKTOP:-}" == *GNOME* ]] && [ ! -f "$BERICHTE/kuerzel-eingerichtet" ] && command -v gsettings >/dev/null; then
  s=org.gnome.settings-daemon.plugins.media-keys; pfad=/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/wichtel/
  liste=$(gsettings get $s custom-keybindings 2>/dev/null | sed 's/^@as //')
  if [ -n "$liste" ] && ! gsettings list-recursively | grep -iF "'<Super>w'" >/dev/null; then
    gsettings set "$s.custom-keybinding:$pfad" name "$(t "Wichtel fragen")"
    gsettings set "$s.custom-keybinding:$pfad" command "systempflege-app --frag"
    gsettings set "$s.custom-keybinding:$pfad" binding "<Super>w"
    case "$liste" in *"$pfad"*) ;; '[]') gsettings set $s custom-keybindings "['$pfad']" ;; *) gsettings set $s custom-keybindings "${liste%]}, '$pfad']" ;; esac
    ok "Super + W öffnet die Eingabezeile."
  fi
  touch "$BERICHTE/kuerzel-eingerichtet"
fi
ok "X schließt nur das Fenster. Beenden: Rechtsklick auf das Symbol."

schritt "Datensicherung"
systempflege-sicherung --uebernehmen
systemctl --user enable --now systempflege-sicherung.timer >/dev/null 2>&1
systempflege-sicherung --status | sed 's/^/  ✓ /'
