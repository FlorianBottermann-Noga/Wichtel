#!/usr/bin/env bash
# Systemdiagnose für Ubuntu – nur lesend, verändert nichts. Der Bericht ist englisch, damit ihn jeder lesen kann, der hilft.
# Aufruf: bash diagnose.sh [ausgabedatei]
# Der Bericht enthält Rechner- und Benutzernamen und bleibt deshalb außerhalb des Repositorys.
OUT="${1:-$HOME/.local/state/systempflege/diagnose.txt}"; mkdir -p "$(dirname "$OUT")"
exec >"$OUT" 2>&1
abschnitt() { printf '\n===== %s =====\n' "$1"; }

abschnitt "Time";                 date -Is
abschnitt "Operating system";     cat /etc/os-release; uname -a
abschnitt "Uptime and load";      uptime
abschnitt "Hardware";             lscpu | grep -E 'Model name|Modellname|^CPU\(s\)|Virtualization|Virtualisierung'
                                  free -h
                                  lspci 2>/dev/null | grep -Ei 'vga|3d|network|ethernet'
abschnitt "Graphics driver";      lsmod | grep -Ei '^(nvidia|nouveau|amdgpu|i915|xe) '; dpkg -l 'nvidia-driver-*' 2>/dev/null | grep '^ii'
abschnitt "Kernel";               dpkg -l 'linux-image-*' 2>/dev/null | awk '/^ii/{print $2, $3}'
abschnitt "Disks";                lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS,ROTA
                                  df -hT -x tmpfs -x devtmpfs -x efivarfs -x squashfs
abschnitt "Swap/zram";            swapon --show; zramctl 2>/dev/null
abschnitt "Battery";              for b in /sys/class/power_supply/BAT*; do [ -d "$b" ] || continue; echo "$b: $(cat "$b"/status "$b"/capacity 2>/dev/null | tr '\n' ' ') limits: $(cat "$b"/charge_control_start_threshold "$b"/charge_control_end_threshold 2>/dev/null | tr '\n' ' ')"; done
abschnitt "Desktop";              echo "XDG=$XDG_CURRENT_DESKTOP SESSION=$XDG_SESSION_TYPE"; loginctl list-sessions --no-legend
abschnitt "Packages";             echo "installed: $(dpkg -l | grep -c '^ii') · manual: $(apt-mark showmanual | wc -l)"
                                  echo "Pending updates:"; apt list --upgradable 2>/dev/null | grep '/' | head -30
                                  echo "Restart needed:"; cat /var/run/reboot-required 2>/dev/null || echo no
                                  echo "Last unattended-upgrades:"; tail -15 /var/log/unattended-upgrades/unattended-upgrades.log 2>/dev/null
                                  echo "Package sources:"; grep -rhE '^(deb|URIs|Suites)' /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null
abschnitt "Snaps";                snap list 2>/dev/null
abschnitt "Flatpak";              flatpak list --app --columns=application 2>/dev/null
abschnitt "Ubuntu Pro";           pro status 2>/dev/null | head -12
abschnitt "Tools";                for t in unattended-upgrade snap flatpak fwupdmgr freshclam clamscan ufw notify-send zenity okular evince soffice claude-desktop chatgpt slowautomatics-alias google-chrome-stable do-release-upgrade; do printf '%-20s %s\n' "$t" "$(command -v $t || echo -)"; done
abschnitt "Claude Desktop";       dpkg-query -W -f='${Version}\n' claude-desktop 2>/dev/null || echo "not installed"
                                  id -nG | tr ' ' '\n' | grep -x kvm || echo "not in group kvm"
                                  ls -l /dev/kvm /dev/vhost-vsock 2>&1
abschnitt "Apps";                 dpkg-query -W -f='Chrome ${Version}\n' google-chrome-stable 2>/dev/null; systempflege-programme --status 2>/dev/null; cat ~/.config/systempflege/auswahl.json /var/lib/systempflege/pakete/* 2>/dev/null; du -sh ~/.local/share/systempflege/web/* 2>/dev/null
abschnitt "Backup";               systempflege-sicherung --status 2>/dev/null; cat ~/.config/systempflege/sicherung.json ~/.local/state/systempflege/sicherung-stand.json 2>/dev/null
                                  for k in backend periodic periodic-period delete-after last-backup include-list; do echo "Déjà Dup $k: $(gsettings get org.gnome.DejaDup $k 2>/dev/null)"; done
abschnitt "Firewall";             systemctl is-active ufw firewalld 2>&1; sudo -n ufw status verbose 2>/dev/null
abschnitt "Open ports";           ss -tulpn 2>/dev/null | grep -v '127.0.0'
abschnitt "Timers";               systemctl list-timers --all --no-pager
abschnitt "Running services";     systemctl list-units --type=service --state=running --no-pager --no-legend
abschnitt "Enabled services";     systemctl list-unit-files --type=service --state=enabled --no-pager --no-legend
abschnitt "User services";        systemctl --user list-units --type=service --state=running --no-pager --no-legend
abschnitt "Autostart";            ls /etc/xdg/autostart ~/.config/autostart 2>/dev/null; echo "hidden:"; grep -l '^Hidden=true' ~/.config/autostart/*.desktop 2>/dev/null
                                  ls -d ~/.config/systemd/user/*.d 2>/dev/null
abschnitt "Failed units";         systemctl --failed --no-pager; systemctl --user --failed --no-pager
abschnitt "Boot time";            systemd-analyze; systemd-analyze blame --no-pager | head -15
abschnitt "Journal";              journalctl --disk-usage; journalctl -p 3 -b --no-pager | tail -25
abschnitt "Power and lid";        echo "Mode: $(cat /var/lib/systempflege/energie-modus 2>/dev/null) · processor profile: $(powerprofilesctl get 2>/dev/null)"; grep -vhE '^\s*#|^\s*$' /etc/systemd/logind.conf.d/*.conf /etc/systemd/sleep.conf.d/*.conf 2>/dev/null
abschnitt "Desktop power settings"; for k in sleep-inactive-ac-type sleep-inactive-battery-type idle-dim; do echo "$k: $(gsettings get org.gnome.settings-daemon.plugins.power $k 2>/dev/null)"; done
                                  echo "lock-enabled: $(gsettings get org.gnome.desktop.screensaver lock-enabled 2>/dev/null) · idle-delay: $(gsettings get org.gnome.desktop.session idle-delay 2>/dev/null)"
                                  cat ~/.config/powerdevilrc 2>/dev/null
abschnitt "Autologin";            grep -sE '^AutomaticLogin' /etc/gdm3/custom.conf; cat /etc/sddm.conf.d/90-systempflege.conf 2>/dev/null
abschnitt "Security";             echo "Secure Boot: $(mokutil --sb-state 2>/dev/null)"; id
                                  echo "SSH: $(systemctl is-enabled ssh.service ssh.socket 2>&1 | tr '\n' ' ')"
abschnitt "Wichtel";         ls -la /var/lib/systempflege 2>/dev/null; cat /var/lib/systempflege/letzter-lauf 2>/dev/null
                                  systemctl status --no-pager 'systempflege-*' clamav-freshclam 2>/dev/null | grep -E '●|Active:'
                                  journalctl -u systempflege-update -b --no-pager 2>/dev/null | tail -40
abschnitt "End"
