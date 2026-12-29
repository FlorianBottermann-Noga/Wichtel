#!/usr/bin/env bash
# Systempflege – Florians Einrichtung für jeden eigenen Linux-Rechner mit Ubuntu 24.04 oder neuer
# Ausführen:  bash <ordner>/einrichten.sh   (Ordner beliebig, z. B. ~/Projekte/systempflege)
# Fragt einmal nach dem sudo-Passwort. Prüft vorher, was schon da ist – ein erneuter Lauf schadet nicht.
set -u
HIER="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec > >(tee "$HIER/einrichtung.log") 2>&1
[ "$(id -u)" -ne 0 ] || { echo "Bitte ohne sudo starten: bash $0"; exit 1; }
grep -qi ubuntu /etc/os-release || { echo "Diese Fassung ist für Ubuntu gedacht."; exit 1; }

echo "=== Systempflege – Einrichtung $(date '+%F %T') ==="
echo "▶ Systemprüfung (vorher)"
bash "$HIER/diagnose.sh" "$HIER/diagnose-vorher.txt" && echo "  ✓ diagnose-vorher.txt"

# Ubuntu Pro ist für private Nutzung kostenlos (bis 5 Rechner) und verlängert Sicherheitsupdates
# auf alle Universe-Pakete. Token: https://ubuntu.com/pro/dashboard – wird nirgends gespeichert.
PRO_TOKEN=""
if command -v pro >/dev/null && ! pro status --format json 2>/dev/null | grep -q '"attached": *true'; then
  echo
  read -r -s -p "Ubuntu-Pro-Token eingeben (kostenlos, ubuntu.com/pro – Enter = überspringen): " PRO_TOKEN </dev/tty; echo
fi

echo; echo "Jetzt einmal das sudo-Passwort eingeben:"
if ! sudo PRO_TOKEN="$PRO_TOKEN" bash "$HIER/lib/root-einrichtung.sh" "$USER" "$HIER" "${XDG_CURRENT_DESKTOP:-}"; then
  echo; echo "Einrichtung abgebrochen – Details stehen in $HIER/einrichtung.log"; exit 1
fi
unset PRO_TOKEN

printf '\n▶ Sitzung: nie Standby, nie Energiesparen, nie automatische Sperre\n'
/usr/local/bin/systempflege-desktop && echo "  ✓ Desktop (${XDG_CURRENT_DESKTOP:-unbekannt}) eingestellt – wird bei jeder Hintergrundpflege erneut gesetzt."

printf '\n▶ Nicht nötige Autostarts abschalten (Sitzung)\n'
/usr/local/bin/systempflege-autostart

printf '\n▶ PDF-Programm\n'
# Rechtsklick-Eintrag im Dateimanager von Ubuntu (Dateien/Nautilus) – immer auf aktuellem Stand halten
if command -v nautilus >/dev/null; then
  install -Dm755 "$HIER/dateien/nautilus-als-pdf-speichern" "$HOME/.local/share/nautilus/scripts/Als PDF speichern"
fi
marke="$HOME/.local/state/systempflege/dokumentleser-eingerichtet"
if [ -f "$marke" ]; then
  echo "  ✓ Standardprogramme schon gesetzt – alles okay (eigene spätere Änderungen bleiben unangetastet)."
else
  for m in application/vnd.openxmlformats-officedocument.wordprocessingml.document \
           application/vnd.openxmlformats-officedocument.wordprocessingml.template \
           application/vnd.ms-word.document.macroEnabled.12 application/msword \
           application/vnd.oasis.opendocument.text application/rtf text/rtf; do
    xdg-mime default dokument-als-pdf.desktop "$m"
  done
  if command -v okular >/dev/null; then
    xdg-mime default org.kde.okular.desktop application/pdf
    kw=$(command -v kwriteconfig6 || command -v kwriteconfig5)
    [ -n "$kw" ] && "$kw" --file okularrc --group General --key ShowWelcomeScreen false
    command -v kbuildsycoca6 >/dev/null && kbuildsycoca6 >/dev/null 2>&1
  fi
  probe=$(mktemp -d)
  printf '{\\rtf1\\ansi Probe \\u228?\\u246?\\u252?\\par}' > "$probe/probe.rtf"
  if dokument-als-pdf --speichern "$probe/probe.rtf" && [ -s "$probe/probe.pdf" ]; then
    mkdir -p "$(dirname "$marke")"; date '+%F %T' > "$marke"
    if command -v nautilus >/dev/null; then hinweis="Rechtsklick → Skripte → „Als PDF speichern“"; else hinweis="Rechtsklick → „Als PDF speichern“"; fi
    echo "  ✓ Doppelklick auf DOCX öffnet als PDF · $hinweis · Probe-Umwandlung erfolgreich"
  else
    echo "  ! Probe-Umwandlung fehlgeschlagen – beim nächsten Lauf wird es erneut versucht."
  fi
  rm -rf "$probe"
fi

systemctl --user daemon-reload
systemctl --user enable --now systempflege-benutzer.timer >/dev/null 2>&1 && echo "  ✓ Sitzungsteil (Einstellungen sichern, Flatpak) aktiv."

echo; echo "▶ Systemprüfung (nachher)"
bash "$HIER/diagnose.sh" "$HIER/diagnose-nachher.txt" && echo "  ✓ diagnose-nachher.txt"
echo; systempflege-status
if ! id -nG | tr ' ' '\n' | grep -qx kvm && getent group kvm | grep -qw "$USER"; then
  echo; echo "Hinweis: Einmal ab- und wieder anmelden, damit Claude Cowork die Virtualisierung nutzen kann."
fi
echo; echo "=== Fertig. Ab jetzt hält sich das System selbst aktuell. Überblick jederzeit: systempflege-status ==="
