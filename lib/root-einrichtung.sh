#!/usr/bin/env bash
# Root-Teil der Einrichtung für Ubuntu 24.04 und neuer. Wird von einrichten.sh per sudo aufgerufen.
# Aufruf: sudo bash root-einrichtung.sh <benutzer> <projektordner> [desktop]
# Prüft jeden Teil vorher und ergänzt nur, was fehlt – ein erneuter Lauf schadet nicht.
set -u
BENUTZER="${1:?Benutzer fehlt}"; HIER="${2:?Ordner fehlt}"; DESKTOP="${3:-}"
export DEBIAN_FRONTEND=noninteractive
export LC_ALL=C.UTF-8      # Programmausgaben werden ausgewertet – auf einem deutschen System wären sie übersetzt
APT=(apt-get -y -q -o DPkg::Lock::Timeout=600 -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold)
schritt() { printf '\n▶ %s\n' "$*"; }
ok()      { printf '  ✓ %s\n' "$*"; }
warn()    { printf '  ! %s\n' "$*"; }
hat()     { dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q 'install ok installed'; }

[ "$(id -u)" -eq 0 ] || { echo "Muss als root laufen."; exit 1; }
. /etc/os-release
case " $ID ${ID_LIKE:-} " in *" ubuntu "*) ;; *) echo "Nur für Ubuntu gedacht ($ID)."; exit 1;; esac
if [ "$ID" = ubuntu ] && dpkg --compare-versions "${VERSION_ID:-0}" lt 24.04; then
  echo "Ubuntu ${VERSION_ID} ist zu alt – gedacht für 24.04 oder neuer."; exit 1
fi
echo "System: ${PRETTY_NAME:-$ID} · Rechner: $(hostname) · Desktop: ${DESKTOP:-unbekannt}"

apt_listen() { # Paketlisten laden; auf einem frischen Ubuntu holt das System sie oft gerade selbst – dann warten
  local i; for i in $(seq 1 40); do "${APT[@]}" update >/dev/null 2>&1 && return 0; sleep 10; [ "$i" -ge 3 ] && ! fuser /var/lib/apt/lists/lock >/dev/null 2>&1 && return 1; done; return 1
}
# Ein frisches Ubuntu bringt curl nicht mit – ohne curl ließen sich die Schlüssel der Hersteller nicht holen
if ! command -v curl >/dev/null || ! command -v gpg >/dev/null; then
  schritt "Grundwerkzeuge"
  apt_listen; "${APT[@]}" install curl gnupg >/dev/null || { echo "curl/gnupg ließen sich nicht installieren – Internetverbindung prüfen."; exit 2; }
  ok "curl und gnupg installiert."
fi

# ================================================================ Bestandsaufnahme
schritt "Bestandsaufnahme"
pakete=(unattended-upgrades clamav clamav-freshclam libnotify-bin curl gnupg ufw)
command -v fwupdmgr >/dev/null || pakete+=(fwupd)
hat power-profiles-daemon || pakete+=(power-profiles-daemon)      # schaltet die drei Energiemodi des Prozessors
[ -n "$(swapon --noheadings 2>/dev/null)" ] || pakete+=(systemd-zram-generator)

FW=""
if ufw status 2>/dev/null | grep -q 'Status: active' || systemctl is-active -q firewalld 2>/dev/null; then
  ok "Firewall läuft bereits."
