#!/usr/bin/env bash
# Root-Teil der Einrichtung für Ubuntu 24.04 und neuer. Wird von einrichten.sh per sudo aufgerufen.
# Aufruf: sudo bash root-einrichtung.sh <benutzer> <projektordner> <desktop> [SCHLÜSSEL=Wert …]
#   BAUSTEINE="claude chrome …"  was ausgewählt ist          NEU="chrome …"  was davon noch fehlt, nur das wird geladen
#   WEG="claude …"               was entfernt wird (in der Auswahl bestätigt)
#   ENERGIE=…  UPDATES=ja|nein  NEUSTART=nachts|nein  VIRENSCAN=…  SPERRE=ja|nein  DRUCKER=ja|nein  SCHLANK=ja|nein
#                                                            nur direkt nach der Auswahl, sonst gilt /etc/systempflege.conf
#   NUR_WICHTEL=ja               Update aus dem Fenster heraus: nur Wichtel selbst, ohne Ubuntus Updates und ohne neue Programme
# Prüft jeden Teil vorher und ergänzt nur, was fehlt. Ein erneuter Lauf schadet nicht.
set -u
BENUTZER="${1:?Benutzer fehlt}"; HIER="${2:?Ordner fehlt}"; DESKTOP="${3:-}"
BAUSTEINE="pdf virenschutz"; NEU=$BAUSTEINE; WEG=""; ENERGIE=""; UPDATES_NEU=""; NEUSTART=""; VIRENSCAN_NEU=""; SPERRE_NEU=""; DRUCKER_NEU=""; SCHLANK_NEU=""; NUR_WICHTEL=""
for a in "${@:4}"; do case "$a" in
  BAUSTEINE=*) BAUSTEINE="${a#*=}" ;; NEU=*) NEU="${a#*=}" ;; WEG=*) WEG="${a#*=}" ;; ENERGIE=*) ENERGIE="${a#*=}" ;;
  UPDATES=*) UPDATES_NEU="${a#*=}" ;; NEUSTART=*) NEUSTART="${a#*=}" ;; NUR_WICHTEL=ja) NUR_WICHTEL=ja ;;
  SPERRE=ja|SPERRE=nein) SPERRE_NEU="${a#*=}" ;; DRUCKER=ja|DRUCKER=nein) DRUCKER_NEU="${a#*=}" ;; SCHLANK=ja|SCHLANK=nein) SCHLANK_NEU="${a#*=}" ;;
  VIRENSCAN=taeglich|VIRENSCAN=woechentlich|VIRENSCAN=monatlich|VIRENSCAN=nie) VIRENSCAN_NEU="${a#*=}" ;; esac; done
# apt sagt hier laufend, wie weit es ist. Das Fenster der Einrichtung liest mit
aufraeumen() { rm -rf /run/systempflege; }; trap aufraeumen EXIT
mkdir -p /run/systempflege && exec 4>/run/systempflege/fortschritt && export APT_FORTSCHRITT=4
b="$BENUTZER"; . "$HIER/dateien/gemeinsam.sh"; BENUTZER="$b"; texte_laden "$BENUTZER"
[ "$(id -u)" -eq 0 ] || { sag "Muss als root laufen."; exit 1; }
VERWALTEN=/usr/local/sbin/systempflege-verwalten

. /etc/os-release
case " $ID ${ID_LIKE:-} " in *" ubuntu "*) ;; *) sag "Wichtel ist für Ubuntu gedacht."; exit 1;; esac
if [ "$ID" = ubuntu ] && dpkg --compare-versions "${VERSION_ID:-0}" lt 24.04; then
  sag "Ubuntu %s ist zu alt. Wichtel braucht 24.04 oder neuer." "${VERSION_ID}"; exit 1
fi
echo "${PRETTY_NAME:-$ID} · $(hostname) · ${DESKTOP:-?}"

