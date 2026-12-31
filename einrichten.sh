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
python3 -B "$HIER/dateien/sprache.py" --merken 2>/dev/null      # die Sprache von Ubuntu, wenn keine andere gewählt ist
. "$HIER/dateien/texte.sh"
ende() { local grund; grund=$(t "$@"); echo; echo "=== $(t "Abgebrochen") ==="; echo "$grund"; echo "$grund" > "$ERGEBNIS"; exit 1; }
[ "$(id -u)" -ne 0 ] || ende "Bitte ohne sudo starten: bash %s" "$0"
grep -qi ubuntu /etc/os-release || ende "Diese Fassung ist für Ubuntu gedacht."

echo "=== $(t "Einrichtung von Wichtel") $(date '+%F %T') ==="

# ---------------------------------------------------------------- Erst die Bedingungen: ohne Zustimmung wird nichts eingerichtet
bedingungen="$HIER/hilfe/bedingungen.$(python3 -B "$HIER/dateien/sprache.py").md"
stand=$(sed -n 's/^<!-- stand: \([0-9-]*\) -->$/\1/p' "$HIER/hilfe/bedingungen.de.md")
zugestimmt() { [ -n "$stand" ] && grep -qs "^$stand " "$HOME/.config/systempflege/bedingungen"; }
bildschirm() { [ -n "${WAYLAND_DISPLAY:-}${DISPLAY:-}" ]; }
pkill -u "$(id -u)" -f 'systempflege-app --(einrichtung|bedingungen)' && sleep 0.5      # Fenster von einem abgebrochenen Versuch
gtk_da() { python3 -c 'import gi; gi.require_version("Adw", "1"); from gi.repository import Adw' 2>/dev/null; }
auswahl_kommt() { bildschirm && { [ ! -f "$HOME/.config/systempflege/auswahl.json" ] || [ "${1:-}" = --auswahl ]; }; }      # dort fragt das Fenster selbst danach
if ! zugestimmt && ! auswahl_kommt "$@"; then
  antwort=0
  if bildschirm && gtk_da; then
    echo; sag "Bitte im Fenster den Bedingungen zustimmen."
    python3 -B "$HIER/dateien/systempflege-app" --bedingungen >"$BERICHTE/fenster.log" 2>&1; antwort=$?; texte_laden
    [ "$antwort" -ne 3 ] || ende "Ohne deine Zustimmung geht es nicht. Es wurde nichts verändert."
    zugestimmt || { echo; sag "Das Fenster ließ sich nicht öffnen. Deshalb frage ich hier."; tail -n 3 "$BERICHTE/fenster.log"; }
  fi
  if ! zugestimmt; then
    echo; sed '/^<!--/d' "$bedingungen"; echo
    sag "Der ganze Text der Lizenz steht hier: %s" "$HIER/LICENSE"; echo
    ja=$(t "ja")
    for frage in "$(t "Stimmst du den Nutzungsbedingungen zu, auch dem Haftungsausschluss? Dann bitte „%s“ eintippen:" "$ja")" \
                 "$(t "Akzeptierst du die Lizenzbedingungen, also die GPL 3? Dann bitte „%s“ eintippen:" "$ja")"; do
      printf '%s ' "$frage"; read -r a || a=""; a=${a,,}
      [ "${a//í/i}" = "${ja//í/i}" ] || ende "Ohne deine Zustimmung geht es nicht. Es wurde nichts verändert."
    done
    mkdir -p "$HOME/.config/systempflege"; echo "$stand $(date -Iseconds)" > "$HOME/.config/systempflege/bedingungen"
  fi
  zugestimmt || ende "Ohne deine Zustimmung geht es nicht. Es wurde nichts verändert."
fi

echo; sag "Einmal das sudo-Passwort eingeben, danach läuft alles von allein:"
sudo true || ende "Ohne Passwort geht es nicht."
(while kill -0 $$ 2>/dev/null; do sudo -n true 2>/dev/null; sleep 50; done) >/dev/null 2>&1 &      # hält die Freigabe, bis das Skript fertig ist

