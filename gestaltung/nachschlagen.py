#!/usr/bin/env python3
"""Prüft ohne Internet, ob beim Nachschlagen das Richtige bei der KI ankommt. Die Artikel sind erfunden.

Anlass: Auf „Wie hoch ist der Dom?“ kam die Höhe des Kirchenschiffs, weil nur dort wörtlich „hoch“ stand, und eine überlastete Suche galt als „nichts gefunden“.
"""
import importlib.machinery
import importlib.util
import json
import sys
import urllib.parse
from pathlib import Path

sys.dont_write_bytecode = True
DATEIEN = Path(__file__).resolve().parent.parent / "dateien"
sys.path.insert(0, str(DATEIEN))
lader = importlib.machinery.SourceFileLoader("gespraech", str(DATEIEN / "systempflege-gespraech"))
G = importlib.util.module_from_spec(importlib.util.spec_from_loader("gespraech", lader))
lader.exec_module(G)
G.KENNUNG, G.time.sleep = "de", lambda _s: None

DOM = ("Der Musterdom ist eine Kirche in Musterstadt und der Sitz eines Bischofs. Er wurde im Mittelalter begonnen und erst spät vollendet.\n\n== Altar ==\n"
       + "Der Altar im Chor ist ungefähr 2,25 Meter hoch und reich geschnitzt. Das Portal ist 9,30 Meter breit und über 28 Meter hoch.\n" * 6
       + "\n== Maße ==\nDer heutige Dom ist 144,58 Meter lang, 86,25 Meter breit und 69,95 Meter hoch. Seine Turmhöhe beträgt 157,22 Meter und überragt die Stadt.\n")
SEE = "Der Mustersee ist ein See in den Musterbergen und bei Wanderern sehr beliebt. Er liegt zwischen zwei Dörfern."
FAMILIE = "Die Musterfamilie ist ein beliebtes Motiv der Malerei und zeigt Eltern mit ihrem Kind in einer Landschaft."
KIRCHE = "Die Kirche der Musterfamilie steht in Musterstadt. Sie ist mit einer Höhe von 172 Metern das höchste Gebäude der Gegend."
SEITEN = {"Musterdom": (DOM, ""), "Mustersee": (SEE, '<table class="wikitable infobox"><tr><th colspan="2">Mustersee</th></tr><tr><td><a href="#">Fläche</a></td><td>56,36 km²<sup>[1]</sup></td></tr>'
                                                '<tr><td>Maximale Tiefe</td><td>127,8&nbsp;m<style>.x{}</style></td></tr></table><table><tr><td>Tiefe</td><td>999 m</td></tr></table>'),
          "Musterfamilie": (FAMILIE, ""), "Kirche der Musterfamilie": (KIRCHE, ""), "Musterturm": (KIRCHE.replace("Kirche der Musterfamilie", "Musterturm"), ""),
          "Musterpark (Musterstadt)": (FAMILIE, ""), "Musterlohn": ("Der Musterlohn ist der kleinste erlaubte Lohn im Musterland. Er gilt fast überall.\n\n== Höhe ==\nDer Musterlohn liegt seit Januar bei 13,90 Euro in der Stunde.", ""),
          "Marktkirche": (FAMILIE, ""), "Marktkirche (Altdorf)": ("Die Marktkirche steht in Altdorf und ist 50 Meter hoch. Sie ist innen schlicht und hell.", ""),
          "Große Kirche am Markt": ("Die Große Kirche am Markt, auch Marktkirche genannt, steht in Neustadt. Ihr Turm ist 132 Meter hoch und ein Wahrzeichen der Stadt.", ""),
          "Engelspfeiler (Kathedrale von Musterstadt)": (FAMILIE, ""), "Kathedrale Unserer Lieben Frau von Musterstadt": (KIRCHE, "")}
ueberlastet = 0


