#!/usr/bin/env python3
"""sprache – die Texte von Wichtel in der Sprache des Benutzers.

Im Code stehen alle Texte auf Deutsch. _("Text") liefert die Übersetzung aus sprachen/<kennung>.po, fehlt sie, bleibt es
beim Deutschen. Welche Sprache gilt, steht in ~/.config/systempflege/sprache: „auto de“ (wie Ubuntu, zuletzt Deutsch) oder
eine feste Wahl wie „fr“. Root richtet sich nach dem Benutzer, für den Wichtel arbeitet.

  python3 sprache.py                        Kennung der geltenden Sprache
  python3 sprache.py --merken [auto|de|…]   Wahl speichern, ohne Angabe nur die Sprache von Ubuntu auffrischen
  python3 sprache.py --benutzer <name>      Kennung der Sprache, die für diesen Benutzer gilt (für root)
  python3 sprache.py --tabelle [benutzer]   alle Übersetzungen für die Bash-Skripte, mit Nullzeichen getrennt
"""
import datetime as dt
import os
import pwd
import re
import sys
from functools import lru_cache
from pathlib import Path

ORDNER = Path(__file__).resolve().parent / "sprachen"
SPRACHEN = {"de": "Deutsch", "en": "English", "es": "Español", "fr": "Français"}


def datei(heim=None):
    basis = Path(heim) / ".config" if heim else Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
    return basis / "systempflege/sprache"


def gemerkt(heim=None):
    """(Wahl, zuletzt gültige Sprache). Es zählen nur die bekannten Kennungen, alles andere gilt als nicht gesetzt."""
    try:
        worte = datei(heim).read_text(errors="replace")[:20].split()
    except OSError:
        worte = []
    wahl = worte[0] if worte and worte[0] in SPRACHEN else "auto"
    return wahl, worte[-1] if worte and worte[-1] in SPRACHEN else ""


def vom_system(umgebung=os.environ):
    """Die erste Sprache aus den Einstellungen von Ubuntu, die Wichtel spricht. Leer, wenn nichts eingestellt ist."""
    for name in ("LC_ALL", "LC_MESSAGES", "LANG"):
        if wert := umgebung.get(name, ""):
            if wert.split(".")[0] in ("C", "POSIX"):
                return ""
            wunsch = [*umgebung.get("LANGUAGE", "").split(":"), wert]
            return next((w[:2].lower() for w in wunsch if w[:2].lower() in SPRACHEN), "en")
    return ""


def systemweit():
    try:
        zeilen = (z.partition("=") for z in Path("/etc/default/locale").read_text().splitlines())
        return vom_system({a.strip(): w.strip("\"' ") for a, _, w in zeilen})
    except OSError:
        return ""


def benutzer_von_root():
    try:
        zeilen = Path("/etc/systempflege.conf").read_text().splitlines()
        return next((z[9:].strip("\"' ") for z in zeilen if z.startswith("BENUTZER=")), "")
    except OSError:
        return ""


def geltende(benutzer=""):
    if os.getuid() == 0:
        try:
            wahl, zuletzt = gemerkt(pwd.getpwnam(benutzer or benutzer_von_root()).pw_dir)
        except (KeyError, OSError):
            wahl, zuletzt = "auto", ""
        return zuletzt or systemweit() or "en"
    wahl, zuletzt = gemerkt()
    return wahl if wahl != "auto" else vom_system() or zuletzt or systemweit() or "en"


def merken(wahl=""):
    wahl = wahl or gemerkt()[0]
    ziel = datei()
    ziel.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    ziel.write_text((f"auto {vom_system() or gemerkt()[1] or systemweit() or 'en'}" if wahl == "auto" else wahl) + "\n")


# ------------------------------------------------------------------ Übersetzungen
ZEICHEN = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}


@lru_cache(None)
def texte(kennung):
    """Liest eine .po-Datei. Unfertige („fuzzy“) und leere Einträge zählen nicht."""
    try:
        inhalt = (ORDNER / f"{kennung}.po").read_text(encoding="utf-8") if kennung in SPRACHEN else ""
    except OSError:
        return {}
    ergebnis = {}
    for block in inhalt.split("\n\n"):
        teile, feld = {"msgid": "", "msgstr": ""}, ""
        for zeile in block.splitlines():
            if m := re.match(r'(?:(msgid|msgstr) )?"(.*)"$', zeile):
                feld = m[1] or feld
                teile[feld] += re.sub(r"\\(.)", lambda z: ZEICHEN.get(z[1], z[1]), m[2])
        if teile["msgid"] and teile["msgstr"] and not re.search(r"^#,.*fuzzy", block, re.M):
            ergebnis[teile["msgid"]] = teile["msgstr"]
    return ergebnis


KENNUNG = geltende()


def _(text):
    return texte(KENNUNG).get(text, text)


def N_(text):
    """Nur ein Merkzeichen: Dieser Text wird erst beim Anzeigen übersetzt."""
    return text


def mehrzahl(zahl, eins, viele):
    """mehrzahl(3, "{} Datei", "{} Dateien")"""
    return _(eins if zahl == 1 else viele).format(zahl)


def satz(text, *werte):
    """Ein gespeicherter deutscher Text mit seinen Werten, übersetzt erst beim Anzeigen."""
    return _(text).format(*werte) if werte else _(text)


def paar(was, wert):
    """„Was: Wert“. Im Französischen steht vor dem Doppelpunkt eine geschützte Lücke."""
    return f"{was}{chr(160) if KENNUNG == 'fr' else ''}: {wert}"


def in_ordner(basis, name):
    """Der Unterordner „name“ in der Sprache, in der es ihn schon gibt, sonst in der jetzigen."""
    basis = Path(basis)
    namen = [_(name), name, *(texte(k)[name] for k in SPRACHEN if name in texte(k))]
    return next((basis / n for n in namen if (basis / n).is_dir()), basis / namen[0])


# ------------------------------------------------------------------ Zahlen und Zeiten
def komma(text):
    """Aus 1,234.5 wird im Deutschen und Spanischen 1.234,5 und im Französischen 1 234,5."""
    if KENNUNG == "en":
        return text
    return text.translate(str.maketrans({",": "." if KENNUNG != "fr" else "\u00a0", ".": ","}))


def groesse(b):
    for e in (N_("B"), N_("KB"), N_("MB"), N_("GB")):
        if b < 1000:
            return f"{b:.0f} {_(e)}"
        b /= 1000
    return f"{komma(f'{b:.1f}')} {_('TB')}"


def datum(d):
    return d.strftime(_("%d.%m.%Y"))


def wann(z):
    """„heute um 14:05 Uhr“, „gestern um …“ oder „am 03.02.2026 um …“"""
    tage = (dt.date.today() - z.date()).days
    muster = {0: N_("heute um {} Uhr"), 1: N_("gestern um {} Uhr"), -1: N_("morgen um {} Uhr")}.get(tage)
    return _(muster).format(f"{z:%H:%M}") if muster else _("am {} um {} Uhr").format(datum(z), f"{z:%H:%M}")


def gross(text):
    return text[:1].upper() + text[1:]


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(KENNUNG)
    elif a[0] == "--merken" and (len(a) == 1 or a[1] in ("auto", *SPRACHEN)):
        merken(*a[1:2])
    elif a[0] == "--benutzer" and len(a) == 2:
        print(geltende(a[1]))
    elif a[0] == "--tabelle":
        sys.stdout.write("".join(f"{v}\0{n}\0" for v, n in texte(geltende(*a[1:2])).items()))
    else:
        sys.exit(__doc__)
