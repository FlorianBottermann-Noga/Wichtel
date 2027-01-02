#!/usr/bin/env python3
"""texte.py – hält die Übersetzungen in dateien/sprachen/*.po auf dem Stand des Codes.

  python3 gestaltung/texte.py             neue Texte eintragen (leer), verschwundene entfernen, Fundstellen auffrischen
  python3 gestaltung/texte.py --pruefen   nur prüfen: Ist alles übersetzt, stimmen Platzhalter und Schreibweise? (für pruefen.sh)

Im Code stehen alle Texte auf Deutsch. Gesammelt werden sie aus Python (_, N_, mehrzahl, in_ordner, gut, hinweis, schlecht), Bash
(t, ok, warn, sag, tut, schritt, ende, log und die Beschreibungen abgeschalteter Dienste) und programme.json.
"""
import ast
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "dateien"))
from sprache import ORDNER, SPRACHEN      # noqa: E402

KOPF = {"en": "Englisch", "es": "Spanisch", "fr": "Französisch"}
RUFE = {"_": (0,), "N_": (0,), "gut": (0,), "hinweis": (0,), "schlecht": (0,), "mehrzahl": (1, 2), "in_ordner": (1,)}
BASH = re.compile(r'(?<![\w$.-])(?:(?:t|ok|warn|sag|tut|schritt|ende|log|zeile) +|(?:dienst_aus|paket_weg|berichte_aus|aus) +[\w@.-]+ +|konf \w+ +\S+ +)"((?:[^"\\]|\\.)*)"')
FELDER = ("titel", "hinweis", "name", "text", "loescht", "auch_text", "start_titel", "start_text")


def aus_python(pfad, melde):
    for n in ast.walk(ast.parse(pfad.read_text())):
        if not isinstance(n, ast.Call) or not isinstance(n.func, ast.Name) or n.func.id not in RUFE:
            continue
        for stelle in RUFE[n.func.id]:
            if stelle < len(n.args):
                a = n.args[stelle]
                for teil in (a.body, a.orelse) if isinstance(a, ast.IfExp) else (a,):
                    while isinstance(teil, ast.IfExp):
                        if isinstance(teil.body, ast.Constant):
                            yield teil.body.value, n.lineno
                        teil = teil.orelse
                    if isinstance(teil, ast.Constant) and isinstance(teil.value, str):
                        yield teil.value, n.lineno
                    elif isinstance(teil, ast.JoinedStr):
                        melde(f"{pfad.name}:{n.lineno}: Werte gehören in .format(), nicht in den Text")
                if isinstance(a, ast.Call) and isinstance(a.func, ast.Attribute) and isinstance(a.func.value, ast.Dict):        # _({…}.get(rc, "…"))
                    for w in [*a.func.value.values, *a.args[1:]]:
                        if isinstance(w, ast.Constant):
                            yield w.value, n.lineno


def aus_bash(pfad, melde):
    for nr, zeile in enumerate(pfad.read_text().splitlines(), 1):
        if zeile.lstrip().startswith("#"):
            continue
        for m in BASH.finditer(zeile):
            text = re.sub(r"\\(.)", r"\1", m[1])
            if text in ("$1", "$2", "$3", "$@", "%s") or not re.search(r"[A-Za-zÄÖÜäöü]{2}", re.sub(r"\$\w+|%s", "", text)):
                continue
            if "$" in text or "`" in text:
                melde(f"{pfad.name}:{nr}: Werte gehören als %s hinter den Text: {text[:60]}")
            else:
                yield text, nr


def sammeln(melde):
    """{Text: [Fundstellen]} in der Reihenfolge der Dateien"""
    alle = {}
    dateien = [WURZEL / "einrichten.sh", WURZEL / "lib/root-einrichtung.sh", WURZEL / "lib/benutzer-einrichtung.sh", *sorted((WURZEL / "dateien").iterdir())]
    for pfad in dateien:
        if not pfad.is_file():
            continue
        if pfad.name == "programme.json":
            liste = json.loads(pfad.read_text())
            funde = ((e[f], 0) for e in (*liste["bereiche"], *liste["programme"]) for f in FELDER if f in e)
        else:
            anfang = pfad.read_bytes()[:60]
            funde = (aus_python(pfad, melde) if b"python3" in anfang.split(b"\n")[0] else
                     aus_bash(pfad, melde) if b"bash" in anfang.split(b"\n")[0] else ())
        for text, zeile in funde:
            stelle = str(pfad.relative_to(WURZEL)) + (f":{zeile}" if zeile else "")
            alle.setdefault(text, []).append(stelle)
    alle.pop("%d.%m.%Y", None)
    return {**{"%d.%m.%Y": ["dateien/sprache.py"]}, **alle}