def holen(adresse, *_a, **_k):
    global ueberlastet
    was = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(adresse).query))
    if ueberlastet:
        ueberlastet -= 1
        antwort = {"error": {"code": "cirrussearch-too-busy-error"}}
    elif "gsrsearch" in was:
        worte = G.namen(was["gsrsearch"])           # wie die echte Suche: zuerst, wo die meisten Wörter vorkommen
        punkte = {t: 2 * len(G.namen(t) & worte) + len(G.namen(SEITEN[t][0]) & worte) for t in SEITEN}
        antwort = {"query": {"pages": [{"title": t, "index": -p} for t, p in punkte.items() if p]}}
    elif was["action"] == "parse":
        antwort = {"parse": {"text": SEITEN[was["page"]][1]}}
    else:
        t = was["titles"]
        antwort = {"query": {"pages": [{"title": t, "fullurl": "x", "extract": SEITEN[t][0]} if t in SEITEN else {"title": t, "missing": True}]}}
    return json.dumps(antwort).encode(), "application/json", "utf-8"


G.holen = holen
fehler = 0


def soll(name, gut):
    global fehler
    if not gut:
        fehler += 1
        print(f"  ✗ {name}")


text, quellen, _weg = G.wikipedia("Musterdom", "Wie hoch ist der Musterdom?")
soll("Höhe des Turms kommt an", "157,22" in text)
text, _q, _weg = G.wikipedia("Mustersee", "Wie tief ist der Mustersee?")
soll("Steckbrief kommt an", "Steckbrief: Maximale Tiefe: 127,8 m\n" in text)
soll("Nur der Kasten zählt als Steckbrief", "999" not in text)
_t, quellen, _weg = G.wikipedia("Musterfamilie", "Wie hoch ist die Musterfamilie?")
soll("Gleichnamiger Artikel ohne Höhe wird übersprungen", quellen[0][0] == "Kirche der Musterfamilie")
_t, quellen, _weg = G.wikipedia("Musterturm (Musterstadt)", "Wie hoch ist der Musterturm in Musterstadt?")
soll("Musterturm ist nicht Musterpark", quellen[0][0] == "Musterturm")
_t, quellen, _weg = G.wikipedia("Kathedrale von Musterstadt", "Wer hat die Kathedrale von Musterstadt geweiht?")
soll("Der Name zählt mehr als die Klammer", quellen[0][0].startswith("Kathedrale"))
text, quellen, _weg = G.wikipedia("Marktkirche", "Wie hoch ist der Turm der Marktkirche in Neustadt?")
soll("Der Ort in der Frage entscheidet", quellen[0][0] == "Große Kirche am Markt" and "132 Meter" in text)
text, _q, _weg = G.wikipedia("Musterpark", "Wie hoch ist der Musterpark?")
soll("Fehlt der Wert, erfährt die KI das", "Rate nicht" in text)
text, _q, _weg = G.wikipedia("Musterlohn", "Wie hoch ist der Musterlohn?")
soll("„Wie hoch“ fragt nicht immer nach Metern", "13,90 Euro" in text and "Türme" not in text)
for frage in ("What is deep learning?", "Was ist eine tiefe Ohnmacht?", "Wer hat fast alle Rennen gewonnen?", "What is the large intestine?", "Wie viele Menschen starben beim Untergang der Titanic?", "¿Qué es un peso?"):
    soll(f"Keine Frage nach einem Maß: {frage}", not [e for _a, e in G.gemeint(frage) if e])
for frage in ("Wie hoch ist der Dom?", "Welche Höhe hat der Dom?", "How deep is the lake?", "What is the height of the tower?", "¿Cuál es la altura de la torre?", "¿Cuánto mide el río?", "Quelle est la profondeur du lac ?", "Combien d’habitants a Lyon ?"):
    soll(f"Eine Frage nach einem Maß: {frage}", [e for _a, e in G.gemeint(frage) if e])
ueberlastet = 2
text, _q, _weg = G.wikipedia("Musterdom", "Wie hoch ist der Musterdom?")
soll("Überlastung: noch einmal versuchen", "157,22" in text)
ueberlastet = 99
try:
    G.wikipedia("Musterdom", "Wie hoch ist der Musterdom?")
    soll("Überlastung: sagen statt schweigen", False)
except OSError:
    pass
sys.exit(1 if fehler else 0)
