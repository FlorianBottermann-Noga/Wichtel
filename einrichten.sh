#!/usr/bin/env bash
# Systempflege – Einrichtung für jeden eigenen Linux-Rechner mit Ubuntu 24.04 oder neuer
# Ausführen:  bash <ordner>/einrichten.sh   (Ordner beliebig, z. B. ~/Projekte/systempflege)
# Fragt einmal nach dem sudo-Passwort. Prüft vorher, was schon da ist – ein erneuter Lauf schadet nicht.
set -u
HIER="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Protokoll und Diagnose enthalten Rechner- und Benutzernamen – sie bleiben im privaten Ordner, nie im Repository
BERICHTE="$HOME/.local/state/systempflege"; mkdir -p "$BERICHTE"; chmod 700 "$BERICHTE"
rm -f "$HIER"/einrichtung.log "$HIER"/diagnose*.txt
exec > >(tee "$BERICHTE/einrichtung.log") 2>&1
[ "$(id -u)" -ne 0 ] || { echo "Bitte ohne sudo starten: bash $0"; exit 1; }
grep -qi ubuntu /etc/os-release || { echo "Diese Fassung ist für Ubuntu gedacht."; exit 1; }

echo "=== Systempflege – Einrichtung $(date '+%F %T') ==="
echo "▶ Systemprüfung (vorher)"
bash "$HIER/diagnose.sh" "$BERICHTE/diagnose-vorher.txt" && echo "  ✓ $BERICHTE/diagnose-vorher.txt"

# Ubuntu Pro ist für private Nutzung kostenlos (bis 5 Rechner) und verlängert Sicherheitsupdates auf alle
# Universe-Pakete. Verbunden wird am Ende über einen Kurzcode im Browser – es gibt keinen Token, der irgendwo landen könnte.
PRO=nein
if command -v pro >/dev/null && ! pro status --format json 2>/dev/null | grep '"attached": *true' >/dev/null; then
  echo; read -r -p "Ubuntu Pro am Ende verbinden (privat kostenlos, längere Sicherheitsupdates)? [j/N] " a </dev/tty
  case "$a" in j|J) PRO=ja ;; esac
fi

echo; echo "Jetzt einmal das sudo-Passwort eingeben:"
if ! sudo bash "$HIER/lib/root-einrichtung.sh" "$USER" "$HIER" "${XDG_CURRENT_DESKTOP:-}"; then
  echo; echo "Einrichtung abgebrochen – Details stehen in $BERICHTE/einrichtung.log"; exit 1
fi

printf '\n▶ Sitzung: Energiemodus „%s“, nie automatische Sperre\n' "$(cat /var/lib/systempflege/energie-modus 2>/dev/null)"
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
  elif command -v evince >/dev/null; then
    xdg-mime default org.gnome.Evince.desktop application/pdf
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

printf '\n▶ Google Drive im Dateimanager\n'
if [ -x /usr/libexec/gvfsd-google ] && command -v gnome-control-center >/dev/null; then
  if grep -qs '^Provider=google' "$HOME/.config/goa-1.0/accounts.conf"; then
    echo "  ✓ Google-Konto ist verbunden – Drive steht links im Dateimanager."
  else
    echo "  → Einmal selbst anmelden: Einstellungen → Online-Konten → Google, Schalter „Dateien“ an. Danach steht Drive links im Dateimanager."
    if [ ! -f "$BERICHTE/online-konten-gezeigt" ]; then
      touch "$BERICHTE/online-konten-gezeigt"
      (setsid gnome-control-center online-accounts >/dev/null 2>&1 &)
    fi
  fi
else
  echo "  – Diese Ubuntu-Version zeigt Drive nicht im Dateimanager; Drive läuft als eigenes Fenster."
fi

systemctl --user daemon-reload
systemctl --user enable --now systempflege-benutzer.timer >/dev/null 2>&1 && echo "  ✓ Sitzungsteil (Einstellungen sichern, Flatpak) aktiv."

NAME=$(cat /usr/local/share/systempflege/programmname)
printf '\n▶ %s: Symbol in der Leiste\n' "$NAME"
(setsid systempflege-app --symbol >/dev/null 2>&1 &)
# Ubuntus Leiste einmalig nach unten setzen; wer sie im Fenster wieder nach oben schaltet, behält das
if [[ "${XDG_CURRENT_DESKTOP:-}" == *GNOME* ]] && [ ! -f "$BERICHTE/leiste-eingerichtet" ] && command -v gsettings >/dev/null; then
  liste=$(gsettings get org.gnome.shell enabled-extensions | sed 's/^@as //')
  case "$liste" in
    *leiste-unten@systempflege*) ;;
    '[]') gsettings set org.gnome.shell enabled-extensions "['leiste-unten@systempflege']" ;;
    *)    gsettings set org.gnome.shell enabled-extensions "${liste%]}, 'leiste-unten@systempflege']" ;;
  esac && touch "$BERICHTE/leiste-eingerichtet" \
    && echo "  ✓ Leiste mit Uhr und Symbolen steht nach dem nächsten Anmelden unten. Zurück nach oben: in $NAME unter „Allgemein“."
fi
echo "  ✓ X schließt nur das Fenster. Beenden: Rechtsklick auf das Symbol."

printf '\n▶ Datensicherung\n'
systemctl --user enable --now systempflege-sicherung.timer >/dev/null 2>&1
if [ -f "$HOME/.config/systempflege/sicherung.json" ]; then
  systempflege-sicherung --status | sed 's/^/  ✓ /'
else
  echo "  → Es öffnet sich ein Fenster: Google Drive und den zusätzlichen Ordner dort einmal einschalten."
  echo "    Später jederzeit über das Symbol in der Leiste oder im Startmenü unter „$NAME“."
  (setsid systempflege-app --seite sicherung >/dev/null 2>&1 &)
fi

echo; echo "▶ Systemprüfung (nachher)"
bash "$HIER/diagnose.sh" "$BERICHTE/diagnose-nachher.txt" && echo "  ✓ $BERICHTE/diagnose-nachher.txt"
echo; systempflege-status
if ! id -nG | tr ' ' '\n' | grep -qx kvm && getent group kvm | grep -qw "$USER"; then
  echo; echo "Hinweis: Einmal ab- und wieder anmelden, damit die Leiste unten steht und Claude Cowork die Virtualisierung nutzen kann."
fi
if [ "$PRO" = ja ]; then
  printf '\n▶ Ubuntu Pro: den angezeigten Kurzcode auf ubuntu.com/pro/attach eingeben\n'
  sudo pro attach </dev/tty || echo "  ! Nicht verbunden – später jederzeit mit: sudo pro attach"
fi
echo; echo "=== Fertig. Ab jetzt hält sich das System selbst aktuell. Überblick jederzeit: systempflege-status ==="