apt_listen() { # Paketlisten laden. Die Ausgabe bleibt sichtbar, sonst sähe eine langsame Verbindung nach Stillstand aus
  local i; warte_auf_ubuntu
  [ -z "$(find /var/lib/apt/periodic/update-success-stamp -mmin -30 2>/dev/null)" ] || return 0      # eben erst geladen, zum Beispiel von installieren.sh
  for i in 1 2 3; do
    timeout -k 10 300 "${APT[@]}" update && return 0
    [ "$i" -ne 1 ] || APT+=(-o Acquire::ForceIPv4=true)      # möglicher Grund: Der Router bietet IPv6 an, aber es kommt nichts durch
    sleep 5; warte_auf_ubuntu
  done
  return 1
}
# Ein frisches Ubuntu bringt curl nicht mit – ohne curl ließen sich die Schlüssel der Hersteller nicht holen
if ! command -v curl >/dev/null || ! command -v gpg >/dev/null; then
  schritt "Grundwerkzeuge"
  apt_listen; "${APT[@]}" install curl gnupg || { sag "curl/gnupg ließen sich nicht installieren. Bitte die Internetverbindung prüfen."; exit 2; }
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
  # Lauschende, nach außen offene Ports merken, damit nichts kaputtgeht. 68 und 546 braucht nur die eigene Anfrage nach einer Adresse, die Antwort kommt auch so an
  mapfile -t OFFENE_PORTS < <(ss -tulnH 2>/dev/null | awk '{
      split($5,a,":"); port=a[length(a)]; addr=substr($5,1,length($5)-length(port)-1);
      if (addr !~ /^(127\.|\[::1\]|::1|\[::ffff:127)/ && port ~ /^[0-9]+$/ && port != 68 && port != 546 && ($1=="tcp" || port+0 < 1024 || port==51820)) print port "/" $1 }' | sort -u)
fi

# Datensicherung: Déjà Dup (Google Drive) und rsync (eigener Ordner), Fenster mit GTK – alles aus Ubuntus Quellen
sich_fehlt=()
for p in deja-dup rsync python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 xdg-user-dirs; do hat "$p" || sich_fehlt+=("$p"); done
if [ ${#sich_fehlt[@]} -eq 0 ]; then ok "Datensicherung: alle Bausteine schon da."
else ok "Datensicherung: wird ergänzt um %s" "${sich_fehlt[*]}"; pakete+=("${sich_fehlt[@]}"); fi

# ================================================================ Vollupdate + Pakete
if [ -n "$NUR_WICHTEL" ]; then      # um Ubuntus Updates kümmert sich der Zeitplan. Geladen wird nur, was der neuen Fassung noch fehlt
  fehlt=(); for p in "${pakete[@]}"; do hat "$p" || fehlt+=("$p"); done
  if [ ${#fehlt[@]} -gt 0 ]; then
    schritt "Was die neue Fassung zusätzlich braucht"
    apt_listen || warn "Paketlisten nicht vollständig aktualisiert."
    "${APT[@]}" install "${fehlt[@]}" || { sag "Paketinstallation fehlgeschlagen, Einrichtung abgebrochen. Sonst wurde nichts verändert."; exit 2; }
    ok "System aktuell, Pakete vorhanden: %s" "${fehlt[*]}"
  fi
else
  schritt "Systemupdate und benötigte Pakete"
  dpkg --configure -a >/dev/null 2>&1
  apt_listen || warn "Paketlisten nicht vollständig aktualisiert."
  drive=rclone; apt-cache show python3-pydrive2 >/dev/null 2>&1 && drive=python3-pydrive2      # damit erreicht Déjà Dup Google Drive, bis Ubuntu 24.04 über PyDrive2, danach über rclone
  hat "$drive" || pakete+=("$drive")
  warte_auf_ubuntu
  "${APT[@]}" full-upgrade || { sag "Systemupdate fehlgeschlagen, Einrichtung abgebrochen."; exit 2; }
  if ! "${APT[@]}" install "${pakete[@]}"; then
    sag "Paketinstallation fehlgeschlagen, Einrichtung abgebrochen. Sonst wurde nichts verändert."; exit 2
  fi
  ok "System aktuell, Pakete vorhanden: %s" "${pakete[*]}"

  # NVIDIA-Grafik ohne Treiber? Ubuntus empfohlenen Treiber einspielen
  if lspci 2>/dev/null | grep -qiE '(vga|3d).*nvidia' && ! lsmod | grep -q '^nvidia '; then
    command -v ubuntu-drivers >/dev/null || "${APT[@]}" install ubuntu-drivers-common >/dev/null
    ubuntu-drivers install >/dev/null 2>&1 && ok "NVIDIA-Treiber installiert (aktiv nach einem Neustart)."
  fi

  # Ubuntu Pro (kostenlos für private Nutzung): längere Sicherheitsupdates auch für Universe-Pakete
  if command -v pro >/dev/null; then
    pro status --format json 2>/dev/null | grep '"attached": *true' >/dev/null && ok "Ubuntu Pro ist aktiv, erweiterte Sicherheitsupdates (ESM) laufen mit."
    pro config set apt_news=false >/dev/null 2>&1 && ok "Keine Ubuntu-Pro-Werbung mehr in apt."
  fi
fi

# ================================================================ Einstellungen + Skripte
schritt "Skripte und Zeitpläne"
[ -f /etc/systempflege.conf ] || printf '# %s\n' "$(t "Einstellungen von Wichtel. Eigene Änderungen bleiben bei einer erneuten Einrichtung erhalten.")" > /etc/systempflege.conf
konf() { # konf <schlüssel> <wert> <kommentar> – nur ergänzen, nie überschreiben
  grep -q "^$1=" /etc/systempflege.conf || printf '# %s\n%s=%s\n' "$(t "$3")" "$1" "$2" >> /etc/systempflege.conf
}
konf BENUTZER "$BENUTZER" "Benutzer, der Meldungen bekommt"
konf AUTO_NEUSTART nachts "nachts = wenn ein Update es verlangt, automatisch um NEUSTART_UHRZEIT neu starten; nein = nur melden"
konf NEUSTART_UHRZEIT 04:30 "Uhrzeit für den automatischen Neustart"
konf BILDSCHIRM_AUS 10 "Bildschirm nach so vielen Minuten ausschalten, der Rechner läuft weiter; 0 = nie"
konf BILDSCHIRM_SPERRE nein "ja = geht der Bildschirm aus, braucht es danach das Passwort; nein = gesperrt wird nur von Hand mit Super + L"
konf AUTO_ANMELDUNG nein "ja = nach dem Hochfahren ohne Passwort angemeldet (praktisch nach nächtlichem Neustart, aber jeder am Gerät ist in deiner Sitzung)"
konf UPDATES ja "ja = alles automatisch aktualisieren, alle 6 Stunden; nein = nur Ubuntus eigene Sicherheitsupdates"
konf VIRENSCAN woechentlich "taeglich (nachts neue Dateien, einmal pro Woche alles), woechentlich, monatlich oder nie (nur von Hand)"
konf NETZWERKDRUCKER ja "ja = Drucker und andere Geräte im Netzwerk finden (Avahi); nein = nicht danach suchen"
konf SCHLANK ja "ja = nicht nötige Hintergrunddienste abschalten; nein = alles so lassen, wie Ubuntu es ausliefert"
konf BLUETOOTH ja "nein = Bluetooth-Dienst abschalten"
konf ZUSATZ_QUELLEN '""' "Weitere fremde Paketquellen (Rechnername), deren Updates automatisch kommen, mehrere mit Leerzeichen; Claude, ChatGPT, Chrome und Signal sind immer dabei"
for n in "VIRENSCAN=$VIRENSCAN_NEU" "BILDSCHIRM_SPERRE=$SPERRE_NEU" "NETZWERKDRUCKER=$DRUCKER_NEU" "SCHLANK=$SCHLANK_NEU"; do
  [ -z "${n#*=}" ] || sed -i "s/^${n%%=*}=.*/$n/" /etc/systempflege.conf
done
. /etc/systempflege.conf

# Hat sich seit der letzten Prüfung etwas eingenistet? Erst melden, denn danach gilt der neue Bestand als bekannt
[ -x /usr/local/bin/systempflege-sicherheit ] && [ -f /var/lib/systempflege/waechter.json ] && /usr/local/bin/systempflege-sicherheit --pruefen
if systemctl is-active -q systempflege-sicherheit.timer; then      # sonst meldet der Wächter mitten im Umbau, was Wichtel selbst ändert
  systemctl stop systempflege-sicherheit.timer; trap 'systemctl start systempflege-sicherheit.timer; aufraeumen' EXIT
fi
if [ -f /usr/local/share/systempflege/version ] && [ ! -f /var/lib/systempflege/abgeschaltet ]; then      # Vorabfassungen haben das noch nicht festgehalten
  for u in NetworkManager-wait-online.service man-db.timer motd-news.timer update-notifier-{download,motd}.timer gnome-remote-desktop.service cups-browsed.service cups.service \
           ModemManager.service rsyslog.service sysstat-{collect,summary}.timer avahi-daemon.{socket,service}; do
    case "$(systemctl is-enabled "$u" 2>/dev/null)" in disabled|masked) echo "dienst $u" ;; esac
  done > /var/lib/systempflege/abgeschaltet
fi
for s in systempflege-update systempflege-virenscan systempflege-energie systempflege-verwalten; do install -Dm755 "$HIER/dateien/$s" "/usr/local/sbin/$s"; done
for s in systempflege-status systempflege-programme systempflege-benutzer systempflege-desktop systempflege-autostart systempflege-sicherung systempflege-sicherheit systempflege-helfer systempflege-aktionen systempflege-verstehen systempflege-anleitung systempflege-leitplanken systempflege-kaefig systempflege-probe systempflege-belege systempflege-automation systempflege-gespraech systempflege-entfernen systempflege-app; do install -Dm755 "$HIER/dateien/$s" "/usr/local/bin/$s"; done
mkdir -p /var/lib/systempflege
[ ! -f /var/lib/systempflege/virenfunde.txt ] || sed -i -E '1s/  keine Funde, ([0-9]+) neue Dateien.*/  sauber-neu \1/; 1s/  keine Funde, ([0-9]+) Dateien.*/  sauber \1/' /var/lib/systempflege/virenfunde.txt      # Wortlaut von 1.0
mkdir -p /usr/local/share/systempflege; rm -rf /usr/local/share/systempflege/{sprachen,hilfe,programmname,HILFE.md,DRITTE.md,LICENSE.md}
install -m644 "$HIER"/dateien/{gemeinsam.sh,texte.sh,sprache.py} /usr/local/share/systempflege/
cp -R "$HIER/dateien/sprachen" "$HIER/hilfe" /usr/local/share/systempflege/; chmod -R u=rwX,go=rX /usr/local/share/systempflege/{sprachen,hilfe}
install -Dm755 "$HIER/installieren.sh" /usr/local/share/systempflege/installieren.sh
install -Dm755 "$HIER/lib/benutzer-einrichtung.sh" /usr/local/share/systempflege/benutzer-einrichtung.sh
install -m644 "$HIER/LICENSE" "$HIER/dateien/chatgpt.asc" "$HIER/dateien/openoffice.desktop" /usr/local/share/systempflege/
# Woher diese Fassung stammt, damit Wichtel auf neue hinweisen kann. Bei einem Update aus dem Fenster heraus bleibt, was dort steht
if [ -z "$NUR_WICHTEL" ]; then
  runuser -u "$BENUTZER" -- git -C "$HIER" config --get remote.origin.url 2>/dev/null | sed -nE 's#^https://github\.com/([^/]+/[^/]+)$#\1#p' | sed 's/\.git$//' > /usr/local/share/systempflege/quelle
fi

# Vorlagen, aus denen einzelne Programme eingerichtet werden
install -Dm644 "$HIER/dateien/programme.json" /usr/local/share/systempflege/programme.json
mkdir -p /usr/local/share/systempflege/pdf
install -m644 "$HIER"/dateien/{dokument-als-pdf,dokument-als-pdf.desktop,dienstmenue-dokument-als-pdf.desktop,nautilus-als-pdf-speichern} /usr/local/share/systempflege/pdf/

# Fenster und Symbol in der Leiste
mkdir -p /usr/local/share/applications /etc/xdg/autostart
install -m644 "$HIER/dateien/de.systempflege.App.desktop"    /usr/local/share/applications/
install -m644 "$HIER/dateien/de.systempflege.Symbol.desktop" /etc/xdg/autostart/
install -Dm644 "$HIER/dateien/version" /usr/local/share/systempflege/version
SYMBOLE=/usr/local/share/icons/hicolor/symbolic/apps
mkdir -p "$SYMBOLE"; rm -f "$SYMBOLE"/{wichtel-*,de.systempflege.*}-symbolic.svg
install -m644 "$HIER"/dateien/symbole/*-symbolic.svg "$SYMBOLE/"
for f in extension.js metadata.json; do
  install -Dm644 "$HIER/dateien/leiste-unten/$f" "/usr/share/gnome-shell/extensions/leiste-unten@systempflege/$f"
done
# Ohne Passwort darf ein Verwalter dieses Rechners nur genau diese Aufrufe: Energiemodus, Dienst der lokalen KI und das Anstoßen von Updates und Prüfungen
regel=$(mktemp)
printf '%%sudo ALL=(root) NOPASSWD: /usr/local/sbin/systempflege-energie leistung, /usr/local/sbin/systempflege-energie ausgewogen, /usr/local/sbin/systempflege-energie sparen, /usr/local/sbin/systempflege-verwalten ki an, /usr/local/sbin/systempflege-verwalten ki aus, /usr/local/sbin/systempflege-verwalten ki immer, /usr/local/sbin/systempflege-verwalten ki bedarf, /usr/local/sbin/systempflege-verwalten updates jetzt, /usr/local/sbin/systempflege-verwalten virenscan jetzt, /usr/local/sbin/systempflege-verwalten sicherheit pruefen\n' > "$regel"
if visudo -cqf "$regel"; then install -m440 "$regel" /etc/sudoers.d/systempflege-energie; ok "Wichtel ist installiert: Fenster und Symbol in der Leiste."
else warn "Regel zum Umschalten ohne Passwort fehlerhaft, nicht übernommen."; fi
rm -f "$regel"
# Programme installieren und entfernen geht im Fenster nur nach Passwortabfrage
install -m644 "$HIER/dateien/de.systempflege.policy" /usr/share/polkit-1/actions/

update-desktop-database -q /usr/local/share/applications 2>/dev/null

# needrestart (falls vorhanden): Dienste nach Updates still neu starten statt nachzufragen
if [ -d /etc/needrestart ]; then
  mkdir -p /etc/needrestart/conf.d
  printf "\$nrconf{restart} = 'a';\n\$nrconf{kernelhints} = 0;\n" > /etc/needrestart/conf.d/90-systempflege.conf
fi

# Beschreibungen der Dienste stehen englisch, wie bei allen anderen. --why sieht man beim Ausschalten, deshalb in der Sprache des Benutzers
cat > /etc/systemd/system/systempflege-update.service <<EOF
[Unit]
Description=Wichtel: automatic updates for Ubuntu, Snap and Flatpak
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=/usr/bin/systemd-inhibit --what=shutdown:sleep:handle-lid-switch --who=Wichtel --why="$(t "Systemupdate läuft")" /usr/local/sbin/systempflege-update
Nice=19
IOSchedulingClass=idle
CPUSchedulingPolicy=batch
TimeoutStartSec=3h
EOF
cat > /etc/systemd/system/systempflege-update.timer <<'EOF'
[Unit]
Description=Wichtel: check for updates every 6 hours

[Timer]
OnBootSec=10min
OnCalendar=*-*-* 00/6:00:00
RandomizedDelaySec=20min
Persistent=true

[Install]
WantedBy=timers.target
EOF
for art in "|at night, if it is due" "-jetzt|right now, started from the window"; do
  cat > "/etc/systemd/system/systempflege-virenscan${art%%|*}.service" <<EOF
[Unit]
Description=Wichtel: virus scan with ClamAV (${art#*|})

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
Description=Wichtel: check every night whether a virus scan is due

[Timer]
OnCalendar=*-*-* 02:00:00
RandomizedDelaySec=30min
Persistent=true

[Install]
WantedBy=timers.target
EOF
cat > /etc/systemd/system/systempflege-sicherheit.service <<'EOF'
[Unit]
Description=Wichtel: daily security check

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-sicherheit --pruefen
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/system/systempflege-sicherheit.timer <<'EOF'
[Unit]
Description=Wichtel: security check once a day and shortly after startup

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
Description=Wichtel: keep session settings, update user Flatpaks

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-benutzer
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/user/systempflege-benutzer.timer <<'EOF'
[Unit]
Description=Wichtel: session upkeep twice a day

[Timer]
OnBootSec=5min
OnCalendar=*-*-* 09,21:00:00
RandomizedDelaySec=20min
Persistent=true

[Install]
WantedBy=timers.target
EOF
cat > /etc/systemd/user/systempflege-automation.service <<'EOF'
[Unit]
Description=Wichtel: run the chosen workshop jobs and collect suggestions

[Service]
Type=oneshot
ExecStart=/usr/local/bin/systempflege-automation --nachts
Nice=19
IOSchedulingClass=idle
TimeoutStartSec=4h
EOF
# Wird nur eingeschaltet, wenn das im Fenster unter „Werkstatt“ gewählt ist
cat > /etc/systemd/user/systempflege-automation.timer <<'EOF'
[Unit]
Description=Wichtel: look for things to tidy at 3 in the night

[Timer]
OnCalendar=*-*-* 03:00:00

[Install]
WantedBy=timers.target
EOF
# Bis 1.7 hieß der Ablauf „Belege“. Wer ihn eingeschaltet hatte, bekommt ihn unter dem neuen Namen zurück
heim=$(getent passwd "$BENUTZER" | cut -d: -f6)
if [ -n "$heim" ] && [ -e "$heim/.config/systemd/user/timers.target.wants/systempflege-belege.timer" ]; then
  runuser -u "$BENUTZER" -- systemctl --user enable --now systempflege-automation.timer >/dev/null 2>&1 || true
fi
runuser -u "$BENUTZER" -- systemctl --user disable --now systempflege-belege.timer >/dev/null 2>&1 || true
rm -f /etc/systemd/user/systempflege-belege.{service,timer} /usr/local/bin/systempflege-belege.alt
cat > /etc/systemd/user/systempflege-sicherung.service <<EOF
[Unit]
Description=Wichtel: backup to your own folder, watch the Google Drive backup

[Service]
Type=oneshot
ExecStart=/usr/bin/systemd-inhibit --what=shutdown:sleep --who=Wichtel --why="$(t "Datensicherung läuft")" /usr/local/bin/systempflege-sicherung --lauf
Nice=19
IOSchedulingClass=idle
EOF
cat > /etc/systemd/user/systempflege-sicherung.timer <<'EOF'
[Unit]
Description=Wichtel: check every hour whether a backup is due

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
  "$VERWALTEN" entfernen $WEG
fi
beschreibung() { # beschreibung <baustein> → Name|Größe in MB aus programme.json. Was noch einen Baustein braucht, lädt selbst nur wenig
  python3 -I -c 'import json, sys
p = {p["id"]: p for p in json.load(open(sys.argv[1]))["programme"]}.get(sys.argv[2], {})
print(p.get("name", ""), "" if len(p.get("dazu", [])) > 1 else p.get("laedt", ""), sep="|")' "$HIER/dateien/programme.json" "$1"
}
# Was schon da ist, wird nur geprüft und steht gemeinsam in einem Schritt. Ein eigener Schritt mit „lädt rund …“ sähe so aus, als käme alles noch einmal
vorhanden=(); for b in $BAUSTEINE; do case " $NEU " in *" $b "*) ;; *) vorhanden+=("$b") ;; esac; done
# Diese drei sähen dabei im Internet nach und lüden gleich ihre eigene neue Fassung mit. Dafür ist hier nicht der Moment
if [ -n "$NUR_WICHTEL" ]; then for b in "${!vorhanden[@]}"; do case "${vorhanden[$b]}" in alias|publisher|openoffice) unset "vorhanden[$b]" ;; esac; done; fi
if [ ${#vorhanden[@]} -gt 0 ]; then
  schritt "Programme, die schon da sind"
  "$VERWALTEN" installieren "${vorhanden[@]}"
fi
"$VERWALTEN" anleitung
for b in $NEU; do
  IFS='|' read -r name laedt < <(beschreibung "$b"); [ -n "$name" ] || continue
  name=$(t "$name"); [ -z "$laedt" ] || name=$(t "%s, lädt rund %s" "$name" "$([ "$laedt" -lt 1000 ] && echo "$laedt $(t "MB")" || echo "$((laedt / 1000)) $(t "GB")")")
  schritt "$name"
  "$VERWALTEN" installieren "$b"
done

# ================================================================ Firewall
if [ -n "$FW" ]; then
  schritt "Firewall (ufw)"
  ufw default deny incoming >/dev/null; ufw default allow outgoing >/dev/null
  for p in "${OFFENE_PORTS[@]:-}"; do
    [ -n "$p" ] || continue
    ufw allow "${p%/*}/${p#*/}" >/dev/null && ok "Offen gelassen (wurde schon genutzt): %s" "$p"
  done
  ufw --force enable >/dev/null 2>&1
  if ufw status 2>/dev/null | grep 'Status: active' >/dev/null; then ok "ufw aktiv: eingehend gesperrt, ausgehend frei."
  else warn "Die Firewall ließ sich nicht einschalten. Prüfen mit: sudo ufw enable"; fi
fi

# ================================================================ Härtung
schritt "Sicherheitseinstellungen"
cat > /etc/sysctl.d/90-systempflege.conf <<'EOF'
# Wichtel: maßvolle Kernel-Härtung (Docker-/VPN-verträglich)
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

# ================================================================ Dauerbetrieb, schlank
schritt "Dauerbetrieb und schlanker Lauf"
mkdir -p /etc/systemd/journald.conf.d /etc/systemd/coredump.conf.d
printf '[Journal]\nSystemMaxUse=300M\nMaxRetentionSec=2month\n' > /etc/systemd/journald.conf.d/90-systempflege.conf
printf '[Coredump]\nMaxUse=200M\n' > /etc/systemd/coredump.conf.d/90-systempflege.conf
systemctl restart systemd-journald && journalctl --vacuum-size=300M -q && ok "Protokolle auf 300 MB begrenzt."
systemctl unmask power-profiles-daemon.service >/dev/null 2>&1; systemctl enable --now power-profiles-daemon.service >/dev/null 2>&1
modus=${ENERGIE:-$(cat /var/lib/systempflege/energie-modus 2>/dev/null)}; modus=${modus:-ausgewogen}
/usr/local/sbin/systempflege-energie "$modus" >/dev/null; [ $? -ne 10 ] || warn "Der Prozessor kennt diesen Energiemodus nicht und läuft ausgewogen."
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
Description=Wichtel: charge batteries only up to 80 %%
After=multi-user.target

[Service]
Type=oneshot
ExecStart=/bin/sh -c '${cmd}true'

[Install]
WantedBy=multi-user.target
UNIT
  systemctl daemon-reload; systemctl enable systempflege-akkuschutz.service >/dev/null 2>&1
  systemctl restart systempflege-akkuschutz.service && ok "Akkuschutz für %s Akku(s): laden nur bis 80 %%." "${#akkus[@]}"
fi

# Automatische Anmeldung (nur wenn in /etc/systempflege.conf AUTO_ANMELDUNG=ja)
if [ "${AUTO_ANMELDUNG:-nein}" = ja ]; then
  if [ -f /etc/gdm3/custom.conf ]; then
    sed -i '/^#*[[:space:]]*AutomaticLoginEnable[[:space:]]*=/d;/^#*[[:space:]]*AutomaticLogin[[:space:]]*=/d' /etc/gdm3/custom.conf
    sed -i "/^\[daemon\]/a AutomaticLoginEnable=true\nAutomaticLogin=$BENUTZER" /etc/gdm3/custom.conf
    ok "Automatische Anmeldung für %s." "$BENUTZER"
  elif command -v sddm >/dev/null; then
    mkdir -p /etc/sddm.conf.d; printf '[Autologin]\nUser=%s\n' "$BENUTZER" > /etc/sddm.conf.d/90-systempflege.conf
    ok "Automatische Anmeldung für %s." "$BENUTZER"
  fi
fi

# ================================================================ Hintergrunddienste
schritt "Hintergrunddienste"
if [ "${SCHLANK:-ja}" = ja ]; then "$VERWALTEN" schlank ja; else "$VERWALTEN" schlank nein; fi
[ "${BLUETOOTH:-ja}" = ja ] || { systemctl disable --now bluetooth.service >/dev/null 2>&1 && ok "aus: %s" Bluetooth; }
"$VERWALTEN" drucker "$([ "${NETZWERKDRUCKER:-ja}" = nein ] && echo nein || echo ja)"
[ -n "$NUR_WICHTEL" ] || { "${APT[@]}" autoremove --purge >/dev/null 2>&1 && ok "Nicht mehr benötigte Pakete entfernt."; }

# ================================================================ Start
schritt "Automatische Updates"
[ -z "$NEUSTART" ] || "$VERWALTEN" neustart "$NEUSTART"
if [ "${UPDATES_NEU:-${UPDATES:-ja}}" = nein ]; then "$VERWALTEN" updates aus; else "$VERWALTEN" updates an; fi

schritt "Sicherheitsprüfung"
/usr/local/bin/systempflege-sicherheit --pruefen --still && ok "Geprüft. Ab jetzt täglich, und Verdächtiges wird gemeldet."
systemctl enable --now systempflege-sicherheit.timer >/dev/null 2>&1
ok "Wichtel läuft."
