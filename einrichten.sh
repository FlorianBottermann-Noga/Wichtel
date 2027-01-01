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
exec 3>&1 > >(tee "$LOG") 2>&1
python3 -B "$HIER/dateien/sprache.py" --merken 2>/dev/null      # die Sprache von Ubuntu, wenn keine andere gewählt ist
. "$HIER/dateien/texte.sh"
ende() { local grund; grund=$(t "$@"); echo; echo "=== $(t "Abgebrochen") ==="; echo "  ! $grund"; echo "$grund" > "$ERGEBNIS"; exit 1; }
[ "$(id -u)" -ne 0 ] || ende "Bitte ohne sudo starten: bash %s" "$0"
grep -qi ubuntu /etc/os-release || ende "Diese Fassung ist für Ubuntu gedacht."

echo "=== $(t "Einrichtung von Wichtel") $(date '+%F %T') ==="

bildschirm() { [ -n "${WAYLAND_DISPLAY:-}${DISPLAY:-}" ]; }
echo
if bildschirm; then sag "Einmal dein Passwort eingeben. Alles Weitere siehst du danach im Fenster:"
else sag "Einmal das sudo-Passwort eingeben, danach läuft alles von allein:"; fi
sudo true || ende "Ohne Passwort geht es nicht."
(while kill -0 $$ 2>/dev/null; do sudo -n true 2>/dev/null; sleep 50; done) >/dev/null 2>&1 &      # hält die Freigabe, bis das Skript fertig ist

# Ein früherer Versuch kann angehalten liegen geblieben sein und hält dann noch die Paketsperre
for g in $(ps -eo pgid=,stat=,args= | awk '$2 ~ /^T/ && /lib\/root-einrichtung\.sh/ {print $1}' | sort -u); do
  sudo kill -TERM -- "-$g" </dev/null 2>/dev/null; sudo kill -CONT -- "-$g" </dev/null 2>/dev/null; sleep 1
done

# ---------------------------------------------------------------- Das Fenster: Bedingungen, Auswahl vor dem ersten Lauf und Fortschritt
stand=$(sed -n 's/^<!-- stand: \([0-9-]*\) -->$/\1/p' "$HIER/hilfe/bedingungen.de.md")
zugestimmt() { [ -n "$stand" ] && grep -qs "^$stand " "$HOME/.config/systempflege/bedingungen"; }
gtk_da() { python3 -c 'import gi; gi.require_version("Adw", "1"); from gi.repository import Adw' 2>/dev/null; }
neu=""; [ -f "$HOME/.config/systempflege/auswahl.json" ] && [ "${1:-}" != --auswahl ] || neu=ja
[ -z "$neu" ] || rm -f "$MASKE"      # sonst bleibt sie liegen, bis ein Lauf gelungen ist: Nach einem Abbruch gelten die Antworten noch
bereit() { zugestimmt && { [ -z "$neu" ] || [ -f "$MASKE" ]; }; }      # darauf wartet das Skript, vorher wird nichts eingerichtet
fenster=""
if bildschirm; then
  pkill -u "$(id -u)" -f 'systempflege-app --einrichtung' && sleep 0.5      # von einem abgebrochenen Versuch
  if ! gtk_da; then
    schritt "Bausteine für das Fenster"
    warte_auf_ubuntu sudo; sudo apt-get update -q </dev/null || true
    warte_auf_ubuntu sudo
    sudo apt-get install -y -q -o DPkg::Lock::Timeout=600 python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 </dev/null
  fi
  mkdir -p "$HOME/.local/share/applications"        # nur fürs Zeichen im Dock, das Fenster löscht den Eintrag wieder
  printf '[Desktop Entry]\nType=Application\nName=Wichtel\nIcon=%s\nExec=true\nNoDisplay=true\n' \
    "$HIER/dateien/symbole/de.systempflege.Zeichen-symbolic.svg" > "$HOME/.local/share/applications/de.systempflege.Einrichtung.desktop"
  weiter=(); [ -n "$neu" ] || weiter=(weiter)
  setsid python3 "$HIER/dateien/systempflege-app" --einrichtung "$MASKE" "$LOG" $$ "${weiter[@]}" >"$BERICHTE/fenster.log" 2>&1 3>&- &
  fenster=$!
  echo; sag "Alles Weitere siehst du im Fenster von Wichtel. Bitte lass dieses Terminal so lange offen."
  while ! bereit && kill -0 "$fenster" 2>/dev/null; do sleep 0.5; done
  if bereit; then
    texte_laden      # im Fenster lässt sich eine andere Sprache wählen
    # Ab hier stehen die Einzelheiten im Fenster und im Protokoll, im Terminal nur noch die Schritte
    exec > >(tee -p -a "$LOG" | grep --line-buffered -E '^(▶|▷|===|  [✓!] )' >&3) 2>&1
  else
    wait "$fenster"
    [ $? -ne 3 ] || ende "Fenster vorher geschlossen. Es wurde nichts verändert."
    fenster=""; echo; sag "Das Fenster ließ sich nicht öffnen."; tail -n 3 "$BERICHTE/fenster.log"
  fi