# ---------------------------------------------------------------- Auswahl vor dem ersten Lauf
if [ ! -f "$HOME/.config/systempflege/auswahl.json" ] || [ "${1:-}" = --auswahl ]; then
  rm -f "$MASKE"      # sonst bleibt sie liegen, bis ein Lauf gelungen ist: Nach einem Abbruch gelten die Antworten noch
  if ! bildschirm; then
    echo; sag "Kein Bildschirm erreichbar, deshalb ohne Auswahl: Es wird alles eingerichtet. Ändern lässt es sich später im Fenster."
  else
    if ! gtk_da; then
      schritt "Bausteine für das Auswahlfenster"
      warte_auf_ubuntu sudo; sudo apt-get update -qq || true
      warte_auf_ubuntu sudo
      sudo apt-get install -y -qq -o DPkg::Lock::Timeout=600 python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 || ende "Das Auswahlfenster lässt sich nicht öffnen."
    fi
    echo; sag "Bitte im Fenster auswählen, was eingerichtet werden soll."
    mkdir -p "$HOME/.local/share/applications"        # nur fürs Zeichen im Dock, das Fenster löscht den Eintrag wieder
    printf '[Desktop Entry]\nType=Application\nName=Wichtel\nIcon=%s\nExec=true\nNoDisplay=true\n' \
      "$HIER/dateien/symbole/de.systempflege.Zeichen-symbolic.svg" > "$HOME/.local/share/applications/de.systempflege.Einrichtung.desktop"
    setsid python3 "$HIER/dateien/systempflege-app" --einrichtung "$MASKE" "$LOG" $$ >"$BERICHTE/fenster.log" 2>&1 &
    fenster=$!
    while [ ! -f "$MASKE" ] && kill -0 "$fenster" 2>/dev/null; do sleep 0.5; done
    [ -f "$MASKE" ] && zugestimmt || ende "Fenster ohne Speichern geschlossen. Es wurde nichts verändert."
    texte_laden      # im Fenster lässt sich eine andere Sprache wählen
  fi
fi
gewaehlt() { sed -n "s/^$1=//p" "$MASKE" 2>/dev/null; }      # Antworten aus der Maske, leer ohne Maske

schritt "Systemprüfung (vorher)"
bash "$HIER/diagnose.sh" "$BERICHTE/diagnose-vorher.txt" && echo "  ✓ $BERICHTE/diagnose-vorher.txt"

sudo bash "$HIER/lib/root-einrichtung.sh" "$USER" "$HIER" "${XDG_CURRENT_DESKTOP:-}" \
  BAUSTEINE="$(python3 -B "$HIER/dateien/systempflege-programme" --wurzel)" \
  WEG="$(python3 -B "$HIER/dateien/systempflege-programme" --wurzel-weg)" \
  ENERGIE="$(gewaehlt ENERGIE)" UPDATES="$(gewaehlt UPDATES)" NEUSTART="$(gewaehlt NEUSTART)" VIRENSCAN="$(gewaehlt VIRENSCAN)" \
  SPERRE="$(gewaehlt SPERRE)" DRUCKER="$(gewaehlt DRUCKER)" SCHLANK="$(gewaehlt SCHLANK)" \
  || ende "Details stehen in %s" "$LOG"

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
if [ -n "$(gewaehlt LEISTE)" ] && [[ "${XDG_CURRENT_DESKTOP:-}" == *GNOME* ]] && command -v gsettings >/dev/null; then
  liste=$(gsettings get org.gnome.shell enabled-extensions | sed "s/^@as //; s/'leiste-unten@systempflege'\(, \)\?//; s/, \]$/]/")
  if [ "$(gewaehlt LEISTE)" = ja ]; then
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

echo; echo "▷ $(t "Systemprüfung (nachher)")"      # ▷ statt ▶: Ab hier zeigt die Fortschrittsanzeige keine Hinweise mehr an
bash "$HIER/diagnose.sh" "$BERICHTE/diagnose-nachher.txt" && echo "  ✓ $BERICHTE/diagnose-nachher.txt"
echo; systempflege-status

if [ "$(gewaehlt PRO)" = ja ]; then
  schritt "Ubuntu Pro: den angezeigten Kurzcode auf %s eingeben" ubuntu.com/pro/attach      # muss in jeder Sprache mit „Ubuntu Pro“ beginnen
  sudo pro attach || warn "Nicht verbunden. Später jederzeit mit: %s" "sudo pro attach"
fi
rm -f "$MASKE"
echo fertig > "$ERGEBNIS"
echo; echo "=== $(t "Fertig. Ab jetzt hält sich das System selbst aktuell. Überblick jederzeit mit: %s" systempflege-status) ==="