else
  FW=neu
  # Lauschende, nach außen offene Ports merken, damit nichts kaputtgeht
  mapfile -t OFFENE_PORTS < <(ss -tulnH 2>/dev/null | awk '{
      split($5,a,":"); port=a[length(a)]; addr=substr($5,1,length($5)-length(port)-1);
      if (addr !~ /^(127\.|\[::1\]|::1|\[::ffff:127)/ && port ~ /^[0-9]+$/ && ($1=="tcp" || port+0 < 1024 || port==51820)) print port "/" $1 }' | sort -u)
fi

# PDF-Programm (Dokumentleser): nur ergänzen, was fehlt
doc_fehlt=()
leser_da=""
for l in okular evince papers atril xreader qpdfview zathura; do hat "$l" && { leser_da=$l; break; }; done
if [[ "$DESKTOP" == *KDE* ]] && ! hat okular; then doc_fehlt+=(okular)
elif [ -z "$leser_da" ]; then doc_fehlt+=(evince); fi
# LibreOffice nur als unsichtbarer Umwandler – eine volle Version wird genutzt, falls schon da
command -v soffice >/dev/null || doc_fehlt+=(libreoffice-writer-nogui libreoffice-calc-nogui libreoffice-impress-nogui)
for p in fonts-liberation fonts-crosextra-carlito fonts-crosextra-caladea; do hat "$p" || doc_fehlt+=("$p"); done
if [ ${#doc_fehlt[@]} -eq 0 ]; then
  ok "PDF-Programm: Leser (${leser_da:-okular}), LibreOffice-Umwandler und Schriften schon installiert – alles okay."
else
  ok "PDF-Programm: wird ergänzt um ${doc_fehlt[*]}"; pakete+=("${doc_fehlt[@]}")
fi

# Datensicherung: Déjà Dup (Google Drive) und rsync (Zusatzordner), Fenster mit GTK – alles aus Ubuntus Quellen
sich_fehlt=()
for p in deja-dup python3-pydrive2 rsync python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 xdg-user-dirs; do hat "$p" || sich_fehlt+=("$p"); done
if [ ${#sich_fehlt[@]} -eq 0 ]; then ok "Datensicherung: alle Bausteine schon installiert – alles okay."
else ok "Datensicherung: wird ergänzt um ${sich_fehlt[*]}"; pakete+=("${sich_fehlt[@]}"); fi

# Claude Desktop: offizielle apt-Quelle von Anthropic
CLAUDE_FPR=31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE
CLAUDE_KEY=/usr/share/keyrings/claude-desktop-archive-keyring.asc
CLAUDE_OK=ja
if [ ! -s /etc/apt/sources.list.d/claude-desktop.list ] || [ ! -s "$CLAUDE_KEY" ]; then
  tmpkey=$(mktemp)
  if curl -fsSLo "$tmpkey" https://downloads.claude.ai/claude-desktop/key.asc \
     && gpg --show-keys --with-colons "$tmpkey" 2>/dev/null | awk -F: '$1=="fpr"{print $10}' | grep -qx "$CLAUDE_FPR"; then
    install -Dm644 "$tmpkey" "$CLAUDE_KEY"
    echo "deb [arch=amd64,arm64 signed-by=$CLAUDE_KEY] https://downloads.claude.ai/claude-desktop/apt/stable stable main" \
      > /etc/apt/sources.list.d/claude-desktop.list
    ok "Anthropic-Paketquelle eingerichtet (Schlüssel geprüft: $CLAUDE_FPR)."
  else
    warn "Anthropic-Schlüssel nicht abrufbar oder falsch – Claude Desktop wird diesmal ausgelassen."
    CLAUDE_OK=nein
  fi
  rm -f "$tmpkey"
fi
if hat claude-desktop; then
  ok "Claude Desktop ist installiert – Updates kommen über die offizielle Anthropic-Quelle."
elif [ "$CLAUDE_OK" = ja ]; then
  pakete+=(claude-desktop)
fi

# Google Chrome: offizielle Google-Quelle – Unterbau für die Web-Apps (Muse, Gemini, Drive, WhatsApp)
# Datei- und Schlüsselnamen sind dieselben, die das Chrome-Paket selbst anlegt und danach pflegt.
WEB_APPS=$(. /etc/systempflege.conf 2>/dev/null; echo "${WEB_APPS:-ja}")
CHROME_FPR=EB4C1BFD4F042F6DDDCCEC917721F63BD38B4796
CHROME_KEY=/usr/share/keyrings/google-chrome.gpg
if [ "$WEB_APPS" = ja ] && ! hat google-chrome-stable; then
  tmpkey=$(mktemp)
  if curl -fsSLo "$tmpkey" https://dl.google.com/linux/linux_signing_key.pub \
     && gpg --show-keys --with-colons "$tmpkey" 2>/dev/null | awk -F: '$1=="fpr"{print $10}' | grep -x "$CHROME_FPR" >/dev/null; then
    gpg --dearmor < "$tmpkey" > "$tmpkey.gpg" 2>/dev/null && install -Dm644 "$tmpkey.gpg" "$CHROME_KEY"
    printf 'Types: deb\nURIs: https://dl.google.com/linux/chrome-stable/deb/\nSuites: stable\nComponents: main\nArchitectures: %s\nSigned-By: %s\n' \
      "$(dpkg --print-architecture)" "$CHROME_KEY" > /etc/apt/sources.list.d/google-chrome.sources
    pakete+=(google-chrome-stable)
    ok "Google-Paketquelle eingerichtet (Schlüssel geprüft: $CHROME_FPR)."
  else
    warn "Google-Schlüssel nicht abrufbar oder falsch – Chrome und die Web-Apps werden diesmal ausgelassen."
  fi
  rm -f "$tmpkey" "$tmpkey.gpg"
fi

# ================================================================ Vollupdate + Pakete
schritt "Systemupdate und benötigte Pakete"
dpkg --configure -a >/dev/null 2>&1
apt_listen || warn "Paketlisten nicht vollständig aktualisiert."
"${APT[@]}" full-upgrade || { echo "Systemupdate fehlgeschlagen – Einrichtung abgebrochen."; exit 2; }
if ! "${APT[@]}" install "${pakete[@]}"; then
  echo "Paketinstallation fehlgeschlagen – Einrichtung abgebrochen, nichts weiter verändert."; exit 2
fi
ok "System aktuell, Pakete vorhanden: ${pakete[*]}"

# NVIDIA-Grafik ohne Treiber? Ubuntus empfohlenen Treiber einspielen
if lspci 2>/dev/null | grep -qiE '(vga|3d).*nvidia' && ! lsmod | grep -q '^nvidia '; then
  command -v ubuntu-drivers >/dev/null || "${APT[@]}" install ubuntu-drivers-common >/dev/null
  ubuntu-drivers install >/dev/null 2>&1 && ok "NVIDIA-Treiber installiert (aktiv nach Neustart)."
fi

# Ubuntu Pro (kostenlos für private Nutzung): längere Sicherheitsupdates auch für Universe-Pakete
if command -v pro >/dev/null; then
  pro status --format json 2>/dev/null | grep '"attached": *true' >/dev/null && ok "Ubuntu Pro ist aktiv – erweiterte Sicherheitsupdates (ESM) laufen mit."
  pro config set apt_news=false >/dev/null 2>&1 && ok "Keine Ubuntu-Pro-Werbung mehr in apt."
fi

# ================================================================ Einstellungen + Skripte
schritt "Skripte und Zeitpläne"
[ -f /etc/systempflege.conf ] || printf '# Systempflege – Einstellungen (eigene Änderungen bleiben bei erneuter Einrichtung erhalten)\n' > /etc/systempflege.conf
konf() { # konf <schlüssel> <wert> <kommentar> – nur ergänzen, nie überschreiben
  grep -q "^$1=" /etc/systempflege.conf || printf '# %s\n%s=%s\n' "$3" "$1" "$2" >> /etc/systempflege.conf
}
konf BENUTZER "$BENUTZER" "Benutzer, der Meldungen bekommt"
konf AUTO_NEUSTART nachts "nachts = wenn ein Update es verlangt, automatisch um NEUSTART_UHRZEIT neu starten; nein = nur melden"
konf NEUSTART_UHRZEIT 04:30 "Uhrzeit für den automatischen Neustart"
konf BILDSCHIRM_AUS 10 "Bildschirm nach so vielen Minuten ausschalten (ohne Sperre, Rechner läuft weiter); 0 = nie"
konf AUTO_ANMELDUNG nein "ja = nach dem Hochfahren ohne Passwort angemeldet (praktisch nach nächtlichem Neustart, aber jeder am Gerät ist in deiner Sitzung)"
konf WEB_APPS ja "ja = Google Chrome sowie Meta Muse, Google Gemini, Google Drive und WhatsApp Web als eigene Programme; nein = Einträge entfernen"
konf NETZWERKDRUCKER nein "ja = Drucker im Heimnetz automatisch finden (Avahi bleibt an); nein = abgeschaltet"
konf BLUETOOTH ja "nein = Bluetooth-Dienst abschalten"
konf ZUSATZ_QUELLEN '""' "Weitere fremde Paketquellen (Rechnername), deren Updates automatisch kommen, mehrere mit Leerzeichen; Claude und Chrome sind immer dabei"
. /etc/systempflege.conf

for s in systempflege-update systempflege-virenscan systempflege-energie; do install -Dm755 "$HIER/dateien/$s" "/usr/local/sbin/$s"; done
for s in systempflege-status systempflege-benutzer systempflege-desktop systempflege-autostart systempflege-sicherung systempflege-app; do install -Dm755 "$HIER/dateien/$s" "/usr/local/bin/$s"; done
mkdir -p /var/lib/systempflege

# Dokumentleser-Werkzeug: nur kopieren, wenn es fehlt oder sich geändert hat
doc_neu=""
werkzeug() { # werkzeug <quelle> <ziel> <modus>
  cmp -s "$1" "$2" && return 0
  if [ -e "$2" ]; then doc_neu="${doc_neu:-aktualisiert}"; else doc_neu="installiert"; fi
  install -Dm"$3" "$1" "$2"
}
werkzeug "$HIER/dateien/dokument-als-pdf"                     /usr/local/bin/dokument-als-pdf 755
werkzeug "$HIER/dateien/dokument-als-pdf.desktop"             /usr/local/share/applications/dokument-als-pdf.desktop 644
werkzeug "$HIER/dateien/dienstmenue-dokument-als-pdf.desktop" /usr/local/share/kio/servicemenus/dokument-als-pdf.desktop 755
if [ -n "$doc_neu" ]; then update-desktop-database -q /usr/local/share/applications 2>/dev/null; ok "Werkzeug „Dokument als PDF“ $doc_neu."
else ok "Werkzeug „Dokument als PDF“ ist aktuell – alles okay."; fi

# Fenster und Symbol in der Leiste. Der sichtbare Name steht nur in dateien/programmname.
NAME=$(head -1 "$HIER/dateien/programmname")
install -Dm644 "$HIER/dateien/programmname" /usr/local/share/systempflege/programmname
mkdir -p /usr/local/share/applications /etc/xdg/autostart
sed "s/@NAME@/$NAME/" "$HIER/dateien/de.systempflege.App.desktop"    > /usr/local/share/applications/de.systempflege.App.desktop
sed "s/@NAME@/$NAME/" "$HIER/dateien/de.systempflege.Symbol.desktop" > /etc/xdg/autostart/de.systempflege.Symbol.desktop
install -Dm644 "$HIER/dateien/de.systempflege.App.svg"          /usr/local/share/icons/hicolor/scalable/apps/de.systempflege.App.svg
install -Dm644 "$HIER/dateien/de.systempflege.App-symbolic.svg" /usr/local/share/icons/hicolor/symbolic/apps/de.systempflege.App-symbolic.svg
rm -f /usr/local/share/applications/de.systempflege.Datensicherung.desktop      # Name aus einer früheren Fassung
for f in extension.js metadata.json; do
  install -Dm644 "$HIER/dateien/leiste-unten/$f" "/usr/share/gnome-shell/extensions/leiste-unten@systempflege/$f"
done
# Energiemodus umschalten darf jeder Verwalter dieses Rechners ohne Passwort – aber nur genau diese drei Aufrufe
regel=$(mktemp)
printf '%%sudo ALL=(root) NOPASSWD: /usr/local/sbin/systempflege-energie leistung, /usr/local/sbin/systempflege-energie ausgewogen, /usr/local/sbin/systempflege-energie sparen\n' > "$regel"
if visudo -cqf "$regel"; then install -m440 "$regel" /etc/sudoers.d/systempflege-energie; ok "„$NAME“ installiert: Fenster und Symbol in der Leiste."
else warn "Regel für den Energiemodus fehlerhaft – nicht übernommen."; fi
rm -f "$regel"

# Web-Apps: eigenes Fenster und eigenes Symbol, Inhalt kommt immer aktuell vom Anbieter
WA_ZIEL=/usr/local/share/applications; WA_SYMBOLE=/usr/local/share/systempflege/symbole
if [ "$WEB_APPS" = ja ] && hat google-chrome-stable; then
  mkdir -p "$WA_ZIEL" "$WA_SYMBOLE"; wa_namen=()
  while IFS='|' read -r id x11 name text adresse bild ersatz; do
    case "$id" in ''|'#'*) continue ;; esac
    symbol=$(find "$WA_SYMBOLE" -name "$id.*" -size +0 | head -1)
    if [ -z "$symbol" ]; then
      for b in "$bild" "$ersatz"; do
        [ -n "$b" ] && curl -fsSL -m 30 -A "Mozilla/5.0 (X11; Linux x86_64)" -o "$WA_SYMBOLE/neu" "$b" 2>/dev/null || continue
        case "$(file -b --mime-type "$WA_SYMBOLE/neu")" in
          image/png) endung=png ;; image/svg*) endung=svg ;; image/*icon) endung=ico ;; *) continue ;;
        esac
        symbol="$WA_SYMBOLE/$id.$endung"; mv "$WA_SYMBOLE/neu" "$symbol"; chmod 644 "$symbol"; break
      done
      rm -f "$WA_SYMBOLE/neu"
    fi
    printf '[Desktop Entry]\nType=Application\nName=%s\nComment=%s\nExec=/usr/bin/google-chrome-stable --no-first-run --no-default-browser-check --app=%s\nIcon=%s\nTerminal=false\nCategories=Network;\nStartupWMClass=%s\nX-Systempflege=WebApp\n' \
      "$name" "$text" "$adresse" "${symbol:-google-chrome}" "$x11" > "$WA_ZIEL/$id.desktop"
    wa_namen+=("$name")
  done < "$HIER/dateien/web-apps.liste"
  ok "Web-Apps im Startmenü: $(printf '%s, ' "${wa_namen[@]}" | sed 's/, $//') – Chrome aktualisiert sich mit dem System."
fi
# Einträge entfernen, die nicht mehr gewünscht sind
grep -ls '^X-Systempflege=WebApp' "$WA_ZIEL"/*.desktop 2>/dev/null | while read -r f; do
  id=$(basename "$f" .desktop)
  if [ "$WEB_APPS" != ja ] || ! cut -d'|' -f1 "$HIER/dateien/web-apps.liste" | grep -xF "$id" >/dev/null; then
    rm -f "$f" "$WA_SYMBOLE/$id".*; ok "Web-App entfernt: $id"
  fi
done
update-desktop-database -q "$WA_ZIEL" 2>/dev/null

# Ubuntus unattended-upgrades: alle Ubuntu-Updates + Zusatzquellen; Neustart und Akku-Regel steuert die Systempflege
{
  echo '// Systempflege – wird bei jeder Einrichtung neu geschrieben, Einstellungen in /etc/systempflege.conf'
  echo 'Unattended-Upgrade::Origins-Pattern {'
  echo '  "origin=Ubuntu,archive=${distro_codename}";'
  echo '  "origin=Ubuntu,archive=${distro_codename}-security";'
  echo '  "origin=Ubuntu,archive=${distro_codename}-updates";'
  echo '  "origin=UbuntuESMApps,archive=${distro_codename}-apps-security";'
  echo '  "origin=UbuntuESM,archive=${distro_codename}-infra-security";'
  for q in $(printf '%s\n' downloads.claude.ai dl.google.com ${ZUSATZ_QUELLEN:-} | sort -u); do echo "  \"site=$q\";"; done
  echo '};'
  echo 'Unattended-Upgrade::Remove-Unused-Kernel-Packages "true";'
  echo 'Unattended-Upgrade::Remove-New-Unused-Dependencies "true";'
  echo 'Unattended-Upgrade::Remove-Unused-Dependencies "true";'
  echo 'Unattended-Upgrade::Automatic-Reboot "false";'
  echo 'Unattended-Upgrade::OnlyOnACPower "false";'
  echo 'Unattended-Upgrade::Skip-Updates-On-Metered-Connections "true";'
  echo 'Dpkg::Options { "--force-confdef"; "--force-confold"; };'
} > /etc/apt/apt.conf.d/52systempflege
# Ubuntus eigene Zeitpläne abschalten – die Systempflege ist der einzige Taktgeber (keine doppelten Läufe)
printf 'APT::Periodic::Update-Package-Lists "0";\nAPT::Periodic::Unattended-Upgrade "0";\nAPT::Periodic::Download-Upgradeable-Packages "0";\nAPT::Periodic::AutocleanInterval "0";\n' > /etc/apt/apt.conf.d/21systempflege-zeitplan
systemctl disable --now apt-daily.timer apt-daily-upgrade.timer >/dev/null 2>&1
# needrestart (falls vorhanden): Dienste nach Updates still neu starten statt nachzufragen
if [ -d /etc/needrestart ]; then
  mkdir -p /etc/needrestart/conf.d
  printf "\$nrconf{restart} = 'a';\n\$nrconf{kernelhints} = 0;\n" > /etc/needrestart/conf.d/90-systempflege.conf
fi

cat > /etc/systemd/system/systempflege-update.service <<'EOF'
[Unit]
Description=Systempflege: automatische System-, Snap-, Flatpak- und Sicherheitsupdates
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/bin/systemd-inhibit --what=shutdown:sleep:handle-lid-switch --who=Systempflege --why="Systemupdate läuft" /usr/local/sbin/systempflege-update
Nice=19
IOSchedulingClass=idle
CPUSchedulingPolicy=batch
TimeoutStartSec=3h
EOF
cat > /etc/systemd/system/systempflege-update.timer <<'EOF'
[Unit]
Description=Systempflege: alle 6 Stunden nach Updates sehen

[Timer]
OnBootSec=10min
OnCalendar=*-*-* 00/6:00:00
RandomizedDelaySec=20min
Persistent=true

[Install]
WantedBy=timers.target
EOF
cat > /etc/systemd/system/systempflege-virenscan.service <<'EOF'
[Unit]
Description=Systempflege: wöchentlicher Virenscan (ClamAV)

[Service]
Type=oneshot
ExecStart=/usr/local/sbin/systempflege-virenscan
Nice=19
IOSchedulingClass=idle
CPUSchedulingPolicy=idle
CPUQuota=60%
EOF
cat > /etc/systemd/system/systempflege-virenscan.timer <<'EOF'
[Unit]
Description=Systempflege: Virenscan sonntags nachts

[Timer]
OnCalendar=Sun *-*-* 02:00:00
RandomizedDelaySec=30min
Persistent=true

[Install]
WantedBy=timers.target
EOF
mkdir -p /etc/systemd/user
cat > /etc/systemd/user/systempflege-benutzer.service <<'EOF'
[Unit]
Description=Systempflege: Sitzungseinstellungen sichern, Benutzer-Flatpaks aktualisieren

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-benutzer
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/user/systempflege-benutzer.timer <<'EOF'
[Unit]
Description=Systempflege (Benutzer): zweimal täglich

[Timer]
OnBootSec=5min
OnCalendar=*-*-* 09,21:00:00
RandomizedDelaySec=20min
Persistent=true

[Install]
WantedBy=timers.target
EOF
cat > /etc/systemd/user/systempflege-sicherung.service <<'EOF'
[Unit]
Description=Systempflege: Datensicherung in den Zusatzordner, Überwachung der Drive-Sicherung

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-sicherung --lauf
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/user/systempflege-sicherung.timer <<'EOF'
[Unit]
Description=Systempflege: stündlich nachsehen, ob eine Datensicherung fällig ist

[Timer]
OnStartupSec=10min
OnUnitActiveSec=1h

[Install]
WantedBy=timers.target
EOF
systemctl daemon-reload
systemctl enable systempflege-update.timer systempflege-virenscan.timer >/dev/null 2>&1
systemctl start systempflege-virenscan.timer
systemctl --global enable systempflege-benutzer.timer systempflege-sicherung.timer >/dev/null 2>&1
ok "Updates alle 6 h (statt Ubuntus eigener Zeitpläne), Virenscan sonntags, Sitzungsteil zweimal täglich."

# ================================================================ Claude Desktop: Cowork-Voraussetzungen
if hat claude-desktop; then
  schritt "Claude Desktop"
  ok "Version $(dpkg-query -W -f='${Version}' claude-desktop) – Updates automatisch über die offizielle Anthropic-Quelle."
  if ! id -nG "$BENUTZER" | tr ' ' '\n' | grep -qx kvm; then
    usermod -aG kvm "$BENUTZER" && ok "Benutzer in Gruppe kvm aufgenommen (für Cowork; aktiv nach Ab- und Anmelden)."
  fi
  echo vhost_vsock > /etc/modules-load.d/vhost_vsock.conf
  modprobe vhost_vsock 2>/dev/null && ok "Kernelmodul vhost_vsock für Cowork geladen und dauerhaft eingetragen."
  [ -e /dev/kvm ] || warn "Keine Hardware-Virtualisierung (/dev/kvm) – für Cowork im BIOS/UEFI „Intel VT-x“ bzw. „AMD-V“ einschalten."
fi

# ================================================================ Virenschutz
schritt "Virenschutz (ClamAV)"
systemctl stop clamav-freshclam.service 2>/dev/null
# Kein dauerhaft laufender Scanner installiert (spart rund 1 GB RAM) – also auch nicht vergeblich benachrichtigen
[ -f /etc/clamav/freshclam.conf ] && [ ! -f /etc/clamav/clamd.conf ] && sed -i '/^NotifyClamd/d' /etc/clamav/freshclam.conf
freshclam --quiet >/dev/null 2>&1 && ok "Virendatenbank geladen." || warn "Erster Datenbank-Download hakte – der Dienst holt das nach."
systemctl enable --now clamav-freshclam.service >/dev/null 2>&1 && ok "Virendatenbank aktualisiert sich ab jetzt selbst (mehrmals täglich)."

# ================================================================ Firewall
if [ -n "$FW" ]; then
  schritt "Firewall (ufw)"
  ufw default deny incoming >/dev/null; ufw default allow outgoing >/dev/null
  for p in "${OFFENE_PORTS[@]:-}"; do
    [ -n "$p" ] || continue
    ufw allow "${p%/*}/${p#*/}" >/dev/null && ok "Offen gelassen (wurde schon genutzt): $p"
  done
  ufw --force enable >/dev/null 2>&1
  if ufw status 2>/dev/null | grep 'Status: active' >/dev/null; then ok "ufw aktiv: eingehend gesperrt, ausgehend frei."
  else warn "Die Firewall ließ sich nicht einschalten – prüfen mit: sudo ufw enable"; fi
fi

# ================================================================ Härtung
schritt "Sicherheitseinstellungen"
cat > /etc/sysctl.d/90-systempflege.conf <<'EOF'
# Systempflege – maßvolle Kernel-Härtung (Docker-/VPN-verträglich)
kernel.kptr_restrict = 2
kernel.dmesg_restrict = 1
kernel.unprivileged_bpf_disabled = 1
net.core.bpf_jit_harden = 2
fs.suid_dumpable = 0
net.ipv4.tcp_syncookies = 1
net.ipv4.icmp_echo_ignore_broadcasts = 1
net.ipv4.conf.all.rp_filter = 2
net.ipv4.conf.default.rp_filter = 2
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.default.accept_redirects = 0
net.ipv4.conf.all.secure_redirects = 0
net.ipv4.conf.all.send_redirects = 0
net.ipv4.conf.all.accept_source_route = 0
net.ipv6.conf.all.accept_redirects = 0
net.ipv6.conf.default.accept_redirects = 0
EOF
sysctl --system >/dev/null && ok "Kernel-Härtung aktiv."
if systemctl is-enabled -q ssh.service 2>/dev/null || systemctl is-enabled -q ssh.socket 2>/dev/null; then
  install -Dm644 /dev/stdin /etc/ssh/sshd_config.d/90-systempflege.conf <<<'PermitRootLogin no'
  sshd -t && systemctl reload ssh 2>/dev/null; ok "SSH: kein root-Login."
fi
[ -f /etc/default/apport ] && sed -i 's/^enabled=1/enabled=0/' /etc/default/apport

# ================================================================ Dauerbetrieb, schlank
schritt "Dauerbetrieb und schlanker Lauf"
mkdir -p /etc/systemd/journald.conf.d /etc/systemd/coredump.conf.d
printf '[Journal]\nSystemMaxUse=300M\nMaxRetentionSec=2month\n' > /etc/systemd/journald.conf.d/90-systempflege.conf
printf '[Coredump]\nMaxUse=200M\n' > /etc/systemd/coredump.conf.d/90-systempflege.conf
systemctl restart systemd-journald && journalctl --vacuum-size=300M -q && ok "Protokolle auf 300 MB begrenzt."
systemctl unmask power-profiles-daemon.service >/dev/null 2>&1; systemctl enable --now power-profiles-daemon.service >/dev/null 2>&1
modus=$(cat /var/lib/systempflege/energie-modus 2>/dev/null); modus=${modus:-ausgewogen}
ok "$(/usr/local/sbin/systempflege-energie "$modus") – umschalten im Fenster „$NAME“."
if lsblk -dno ROTA | grep -q '^ *0'; then systemctl enable --now fstrim.timer >/dev/null 2>&1 && ok "SSD-Pflege (fstrim) wöchentlich."; fi

if hat systemd-zram-generator && [ ! -f /etc/systemd/zram-generator.conf ]; then
  printf '[zram0]\nzram-size = min(ram / 2, 8192)\ncompression-algorithm = zstd\n' > /etc/systemd/zram-generator.conf
  printf 'vm.swappiness = 180\nvm.watermark_boost_factor = 0\nvm.watermark_scale_factor = 125\nvm.page-cluster = 0\n' > /etc/sysctl.d/91-zram.conf
  systemctl daemon-reload; systemctl start systemd-zram-setup@zram0.service; sysctl --system >/dev/null
  ok "Komprimierter Arbeitsspeicher-Puffer (zram) aktiv."
fi

akkus=(); for b in /sys/class/power_supply/BAT*; do [ -w "$b/charge_control_end_threshold" ] && akkus+=("$b"); done
if [ ${#akkus[@]} -gt 0 ]; then
  cmd=""
  for b in "${akkus[@]}"; do
    cmd+="echo 80 > $b/charge_control_end_threshold 2>/dev/null; [ -w $b/charge_control_start_threshold ] && echo 75 > $b/charge_control_start_threshold; echo 80 > $b/charge_control_end_threshold; "
  done
  cat > /etc/systemd/system/systempflege-akkuschutz.service <<UNIT
[Unit]
Description=Systempflege: Akkus im Dauerbetrieb nur bis 80 % laden
After=multi-user.target

[Service]
Type=oneshot
ExecStart=/bin/sh -c '${cmd}true'

[Install]
WantedBy=multi-user.target
UNIT
  systemctl daemon-reload; systemctl enable systempflege-akkuschutz.service >/dev/null 2>&1
  systemctl restart systempflege-akkuschutz.service && ok "Akkuschutz für ${#akkus[@]} Akku(s): laden nur bis 80 %."
fi

# Automatische Anmeldung (nur wenn in /etc/systempflege.conf AUTO_ANMELDUNG=ja)
if [ "${AUTO_ANMELDUNG:-nein}" = ja ]; then
  if [ -f /etc/gdm3/custom.conf ]; then
    sed -i '/^#*[[:space:]]*AutomaticLoginEnable[[:space:]]*=/d;/^#*[[:space:]]*AutomaticLogin[[:space:]]*=/d' /etc/gdm3/custom.conf
    sed -i "/^\[daemon\]/a AutomaticLoginEnable=true\nAutomaticLogin=$BENUTZER" /etc/gdm3/custom.conf
    ok "Automatische Anmeldung für $BENUTZER (GDM)."
  elif command -v sddm >/dev/null; then
    mkdir -p /etc/sddm.conf.d; printf '[Autologin]\nUser=%s\n' "$BENUTZER" > /etc/sddm.conf.d/90-systempflege.conf
    ok "Automatische Anmeldung für $BENUTZER (SDDM)."
  fi
fi

# ================================================================ Autostarts verschlanken
schritt "Nicht nötige Autostarts abschalten (System)"
dienst_aus() { # dienst_aus <unit> <beschreibung>
  systemctl cat "$1" &>/dev/null || return 0
  case "$(systemctl is-enabled "$1" 2>/dev/null)" in enabled*) ;; *) return 0 ;; esac
  systemctl disable --now "$1" >/dev/null 2>&1 && ok "aus: $2"
}
paket_weg() { # paket_weg <paket> <beschreibung> – nur entfernen, wenn dabei nichts anderes mitgeht
  hat "$1" || return 0
  if [ "$("${APT[@]}" -s purge "$1" 2>/dev/null | grep -cE '^(Purg|Remv) ')" -eq 1 ] && "${APT[@]}" purge "$1" >/dev/null 2>&1; then
    ok "entfernt: $2"; return 0
  fi
  return 1
}
maskieren() { # maskieren <unit> <beschreibung>
  systemctl cat "$1" &>/dev/null || return 0
  systemctl is-enabled "$1" 2>/dev/null | grep -q masked && return 0
  systemctl disable --now "$1" >/dev/null 2>&1; systemctl mask "$1" >/dev/null 2>&1 && ok "aus: $2"
}
dienst_aus NetworkManager-wait-online.service "Warten aufs Netz beim Hochfahren (schnellerer Start)"
dienst_aus man-db.timer                       "tägliche Neuindizierung der Handbuchseiten"
dienst_aus motd-news.timer                    "Ubuntu-Werbenachrichten im Terminal"
dienst_aus update-notifier-download.timer     "Update-Hinweis-Downloads (Updates laufen automatisch)"
dienst_aus update-notifier-motd.timer         "Update-Hinweise im Terminal"
dienst_aus gnome-remote-desktop.service       "Fernzugriff auf den Desktop"
dienst_aus cups-browsed.service               "automatische Suche nach Netzwerkdruckern"
compgen -G '/sys/class/net/ww*' >/dev/null || dienst_aus ModemManager.service "Mobilfunkmodem-Dienst (kein Modem im Gerät)"
dienst_aus rsyslog.service                    "doppeltes Protokoll neben dem Journal"
dienst_aus sysstat-collect.timer              "Leistungsmessung alle 10 Minuten (sysstat)"
dienst_aus sysstat-summary.timer              "Tagesauswertung der Leistungsmessung"
if systemctl is-enabled -q cups.service 2>/dev/null; then
  systemctl disable --now cups.service >/dev/null 2>&1; systemctl enable --now cups.socket >/dev/null 2>&1
  ok "Druckdienst startet nur noch, wenn gedruckt wird."
fi
[ "${BLUETOOTH:-ja}" = ja ] || dienst_aus bluetooth.service "Bluetooth"
if [ "${NETZWERKDRUCKER:-nein}" = ja ]; then
  systemctl unmask avahi-daemon.service avahi-daemon.socket >/dev/null 2>&1
  systemctl enable --now avahi-daemon.socket avahi-daemon.service >/dev/null 2>&1 && ok "Drucker im Heimnetz werden gefunden (Avahi an)."
else
  maskieren avahi-daemon.socket  "Avahi-Anfragen"
  maskieren avahi-daemon.service "Avahi (Geräte-Erkennung im Netz per mDNS)"
fi
for t in "apport:Absturzberichte (apport)" "whoopsie:Absturzbericht-Versand an Ubuntu" "kerneloops:Kernelfehler-Versand" \
         "popularity-contest:Nutzungsstatistik" "ubuntu-report:Ubuntu-Systembericht"; do
  paket_weg "${t%%:*}" "${t#*:}" || dienst_aus "${t%%:*}.service" "${t#*:}"
done
paket_weg plocate "tägliche Dateisuche-Indizierung (plocate)" || dienst_aus plocate-updatedb.timer "plocate-Index"
"${APT[@]}" autoremove --purge >/dev/null 2>&1 && ok "Nicht mehr benötigte Pakete entfernt."

# ================================================================ Start
systemctl start systempflege-update.timer
ok "Systempflege läuft."