def maskiert(text):
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t")


def lesen(kennung):
    """Wie sprache.texte, nur mit den leeren und unfertigen Einträgen"""
    ergebnis, pfad = {}, ORDNER / f"{kennung}.po"
    for block in pfad.read_text().split("\n\n") if pfad.is_file() else []:
        teile, feld = {"msgid": "", "msgstr": ""}, ""
        for zeile in block.splitlines():
            if m := re.match(r'(?:(msgid|msgstr) )?"(.*)"$', zeile):
                feld = m[1] or feld
                teile[feld] += re.sub(r"\\(.)", lambda z: {"n": "\n", "t": "\t"}.get(z[1], z[1]), m[2])
        if teile["msgid"]:
            ergebnis[teile["msgid"]] = "" if re.search(r"^#,.*fuzzy", block, re.M) else teile["msgstr"]
    return ergebnis


def schreiben(kennung, alle, uebersetzt):
    zeilen = [f"# Wichtel auf {KOPF[kennung]}. Der deutsche Text (msgid) steht genau so im Code, hier wird nur msgstr geändert.\n"
              f"# Neue Texte trägt gestaltung/texte.py ein, geprüft wird mit: bash pruefen.sh\n"
              f'msgid ""\nmsgstr ""\n"Project-Id-Version: Wichtel\\n"\n"Language: {kennung}\\n"\n"MIME-Version: 1.0\\n"\n'
              '"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"']
    for text, stellen in alle.items():
        art = "#, c-format\n" if "%s" in text else "#, python-brace-format\n" if "{}" in text else ""
        orte = sorted({s.split(":")[0].removeprefix("dateien/") for s in stellen})
        zeilen.append(f'#: {" ".join(orte)}\n{art}msgid "{maskiert(text)}"\nmsgstr "{maskiert(uebersetzt.get(text, ""))}"')
    ORDNER.mkdir(exist_ok=True)
    (ORDNER / f"{kennung}.po").write_text("\n\n".join(zeilen) + "\n")


def pruefen(alle, melde):
    bash = {t for t, stellen in alle.items() if any(re.search(r"\.sh:|-(update|virenscan|energie|autostart|entfernen|status|verwalten):|dokument-als-pdf:", s) for s in stellen)}
    for t in alle:
        if re.search(r" [–—] ", t):
            melde(f"de: Gedankenstrich: {t[:70]}")
    for k in KOPF:
        da = lesen(k)
        for t in da:
            if t not in alle:
                melde(f"{k}: steht nicht mehr im Code: {t[:70]}")
        for t in alle:
            u = da.get(t)
            if not u:
                melde(f"{k}: fehlt: {t[:70]}")
                continue
            for zeichen in ("{}", "%s", "\n"):
                if t.count(zeichen) != u.count(zeichen):
                    melde(f"{k}: {zeichen!r} kommt nicht gleich oft vor: {t[:70]}")
            if t in bash and "%s" in t and "%" in re.sub("%s|%%", "", u):
                melde(f"{k}: einzelnes % muss %% sein: {t[:70]}")
            if re.search(r"[–—]", u):
                melde(f"{k}: Gedankenstrich: {u[:70]}")
            if t[-1:] in ".:?…" and u[-1:] != t[-1:]:
                melde(f"{k}: endet anders: {u[-40:]}")
            if k == "fr" and re.search(r"\w [:;?!»]|« |[^\s\u00a0\u202f/\d][:;?!](?=\s|$)", u):
                melde(f"fr: vor : ; ? ! und in « » gehört ein geschütztes Leerzeichen: {u[:70]}")
            if t.startswith("Ubuntu Pro:") and not u.startswith("Ubuntu Pro"):
                melde(f"{k}: muss mit „Ubuntu Pro“ beginnen: {u[:50]}")


if __name__ == "__main__":
    fehler = []
    texte = sammeln(fehler.append)
    if sys.argv[1:] == ["--pruefen"]:
        pruefen(texte, fehler.append)
    elif not sys.argv[1:]:
        for kennung in KOPF:
            alt = lesen(kennung)
            schreiben(kennung, texte, alt)
            print(f"{SPRACHEN[kennung]}: {len(texte)} Texte, {sum(not alt.get(t) for t in texte)} noch zu übersetzen")
    else:
        sys.exit(__doc__)
    print(*fehler[:30], sep="\n", end="\n" * bool(fehler))
    sys.exit(bool(fehler))
