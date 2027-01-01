#!/usr/bin/env python3
"""Prüft, ob Wichtel erkennt, was schon auf dem Rechner ist, und beim Aktualisieren nur ankündigt, was wirklich geladen wird. Ohne Netz, ohne Fenster.

  python3 gestaltung/erkennen.py

Die Gegenstücke mit den echten Paketen laufen in der Wochenprüfung (systempflege-programme --da).
"""
import importlib.machinery
import importlib.util
import itertools
import os
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
DATEIEN = Path(__file__).resolve().parent.parent / "dateien"
HEIM = Path(tempfile.mkdtemp())
UHR = itertools.count(1)
os.environ.update(HOME=str(HEIM), LANGUAGE="de", **{f"XDG_{n}_HOME": str(HEIM / n.lower()) for n in ("CONFIG", "DATA", "CACHE", "STATE")})
sys.path.insert(0, str(DATEIEN))


def laden(name):
    lader = importlib.machinery.SourceFileLoader(name.replace("-", "_"), str(DATEIEN / name))
    modul = importlib.util.module_from_spec(importlib.util.spec_from_loader(lader.name, lader))
    lader.exec_module(modul)
    return modul


def paketliste(*pakete):
    """Ein Stück von /var/lib/dpkg/status. Jedes Paket ist (Name, Zustand)"""
    P.PAKETLISTE.write_text("".join(f"Package: {n}\nStatus: {z}\nPriority: optional\nDescription: {n}\n Status: install ok installed\n\n" for n, z in pakete))
    os.utime(P.PAKETLISTE, (1, next(UHR)))         # jede Fassung bekommt ihre eigene Zeit, auch wenn alles in derselben Sekunde geschieht


P, A = laden("systempflege-programme"), laden("systempflege-app")
P.PAKETLISTE = HEIM / "status"
P.MERKMAL = {b: [str(HEIM / "wurzel" / b)] for b in P.MERKMAL}          # was auf diesem Rechner liegt, zählt hier nicht
fehler = []


def soll(was, ist, erwartet):
    if ist != erwartet:
        fehler.append(f"{was}: {ist!r} statt {erwartet!r}")


# ---- Ein Paket ist da, auch wenn es seine Dateien woanders hat als früher. Reste nach dem Entfernen zählen nicht
paketliste(("slowautomatics-alias", "install ok installed"), ("publisher", "deinstall ok config-files"), ("signal-desktop", "hold ok installed"))
soll("Alias aus der Paketliste", P.installiert("alias"), True)
soll("Publisher, nur noch Reste", P.installiert("publisher"), False)
soll("Signal, zurückgehalten", P.installiert("signal"), True)
paketliste(("publisher", "install ok installed"))
soll("Alias ist wieder weg", P.installiert("alias"), False)
soll("Publisher kam im Terminal dazu", P.installiert("publisher"), True)
(HEIM / "wurzel").mkdir()
(HEIM / "wurzel/firefox").touch()
soll("Firefox an seiner Datei", P.installiert("firefox"), True)
P.PAKETLISTE.unlink()
soll("ohne Paketliste", (P.installiert("publisher"), P.installiert("firefox")), (False, True))

# ---- Fenster und Verwalter müssen dieselben Pakete meinen
verwalter = (DATEIEN / "systempflege-verwalten").read_text()
for baustein, paket in P.PAKETNAME.items():
    if not re.search(rf"\b(hat|entferne) {re.escape(paket)}\b|\|paket\|{re.escape(paket)}\"", verwalter):
        fehler.append(f"systempflege-verwalten kennt das Paket {paket} für „{baustein}“ nicht")

# ---- Der alte Eintrag von Alias führt ins Leere und muss weg, ein eigener bleibt
eintrag, start = P.EINTRAEGE / P.ALIAS_EINTRAG, P.startdatei("alias")
for ordner in (eintrag.parent, start.parent):
    ordner.mkdir(parents=True)
eintrag.write_text('[Desktop Entry]\nExec="/opt/SlowAutomatics Alias/slowautomatics-alias" --ozone-platform=x11 %U\n')
start.write_text('[Desktop Entry]\nExec="/opt/SlowAutomatics Alias/slowautomatics-alias" --ozone-platform=x11\n')
P.alias_einrichten()
soll("alter Eintrag im Startmenü", eintrag.exists(), False)
soll("Autostart von Alias", re.findall("^Exec=(.*)$", start.read_text(), re.M), [P.ALIAS])
eintrag.write_text("[Desktop Entry]\nExec=slowautomatics-alias --mein-schalter\n")
start.unlink()
P.alias_einrichten()
soll("eigener Eintrag im Startmenü", eintrag.exists(), True)
soll("Autostart, den niemand wollte", start.exists(), False)

# ---- Beim Aktualisieren ist alles Vorhandene zusammen ein Schritt, und was länger dauert, steht unter dem Balken
A.P = P
paketliste(("claude-desktop", "install ok installed"), ("slowautomatics-alias", "install ok installed"))
leer, da, gemischt = (A.Lauf(p).gesamt for p in ([], ["claude", "alias"], ["claude", "alias", "publisher", "signal"]))
soll("Schritte, wenn alles da ist", da - leer, 1)
soll("Schritte mit zwei neuen Programmen", gemischt - leer, 3)
lauf = A.Lauf([])
for z in ("▶ Programme, die schon da sind", "  … Alias 0.38.1 wird geladen, bisher ist 0.37.0 da."):
    lauf.zeile(z)
soll("Zeile unter dem Balken", lauf.gerade, "Alias 0.38.1 wird geladen, bisher ist 0.37.0 da.")

print(*("      " + f for f in fehler), sep="\n", end="\n" * bool(fehler))
sys.exit(bool(fehler))
