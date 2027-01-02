# Stellt den Fehler nach: Wichtel 2.0 wie ausgeliefert, lokale KI dazu, starten wie das Fenster
set -u; export DEBIAN_FRONTEND=noninteractive; cat /etc/os-release | head -3; free -g | head -2; df -h / | tail -1; grep -m1 "model name" /proc/cpuinfo; lspci | grep -iE "vga|3d"
sudo apt-get purge -y -qq "php*" "mysql*" >/dev/null 2>&1; sudo apt-get update -qq; H=$PWD
time sudo bash lib/root-einrichtung.sh "$USER" "$H" ubuntu:GNOME BAUSTEINE="gemma" NEU="gemma" 2>&1 | grep -aE "^▶|^  [✓!…]|rror" | tail -60
echo "== Snap"; snap list gemma4; /snap/bin/gemma4 status; snap components gemma4 2>/dev/null | head -60; systemctl cat snap.gemma4.server.service | tail -30
echo "== Start wie im Fenster"; sudo -n -l | tail -5; time sudo -n /usr/local/sbin/systempflege-verwalten ki an; echo "rc $?"
cat > /tmp/w.py <<'P'
import sys,time; sys.path[:0]=["/usr/local/share/systempflege"]; sys.dont_write_bytecode=True
import importlib.machinery as m, importlib.util as u
l=m.SourceFileLoader("p","/usr/local/bin/systempflege-programme"); P=u.module_from_spec(u.spec_from_loader("p",l)); l.exec_module(P)
b=time.time(); print("verwehrt:",P.ki_verwehrt())
while not P.ki_bereit() and time.time()-b<300: time.sleep(1)
print("bereit:",P.ki_bereit(),round(time.time()-b),"s",P.ki_modelle("/v3"),str(P.ki_modelle("/v1"))[:200])
P
sudo usermod -aG sudo "$USER"; sg sudo -c "python3 /tmp/w.py"
systemctl status snap.gemma4.server --no-pager | head -20; sudo snap logs gemma4 -n 80; free -m | head -2
