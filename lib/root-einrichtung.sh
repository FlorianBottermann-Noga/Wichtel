#!/usr/bin/env bash
# Root-Teil der Einrichtung für Ubuntu 24.04 und neuer. Wird von einrichten.sh per sudo aufgerufen.
# Aufruf: sudo bash root-einrichtung.sh <benutzer> <projektordner> <desktop> [SCHLÜSSEL=Wert …]
#   BAUSTEINE="claude chrome …"  was installiert wird        WEG="claude …"  was entfernt wird (in der Maske bestätigt)
#   ENERGIE=…  UPDATES=ja|nein  NEUSTART=nachts|nein  VIRENSCAN=…   nur direkt nach der Maske, sonst gilt /etc/systempflege.conf
# Prüft jeden Teil vorher und ergänzt nur, was fehlt – ein erneuter Lauf schadet nicht.
set -u
BENUTZER="${1:?Benutzer fehlt}"; HIER="${2:?Ordner fehlt}"; DESKTOP="${3:-}"
BAUSTEINE="claude chrome pdf virenschutz"; WEG=""; ENERGIE=""; UPDATES_NEU=""; NEUSTART=""; VIRENSCAN_NEU=""
for a in "${@:4}"; do case "$a" in
  BAUSTEINE=*) BAUSTEINE="${a#*=}" ;; WEG=*) WEG="${a#*=}" ;; ENERGIE=*) ENERGIE="${a#*=}" ;;
  UPDATES=*) UPDATES_NEU="${a#*=}" ;; NEUSTART=*) NEUSTART="${a#*=}" ;;
  VIRENSCAN=taeglich|VIRENSCAN=woechentlich|VIRENSCAN=monatlich|VIRENSCAN=nie) VIRENSCAN_NEU="${a#*=}" ;; esac; done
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
pakete=(unattended-upgrades libnotify-bin curl gnupg ufw)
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