fi
if [ -z "$fenster" ]; then
  if ! zugestimmt; then
    echo; sed '/^<!--/d' "$HIER/hilfe/bedingungen.$(python3 -B "$HIER/dateien/sprache.py").md"; echo
    sag "Der ganze Text der Lizenz steht hier: %s" "$HIER/LICENSE"; echo
    ja=$(t "ja")
    for frage in "$(t "Stimmst du den Nutzungsbedingungen zu, auch dem Haftungsausschluss? Dann bitte „%s“ eintippen:" "$ja")" \
                 "$(t "Akzeptierst du die Lizenzbedingungen, also die GPL 3? Dann bitte „%s“ eintippen:" "$ja")"; do
      printf '%s ' "$frage"; read -r a || a=""; a=${a,,}
      [ "${a//í/i}" = "${ja//í/i}" ] || ende "Ohne deine Zustimmung geht es nicht. Es wurde nichts verändert."
    done
    mkdir -p "$HOME/.config/systempflege"; echo "$stand $(date -Iseconds)" > "$HOME/.config/systempflege/bedingungen"
  fi
  [ -z "$neu" ] || { echo; sag "Ohne Fenster gibt es keine Auswahl: Es wird die Vorauswahl eingerichtet. Ändern lässt es sich später im Fenster."; }
fi
exec </dev/null      # ab hier fragt nichts mehr, und sudo-rs hielte sonst apt an, siehe dateien/gemeinsam.sh
gewaehlt() { sed -n "s/^$1=//p" "$MASKE" 2>/dev/null; }      # Antworten aus der Maske, leer ohne Maske

schritt "Systemprüfung (vorher)"
bash "$HIER/diagnose.sh" "$BERICHTE/diagnose-vorher.txt" && echo "  ✓ $BERICHTE/diagnose-vorher.txt"

# Der Rechner schläft dabei nicht ein, auch nicht bei zugeklapptem Deckel. Ohne Anmeldedienst geht es auch so weiter
wach=(systemd-inhibit --what=shutdown:sleep:handle-lid-switch --who=Wichtel --why="$(t "Einrichtung von Wichtel")")
sudo "${wach[@]}" true 2>/dev/null || wach=()
python3 -B "$HIER/dateien/systempflege-programme" --retten
sudo "${wach[@]}" bash "$HIER/lib/root-einrichtung.sh" "$USER" "$HIER" "${XDG_CURRENT_DESKTOP:-}" \
  BAUSTEINE="$(python3 -B "$HIER/dateien/systempflege-programme" --wurzel)" \
  NEU="$(python3 -B "$HIER/dateien/systempflege-programme" --wurzel-neu)" \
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
