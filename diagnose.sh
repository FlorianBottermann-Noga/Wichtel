#!/usr/bin/env bash
# Systemdiagnose für Ubuntu – nur lesend, verändert nichts.
# Aufruf: bash diagnose.sh [ausgabedatei]
# Der Bericht enthält Rechner- und Benutzernamen und bleibt deshalb außerhalb des Repositorys.
OUT="${1:-$HOME/.local/state/systempflege/diagnose.txt}"; mkdir -p "$(dirname "$OUT")"
exec >"$OUT" 2>&1
abschnitt() { printf '\n===== %s =====\n' "$1"; }

abschnitt "Zeitpunkt";            date -Is
abschnitt "Betriebssystem";       cat /etc/os-release; uname -a
abschnitt "Laufzeit/Last";        uptime
abschnitt "Hardware";             lscpu | grep -E 'Model name|Modellname|^CPU\(s\)|Virtualization|Virtualisierung'
                                  free -h
                                  lspci 2>/dev/null | grep -Ei 'vga|3d|network|ethernet'
abschnitt "Grafiktreiber";        lsmod | grep -Ei '^(nvidia|nouveau|amdgpu|i915|xe) '; dpkg -l 'nvidia-driver-*' 2>/dev/null | grep '^ii'
abschnitt "Kernel";               dpkg -l 'linux-image-*' 2>/dev/null | awk '/^ii/{print $2, $3}'
abschnitt "Datenträger";          lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS,ROTA
                                  df -hT -x tmpfs -x devtmpfs -x efivarfs -x squashfs
abschnitt "Swap/zram";            swapon --show; zramctl 2>/dev/null
abschnitt "Akku";                 for b in /sys/class/power_supply/BAT*; do [ -d "$b" ] || continue; echo "$b: $(cat "$b"/status "$b"/capacity 2>/dev/null | tr '\n' ' ') Schwelle: $(cat "$b"/charge_control_start_threshold "$b"/charge_control_end_threshold 2>/dev/null | tr '\n' ' ')"; done
abschnitt "Desktop";              echo "XDG=$XDG_CURRENT_DESKTOP SESSION=$XDG_SESSION_TYPE"; loginctl list-sessions --no-legend
abschnitt "Pakete";               echo "installiert: $(dpkg -l | grep -c '^ii') · manuell: $(apt-mark showmanual | wc -l)"
                                  echo "Ausstehende Updates:"; apt list --upgradable 2>/dev/null | grep '/' | head -30
                                  echo "Neustart nötig:"; cat /var/run/reboot-required 2>/dev/null || echo nein
                                  echo "Letzte unattended-upgrades:"; tail -15 /var/log/unattended-upgrades/unattended-upgrades.log 2>/dev/null
                                  echo "Paketquellen:"; grep -rhE '^(deb|URIs|Suites)' /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null
abschnitt "Snaps";                snap list 2>/dev/null
abschnitt "Flatpak";              flatpak list --app --columns=application 2>/dev/null
abschnitt "Ubuntu Pro";           pro status 2>/dev/null | head -12
abschnitt "Werkzeuge vorhanden";  for t in unattended-upgrade snap flatpak fwupdmgr freshclam clamscan ufw notify-send zenity okular evince soffice claude-desktop google-chrome-stable do-release-upgrade; do printf '%-20s %s\n' "$t" "$(command -v $t || echo -)"; done
abschnitt "Claude Desktop";       dpkg-query -W -f='${Version}\n' claude-desktop 2>/dev/null || echo "nicht installiert"
                                  id -nG | tr ' ' '\n' | grep -x kvm || echo "nicht in Gruppe kvm"
                                  ls -l /dev/kvm /dev/vhost-vsock 2>&1
abschnitt "Programme";            dpkg-query -W -f='Chrome ${Version}\n' google-chrome-stable 2>/dev/null; systempflege-programme --status 2>/dev/null; cat ~/.config/systempflege/auswahl.json /var/lib/systempflege/pakete/* 2>/dev/null; du -sh ~/.local/share/systempflege/web/* 2>/dev/null
abschnitt "Datensicherung";       systempflege-sicherung --status 2>/dev/null; cat ~/.config/systempflege/sicherung.json ~/.local/state/systempflege/sicherung-stand.json 2>/dev/null
                                  for k in backend periodic periodic-period delete-after last-backup include-list; do echo "Déjà Dup $k: $(gsettings get org.gnome.DejaDup $k 2>/dev/null)"; done
abschnitt "Firewall";             systemctl is-active ufw firewalld 2>&1; sudo -n ufw status verbose 2>/dev/null
abschnitt "Offene Ports";         ss -tulpn 2>/dev/null | grep -v '127.0.0'
abschnitt "Timer";                systemctl list-timers --all --no-pager
abschnitt "Aktive Dienste";       systemctl list-units --type=service --state=running --no-pager --no-legend
abschnitt "Aktivierte Dienste";   systemctl list-unit-files --type=service --state=enabled --no-pager --no-legend
abschnitt "User-Dienste";         systemctl --user list-units --type=service --state=running --no-pager --no-legend
abschnitt "Autostart";            ls /etc/xdg/autostart ~/.config/autostart 2>/dev/null; echo "ausgeblendet:"; grep -l '^Hidden=true' ~/.config/autostart/*.desktop 2>/dev/null
                                  ls -d ~/.config/systemd/user/*.d 2>/dev/null
abschnitt "Fehlerhafte Units";    systemctl --failed --no-pager; systemctl --user --failed --no-pager
abschnitt "Bootzeit";             systemd-analyze; systemd-analyze blame --no-pager | head -15
abschnitt "Journal";              journalctl --disk-usage; journalctl -p 3 -b --no-pager | tail -25
abschnitt "Energie/Deckel";       echo "Modus: $(cat /var/lib/systempflege/energie-modus 2>/dev/null) · Prozessorprofil: $(powerprofilesctl get 2>/dev/null)"; grep -vhE '^\s*#|^\s*$' /etc/systemd/logind.conf.d/*.conf /etc/systemd/sleep.conf.d/*.conf 2>/dev/null
abschnitt "Desktop-Energie";      for k in sleep-inactive-ac-type sleep-inactive-battery-type idle-dim; do echo "$k: $(gsettings get org.gnome.settings-daemon.plugins.power $k 2>/dev/null)"; done
                                  echo "lock-enabled: $(gsettings get org.gnome.desktop.screensaver lock-enabled 2>/dev/null) · idle-delay: $(gsettings get org.gnome.desktop.session idle-delay 2>/dev/null)"
                                  cat ~/.config/powerdevilrc 2>/dev/null
abschnitt "Autologin";            grep -sE '^AutomaticLogin' /etc/gdm3/custom.conf; cat /etc/sddm.conf.d/90-systempflege.conf 2>/dev/null
abschnitt "Sicherheit";           echo "Secure Boot: $(mokutil --sb-state 2>/dev/null)"; id
                                  echo "SSH: $(systemctl is-enabled ssh.service ssh.socket 2>&1 | tr '\n' ' ')"
abschnitt "Wichtel";         ls -la /var/lib/systempflege 2>/dev/null; cat /var/lib/systempflege/letzter-lauf 2>/dev/null
                                  systemctl status --no-pager 'systempflege-*' clamav-freshclam 2>/dev/null | grep -E '●|Active:'
                                  journalctl -u systempflege-update -b --no-pager 2>/dev/null | tail -40
abschnitt "Ende"