# Datensicherung: Déjà Dup (Google Drive) und rsync (eigener Ordner), Fenster mit GTK – alles aus Ubuntus Quellen
sich_fehlt=()
for p in deja-dup python3-pydrive2 rsync python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 xdg-user-dirs; do hat "$p" || sich_fehlt+=("$p"); done
if [ ${#sich_fehlt[@]} -eq 0 ]; then ok "Datensicherung: alle Bausteine schon installiert – alles okay."
else ok "Datensicherung: wird ergänzt um ${sich_fehlt[*]}"; pakete+=("${sich_fehlt[@]}"); fi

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
[ -f /etc/systempflege.conf ] || printf '# Wichtel – Einstellungen (eigene Änderungen bleiben bei erneuter Einrichtung erhalten)\n' > /etc/systempflege.conf
konf() { # konf <schlüssel> <wert> <kommentar> – nur ergänzen, nie überschreiben
  grep -q "^$1=" /etc/systempflege.conf || printf '# %s\n%s=%s\n' "$3" "$1" "$2" >> /etc/systempflege.conf
}
konf BENUTZER "$BENUTZER" "Benutzer, der Meldungen bekommt"
konf AUTO_NEUSTART nachts "nachts = wenn ein Update es verlangt, automatisch um NEUSTART_UHRZEIT neu starten; nein = nur melden"
konf NEUSTART_UHRZEIT 04:30 "Uhrzeit für den automatischen Neustart"
konf BILDSCHIRM_AUS 10 "Bildschirm nach so vielen Minuten ausschalten (ohne Sperre, Rechner läuft weiter); 0 = nie"
konf AUTO_ANMELDUNG nein "ja = nach dem Hochfahren ohne Passwort angemeldet (praktisch nach nächtlichem Neustart, aber jeder am Gerät ist in deiner Sitzung)"
konf UPDATES ja "ja = alles automatisch aktualisieren, alle 6 Stunden; nein = nur Ubuntus eigene Sicherheitsupdates"
konf VIRENSCAN woechentlich "taeglich (nachts neue Dateien, einmal pro Woche alles), woechentlich, monatlich oder nie (nur von Hand)"
konf NETZWERKDRUCKER nein "ja = Drucker im Heimnetz automatisch finden (Avahi bleibt an); nein = abgeschaltet"
konf BLUETOOTH ja "nein = Bluetooth-Dienst abschalten"
konf ZUSATZ_QUELLEN '""' "Weitere fremde Paketquellen (Rechnername), deren Updates automatisch kommen, mehrere mit Leerzeichen; Claude und Chrome sind immer dabei"
sed -i '/^WEB_APPS=/d; /^# ja = Google Chrome sowie/d' /etc/systempflege.conf      # seit 1.1 wählt man Programme einzeln aus
[ -z "$VIRENSCAN_NEU" ] || sed -i "s/^VIRENSCAN=.*/VIRENSCAN=$VIRENSCAN_NEU/" /etc/systempflege.conf
. /etc/systempflege.conf

# Hat sich seit der letzten Prüfung etwas eingenistet? Erst melden, denn danach gilt der neue Bestand als bekannt
[ -x /usr/local/bin/systempflege-sicherheit ] && [ -f /var/lib/systempflege/waechter.json ] && /usr/local/bin/systempflege-sicherheit --pruefen
for s in systempflege-update systempflege-virenscan systempflege-energie systempflege-verwalten; do install -Dm755 "$HIER/dateien/$s" "/usr/local/sbin/$s"; done
for s in systempflege-status systempflege-programme systempflege-benutzer systempflege-desktop systempflege-autostart systempflege-sicherung systempflege-sicherheit systempflege-helfer systempflege-belege systempflege-app; do install -Dm755 "$HIER/dateien/$s" "/usr/local/bin/$s"; done
mkdir -p /var/lib/systempflege

# Vorlagen, aus denen einzelne Programme eingerichtet werden
install -Dm644 "$HIER/dateien/programme.json" /usr/local/share/systempflege/programme.json
mkdir -p /usr/local/share/systempflege/pdf
install -m644 "$HIER"/dateien/{dokument-als-pdf,dokument-als-pdf.desktop,dienstmenue-dokument-als-pdf.desktop,nautilus-als-pdf-speichern} /usr/local/share/systempflege/pdf/

# Fenster und Symbol in der Leiste. Der sichtbare Name steht nur in dateien/programmname.
NAME=$(head -1 "$HIER/dateien/programmname")
install -Dm644 "$HIER/dateien/programmname" /usr/local/share/systempflege/programmname
mkdir -p /usr/local/share/applications /etc/xdg/autostart
sed "s/@NAME@/$NAME/" "$HIER/dateien/de.systempflege.App.desktop"    > /usr/local/share/applications/de.systempflege.App.desktop
sed "s/@NAME@/$NAME/" "$HIER/dateien/de.systempflege.Symbol.desktop" > /etc/xdg/autostart/de.systempflege.Symbol.desktop
install -Dm644 "$HIER/dateien/version" /usr/local/share/systempflege/version
SYMBOLE=/usr/local/share/icons/hicolor/symbolic/apps
mkdir -p "$SYMBOLE"; rm -f "$SYMBOLE"/{wichtel-*,de.systempflege.*}-symbolic.svg
install -m644 "$HIER"/dateien/symbole/*-symbolic.svg "$SYMBOLE/"
# Reste früherer Fassungen
rm -f /usr/local/share/applications/de.systempflege.Datensicherung.desktop /usr/local/share/icons/hicolor/scalable/apps/de.systempflege.App.svg
for f in extension.js metadata.json; do
  install -Dm644 "$HIER/dateien/leiste-unten/$f" "/usr/share/gnome-shell/extensions/leiste-unten@systempflege/$f"
done
# Ohne Passwort darf ein Verwalter dieses Rechners nur genau diese Aufrufe: Energiemodus, Dienst der lokalen KI und das Anstoßen einer Prüfung
regel=$(mktemp)
printf '%%sudo ALL=(root) NOPASSWD: /usr/local/sbin/systempflege-energie leistung, /usr/local/sbin/systempflege-energie ausgewogen, /usr/local/sbin/systempflege-energie sparen, /usr/local/sbin/systempflege-verwalten ki an, /usr/local/sbin/systempflege-verwalten ki aus, /usr/local/sbin/systempflege-verwalten ki immer, /usr/local/sbin/systempflege-verwalten ki bedarf, /usr/local/sbin/systempflege-verwalten virenscan jetzt, /usr/local/sbin/systempflege-verwalten sicherheit pruefen\n' > "$regel"
if visudo -cqf "$regel"; then install -m440 "$regel" /etc/sudoers.d/systempflege-energie; ok "„$NAME“ installiert: Fenster und Symbol in der Leiste."
else warn "Regel zum Umschalten ohne Passwort fehlerhaft – nicht übernommen."; fi
rm -f "$regel"
# Programme installieren und entfernen geht im Fenster nur nach Passwortabfrage
sed "s/@NAME@/$NAME/" "$HIER/dateien/de.systempflege.policy" > /usr/share/polkit-1/actions/de.systempflege.policy

# Web-Apps aus Fassung 1.0 galten für alle Benutzer und liefen im Browser-Profil. Jetzt richtet sie systempflege-programme je Benutzer ein.
grep -lsZ '^X-Systempflege=WebApp' /usr/local/share/applications/*.desktop 2>/dev/null | xargs -0r rm -f
rm -rf /usr/local/share/systempflege/symbole
update-desktop-database -q /usr/local/share/applications 2>/dev/null

# needrestart (falls vorhanden): Dienste nach Updates still neu starten statt nachzufragen
if [ -d /etc/needrestart ]; then
  mkdir -p /etc/needrestart/conf.d
  printf "\$nrconf{restart} = 'a';\n\$nrconf{kernelhints} = 0;\n" > /etc/needrestart/conf.d/90-systempflege.conf
fi

cat > /etc/systemd/system/systempflege-update.service <<'EOF'
[Unit]
Description=Wichtel: automatische System-, Snap-, Flatpak- und Sicherheitsupdates
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/bin/systemd-inhibit --what=shutdown:sleep:handle-lid-switch --who=Wichtel --why="Systemupdate läuft" /usr/local/sbin/systempflege-update
Nice=19
IOSchedulingClass=idle
CPUSchedulingPolicy=batch
TimeoutStartSec=3h
EOF
cat > /etc/systemd/system/systempflege-update.timer <<'EOF'
[Unit]
Description=Wichtel: alle 6 Stunden nach Updates sehen

[Timer]
OnBootSec=10min
OnCalendar=*-*-* 00/6:00:00
RandomizedDelaySec=20min
Persistent=true

[Install]
WantedBy=timers.target
EOF
for art in "|nachts, wenn sie fällig ist" "-jetzt|sofort, vom Fenster aus"; do
  cat > "/etc/systemd/system/systempflege-virenscan${art%%|*}.service" <<EOF
[Unit]
Description=Wichtel: Virenprüfung mit ClamAV (${art#*|})

[Service]
Type=oneshot
ExecStart=/usr/local/sbin/systempflege-virenscan$([ -n "${art%%|*}" ] && echo " --jetzt")
Nice=19
IOSchedulingClass=idle
EOF
done
# Jede Nacht nachsehen. Ob wirklich geprüft wird, entscheidet das Skript nach VIRENSCAN in /etc/systempflege.conf
cat > /etc/systemd/system/systempflege-virenscan.timer <<'EOF'
[Unit]
Description=Wichtel: nachts nachsehen, ob eine Virenprüfung fällig ist

[Timer]
OnCalendar=*-*-* 02:00:00
RandomizedDelaySec=30min
Persistent=true

[Install]
WantedBy=timers.target
EOF
cat > /etc/systemd/system/systempflege-sicherheit.service <<'EOF'
[Unit]
Description=Wichtel: tägliche Sicherheitsprüfung und Wächter

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-sicherheit --pruefen
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/system/systempflege-sicherheit.timer <<'EOF'
[Unit]
Description=Wichtel: einmal am Tag und kurz nach dem Hochfahren nachsehen

[Timer]
OnBootSec=3min
OnCalendar=*-*-* 12:00:00
RandomizedDelaySec=10min
Persistent=true

[Install]
WantedBy=timers.target
EOF
mkdir -p /etc/systemd/user
cat > /etc/systemd/user/systempflege-benutzer.service <<'EOF'
[Unit]
Description=Wichtel: Sitzungseinstellungen sichern, Benutzer-Flatpaks aktualisieren

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-benutzer
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/user/systempflege-benutzer.timer <<'EOF'
[Unit]
Description=Wichtel (Benutzer): zweimal täglich

[Timer]
OnBootSec=5min
OnCalendar=*-*-* 09,21:00:00
RandomizedDelaySec=20min
Persistent=true

[Install]
WantedBy=timers.target
EOF
cat > /etc/systemd/user/systempflege-belege.service <<'EOF'
[Unit]
Description=Wichtel: neue Belege mit der lokalen KI lesen und Vorschläge machen

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-belege --nachts
Nice=19
IOSchedulingClass=idle
TimeoutStartSec=4h
EOF
# Wird nur eingeschaltet, wenn das im Fenster unter „Belege“ gewählt ist
cat > /etc/systemd/user/systempflege-belege.timer <<'EOF'
[Unit]
Description=Wichtel: nachts um drei neue Belege lesen

[Timer]
OnCalendar=*-*-* 03:00:00

[Install]
WantedBy=timers.target
EOF
cat > /etc/systemd/user/systempflege-sicherung.service <<'EOF'
[Unit]
Description=Wichtel: Datensicherung in den eigenen Ordner, Überwachung der Drive-Sicherung

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-sicherung --lauf
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/user/systempflege-sicherung.timer <<'EOF'
[Unit]
Description=Wichtel: stündlich nachsehen, ob eine Datensicherung fällig ist

[Timer]
OnStartupSec=10min
OnUnitActiveSec=1h

[Install]
WantedBy=timers.target
EOF
systemctl daemon-reload
systemctl --global enable systempflege-benutzer.timer systempflege-sicherung.timer >/dev/null 2>&1
ok "Zeitpläne für Updates, Sitzung und Datensicherung sind bereit."

# ================================================================ Programme nach Auswahl
if [ -n "$WEG" ]; then
  schritt "Abgewählte Programme entfernen"
  /usr/local/sbin/systempflege-verwalten entfernen $WEG
fi
for b in $BAUSTEINE; do
  case "$b" in claude) schritt "Claude" ;; chrome) schritt "Google Chrome für die Web-Apps" ;; gemma) schritt "Lokale KI, lädt rund 7 GB" ;; pdf) schritt "Dokument als PDF" ;; virenschutz) schritt "Virenscanner" ;; *) continue ;; esac
  /usr/local/sbin/systempflege-verwalten installieren "$b"
done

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
# Wichtel – maßvolle Kernel-Härtung (Docker-/VPN-verträglich)
kernel.kptr_restrict = 2
kernel.dmesg_restrict = 1
kernel.yama.ptrace_scope = 1
dev.tty.ldisc_autoload = 0
kernel.unprivileged_bpf_disabled = 1
net.core.bpf_jit_harden = 2
fs.suid_dumpable = 0
fs.protected_fifos = 2
fs.protected_regular = 2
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
sysctl --system >/dev/null 2>&1; ok "Kernel-Härtung aktiv."
# Netzprotokolle, die auf einem Arbeitsrechner niemand braucht und die immer wieder Lücken hatten, gar nicht erst laden
printf 'install %s /bin/false\n' dccp rds tipc ax25 netrom rose > /etc/modprobe.d/90-systempflege.conf && ok "Seltene Netzprotokolle gesperrt."
if systemctl is-enabled -q ssh.service 2>/dev/null || systemctl is-enabled -q ssh.socket 2>/dev/null; then
  install -Dm644 /dev/stdin /etc/ssh/sshd_config.d/90-systempflege.conf <<<$'PermitRootLogin no\nPermitEmptyPasswords no\nMaxAuthTries 4\nLoginGraceTime 30'
  sshd -t && systemctl reload ssh 2>/dev/null; ok "SSH: kein root-Login, höchstens vier Versuche."
  # Passwörter durchprobieren ausbremsen: nach sechs Verbindungen in 30 Sekunden ist die Gegenstelle gesperrt
  ufw status 2>/dev/null | grep -E '^22/tcp +ALLOW' >/dev/null && ufw limit 22/tcp >/dev/null && ok "SSH: Durchprobieren wird ausgebremst."
fi
[ -f /etc/default/apport ] && sed -i 's/^enabled=1/enabled=0/' /etc/default/apport

# ================================================================ Dauerbetrieb, schlank
schritt "Dauerbetrieb und schlanker Lauf"
mkdir -p /etc/systemd/journald.conf.d /etc/systemd/coredump.conf.d
printf '[Journal]\nSystemMaxUse=300M\nMaxRetentionSec=2month\n' > /etc/systemd/journald.conf.d/90-systempflege.conf
printf '[Coredump]\nMaxUse=200M\n' > /etc/systemd/coredump.conf.d/90-systempflege.conf
systemctl restart systemd-journald && journalctl --vacuum-size=300M -q && ok "Protokolle auf 300 MB begrenzt."
systemctl unmask power-profiles-daemon.service >/dev/null 2>&1; systemctl enable --now power-profiles-daemon.service >/dev/null 2>&1
modus=${ENERGIE:-$(cat /var/lib/systempflege/energie-modus 2>/dev/null)}; modus=${modus:-ausgewogen}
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
Description=Wichtel: Akkus im Dauerbetrieb nur bis 80 % laden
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
schritt "Automatische Updates"
[ -z "$NEUSTART" ] || /usr/local/sbin/systempflege-verwalten neustart "$NEUSTART"
if [ "${UPDATES_NEU:-${UPDATES:-ja}}" = nein ]; then /usr/local/sbin/systempflege-verwalten updates aus; else /usr/local/sbin/systempflege-verwalten updates an; fi

schritt "Sicherheitsprüfung"
systemctl enable --now systempflege-sicherheit.timer >/dev/null 2>&1
/usr/local/bin/systempflege-sicherheit --pruefen --still && ok "Geprüft. Ab jetzt täglich, und Verdächtiges wird gemeldet."
ok "Wichtel läuft."
