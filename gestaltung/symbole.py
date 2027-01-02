#!/usr/bin/env python3
"""symbole.py – alle Symbole von Wichtel aus einem Satz. Erzeugt dateien/symbole/*.svg.

  pip install picosvg && python3 gestaltung/symbole.py

Regeln (wie in Alias): 24er-Raster, Inhalt zwischen 3,5 und 20,5, eine einzige Strichstärke, runde
Enden und Ecken, Radien 2–3, keine Flächen (einzige Ausnahme: Punkte), keine eigene Farbe. GTK färbt nur
Flächen um, deshalb werden die Linien hier in Umrisse verwandelt. Gezeichnet wird nur in dieser Datei.
"""
from math import cos, pi, sin
from pathlib import Path

from picosvg.svg import SVG

ZIEL = Path(__file__).resolve().parent.parent / "dateien/symbole"


def p(*wege):
    return "".join(f'<path d="{w}"/>' for w in wege)


def kreis(x, y, r):     # aus 16 Bögen, sonst werden kleine Kreise beim Umwandeln eckig
    ecken = [(x + r * cos(pi * i / 8), y + r * sin(pi * i / 8)) for i in range(16)]
    return p("M%.4f %.4f" % ecken[0] + "".join(f"A{r} {r} 0 0 1 %.4f %.4f" % e for e in ecken[1:]) + f"A{r} {r} 0 0 1 %.4f %.4fZ" % ecken[0])


def rechteck(x, y, b, h, r):
    return f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="{r}"/>'


def punkt(x, y, r=1.15):
    return f'<circle class="fill" cx="{x}" cy="{y}" r="{r}"/>'


MAPPE = ("M3.5 7.5a2 2 0 0 1 2-2h3.17a2 2 0 0 1 1.42.59l1.32 1.32a2 2 0 0 0 1.42.59h5.67a2 2 0 0 1 2 2v7.5a2 2 0 0 1-2 2h-13"
         "a2 2 0 0 1-2-2Z")
ZAHNRAD = ("M10.32 5.72L10.67 3.6A8.5 8.5 0 0 1 13.33 3.6L13.68 5.72A6.5 6.5 0 0 1 15.25 6.37L17 5.12A8.5 8.5 0 0 1 18.88 7L17.63 8.75"
           "A6.5 6.5 0 0 1 18.28 10.32L20.4 10.67A8.5 8.5 0 0 1 20.4 13.33L18.28 13.68A6.5 6.5 0 0 1 17.63 15.25L18.88 17"
           "A8.5 8.5 0 0 1 17 18.88L15.25 17.63A6.5 6.5 0 0 1 13.68 18.28L13.33 20.4A8.5 8.5 0 0 1 10.67 20.4L10.32 18.28"
           "A6.5 6.5 0 0 1 8.75 17.63L7 18.88A8.5 8.5 0 0 1 5.12 17L6.37 15.25A6.5 6.5 0 0 1 5.72 13.68L3.6 13.33"
           "A8.5 8.5 0 0 1 3.6 10.67L5.72 10.32A6.5 6.5 0 0 1 6.37 8.75L5.12 7A8.5 8.5 0 0 1 7 5.12L8.75 6.37A6.5 6.5 0 0 1 10.32 5.72Z")

# Der Wichtel: Zipfelmütze, Nase, Schnurrbart, Bart. In der Leiste ohne Nase, dafür ist dort kein Platz.
_KOPF = p("M6 11.4C6.9 7.1 9 4.2 13.2 3.55c1.2-.2 2.1.4 2.1 1.25 0 .85-.75 1.35-1.65 1.5 2.3 1 3.75 2.7 4.35 5.1-4-.95-8-.95-12 0Z",
          "M6.9 11.3c-.9 4.4.9 7.5 5.1 9.2 4.2-1.7 6-4.8 5.1-9.2")
WICHTEL = _KOPF + kreis(12, 13.6, 1.35) + p("M12 15.6c-.9 1.15-2.5 1.15-3.3.1M12 15.6c.9 1.15 2.5 1.15 3.3.1")
WICHTEL_KLEIN = _KOPF + p("M12 14.4c-.8 1.5-2.7 1.7-3.9.5M12 14.4c.8 1.5 2.7 1.7 3.9.5")

SYMBOLE = {
    # aus dem Satz von Alias
    "zahnrad": p(ZAHNRAD) + kreis(12, 12, 2.75),
    "archiv": rechteck(3.5, 4.5, 17, 4.5, 1.5) + p("M5 9v8.5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V9", "M10 13h4"),
    "mappe": p(MAPPE),
    "mappe-plus": p(MAPPE, "M12 10.75v5M9.5 13.25h5"),
    "papierkorb": p("M4.5 7h15", "M9.5 7V5.5a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1V7", "M6.5 7l.8 11.1a2 2 0 0 0 2 1.9h5.4a2 2 0 0 0 2-1.9l.8-11.1",
                    "M10 11v5M14 11v5"),
    "zurueckholen": p("M8.5 5 4.5 9l4 4", "M4.5 9h9.25a5.25 5.25 0 0 1 0 10.5H10"),
    "pfeil": p("m7 14.5 5-5 5 5"),
    "extern": p("M13.5 4.5h6v6", "M19.5 4.5 11 13", "M18 13.5v4a2 2 0 0 1-2 2H6.5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"),
    "bildschirm": rechteck(3.5, 4.5, 17, 12, 2.5) + p("M12 16.5v3.5M8.5 20h7"),
    "dokument": p("M13.5 3.5h-6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2v-10Z", "M13.5 3.5v3a2 2 0 0 0 2 2h3", "M8.5 13h7M8.5 16.5h4.5"),
    "schild": p("M12 3.5c2.2 1.45 4.5 2.25 7 2.45v5.3c0 4.35-2.85 7.6-7 9.25-4.15-1.65-7-4.9-7-9.25v-5.3c2.5-.2 4.8-1 7-2.45Z", "m9 12.25 2.1 2.1L15.25 10"),
    "neu-laden": p("M19 12a7 7 0 1 1-2.05-4.95L19 9", "M19 4.5V9h-4.5"),
    "schloss": rechteck(5, 10.5, 14, 10, 2.5) + p("M8.5 10.5v-3a3.5 3.5 0 0 1 7 0v3"),
    # nach denselben Regeln dazu gezeichnet
    "blitz": p("M13.3 3.5 5.7 12.9a.6.6 0 0 0 .47.98h4.98l-.95 6.62 7.95-9.5a.6.6 0 0 0-.46-.98h-5.24Z"),
    "tacho": p("M5.3 18a8.5 8.5 0 1 1 13.4 0", "M12 12.7V8") + kreis(12, 14.2, 1.5),
    "blatt": p("M19.8 4.2c-9.3-.3-14.8 3-14.8 9a5.8 5.8 0 0 0 6 5.8c6.5 0 9.3-5.8 8.8-14.8Z", "M3.8 20.2c2-4.4 5.2-7.5 9.7-9.7"),
    "wolke": p("M7.5 18.5a4 4 0 0 1-.55-7.96 5.5 5.5 0 0 1 10.5-.84 4.45 4.45 0 0 1-.45 8.8Z"),
    "festplatte": rechteck(3.5, 12.5, 17, 7, 2.5) + p("M4.2 13.4 6.5 6.3a2 2 0 0 1 1.9-1.3h7.2a2 2 0 0 1 1.9 1.3l2.3 7.1") + punkt(16.75, 16),
    "prozessor": rechteck(6.5, 6.5, 11, 11, 2.5) + rechteck(10, 10, 4, 4, 1)
    + p("M9.5 3.5v3M14.5 3.5v3M9.5 17.5v3M14.5 17.5v3M3.5 9.5h3M3.5 14.5h3M17.5 9.5h3M17.5 14.5h3"),
    "mond": p("M19.7 14.1A8.3 8.3 0 1 1 9.9 4.3a6.7 6.7 0 0 0 9.8 9.8Z"),
    "einschalten": p("M7.6 6.6a7.5 7.5 0 1 0 8.8 0", "M12 3.75v7.5"),
    "gespraech": p("M12 4.5c4.7 0 8.5 3.1 8.5 7s-3.8 7-8.5 7c-1 0-1.95-.14-2.85-.4L5 20l.9-3.5c-1.5-1.25-2.4-3-2.4-5 0-3.9 3.8-7 8.5-7Z")
    + punkt(8.5, 11.5, 1) + punkt(12, 11.5, 1) + punkt(15.5, 11.5, 1),
    "brief": rechteck(3.5, 5.5, 17, 13, 2.5) + p("m4.4 7 6.35 5.1a2 2 0 0 0 2.5 0L19.6 7"),
    "telefon": p("M6 3.9h2.5a1.3 1.3 0 0 1 1.25.95l.75 2.7a1.3 1.3 0 0 1-.35 1.27L8.8 10.15a12 12 0 0 0 5.05 5.05l1.33-1.35"
                 "a1.3 1.3 0 0 1 1.27-.35l2.7.75a1.3 1.3 0 0 1 .95 1.25V18a2.1 2.1 0 0 1-2.25 2.1C10.3 19.6 4.4 13.7 3.9 6.15A2.1 2.1 0 0 1 6 3.9Z"),
    "programme": rechteck(4, 4, 6.5, 6.5, 1.75) + rechteck(13.5, 4, 6.5, 6.5, 1.75)
    + rechteck(4, 13.5, 6.5, 6.5, 1.75) + rechteck(13.5, 13.5, 6.5, 6.5, 1.75),
    "lupe": kreis(10.75, 10.75, 6) + p("m15.25 15.25 4.5 4.5"),
    "ton": p("M4.5 9.75h3l4.25-3.5v11.5l-4.25-3.5h-3Z", "M15 9.5a3.75 3.75 0 0 1 0 5", "M17.5 7a7.25 7.25 0 0 1 0 10"),
    "bluetooth": p("m7.25 8.25 9.5 7.5L12 20V4l4.75 4.25-9.5 7.5"),
    "los": p("M5 12h14", "m13 6 6 6-6 6"),
    "haken": kreis(12, 12, 8.5) + p("m8.2 12.3 2.6 2.6 5-5.5"),
    "hinweis": kreis(12, 12, 8.5) + p("M12 11.25v4.75") + punkt(12, 8.1, 1),
    "achtung": p("M10.6 4.9 3.7 17.1a1.6 1.6 0 0 0 1.4 2.4h13.8a1.6 1.6 0 0 0 1.4-2.4L13.4 4.9a1.6 1.6 0 0 0-2.8 0Z", "M12 9.75v4") + punkt(12, 16.4, 1),
    "uhr": kreis(12, 12, 8.5) + p("M12 7.25V12l3.25 2"),
    "hilfe": kreis(12, 12, 8.5) + p("M9.6 9.7a2.45 2.45 0 1 1 3.65 2.15c-.8.45-1.25.95-1.25 1.75") + punkt(12, 16.2, 1),
    "drucker": p("M7.5 8.5v-3a1.5 1.5 0 0 1 1.5-1.5h6a1.5 1.5 0 0 1 1.5 1.5v3", "M7.5 16.5h-2a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2")
    + rechteck(7.5, 13.5, 9, 6.5, 1.5) + punkt(17, 11.25, 0.95),
    "kopieren": rechteck(8.5, 8.5, 11.5, 11.5, 2.5) + p("M15.5 8.5v-2.5a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v7.5a2 2 0 0 0 2 2h2.5"),
    "sprache": kreis(12, 12, 8.5) + p("M3.5 12h17", "M12 3.5c2.4 2.3 3.6 5.2 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.2-3.6-8.5s1.2-6.2 3.6-8.5Z"),
    "paravent": p("M9 20V7.2a3 3 0 0 1 6 0V20", "M9 20l-4.5-1.75V9c0-1.4.9-2.2 2-2.1.9.1 1.8.8 2.5 1.6", "m15 20 4.5-1.75V9c0-1.4-.9-2.2-2-2.1-.9.1-1.8.8-2.5 1.6"),
    "browser": rechteck(3.5, 4.5, 17, 15, 2.5) + p("M3.5 9.25h17") + punkt(6.6, 6.9, 0.9) + punkt(9.4, 6.9, 0.9),
    "zweig": kreis(7, 6, 2.25) + kreis(7, 18, 2.25) + kreis(17, 8, 2.25) + p("M7 8.25v7.5", "M17 10.25c0 3.2-3.4 3.75-6.2 3.75-2.3 0-3.8.6-3.8 1.75"),
    "code": p("m8 7.5-4.5 4.5L8 16.5", "m16 7.5 4.5 4.5-4.5 4.5", "m13.75 5-3.5 14"),
    "zeilen": p("M4.5 7h15M4.5 12h10M4.5 17h6.5"),
    "plus": p("M12 5v14M5 12h14"),
    "hoch": p("M12 19V5", "m6 11 6-6 6 6"),
    "stopp": rechteck(6, 6, 12, 12, 2.5),
    "klammer": p("M7 8.75v6.75a5 5 0 0 0 10 0V7.25a3.25 3.25 0 0 0-6.5 0v8a1.5 1.5 0 0 0 3 0V8.75"),
    "buero": p("M13.5 3.5h-6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2v-10Z", "M13.5 3.5v3a2 2 0 0 0 2 2h3", "M9 17v-2.5M12 17v-5M15 17v-3.5"),
    "stift": p("M4.5 19.5l.95-4L16.1 4.85a1.9 1.9 0 0 1 2.7 0l.35.35a1.9 1.9 0 0 1 0 2.7L8.5 18.55Z", "m14 7 3 3"),
    "handy": rechteck(7, 3.5, 10, 17, 2.5) + p("M10.75 17.25h2.5"),
    "tauschen": p("M4.5 8.5h14", "m15 5 3.5 3.5L15 12", "M19.5 15.5h-14", "M9 12l-3.5 3.5L9 19"),
    "bild": rechteck(3.5, 4.5, 17, 15, 2.5) + kreis(8.75, 9.5, 1.6) + p("m4.25 17.75 4.4-4a2 2 0 0 1 2.65-.05l1.9 1.6 1.9-1.75a2 2 0 0 1 2.7 0l2.4 2.2"),
    "pinsel": p("M9.6 13.1 18 4.7a1.35 1.35 0 0 1 1.9 1.9l-8.4 8.4", "M9.6 13.1a3.1 3.1 0 0 1 1.9 1.9c.5 2.9-2.6 5-7 4.5 1.5-.9 1.3-2 1.5-3.4a3.2 3.2 0 0 1 3.6-3Z"),
    "kurve": rechteck(3.5, 15.5, 4.5, 4.5, 1) + rechteck(16, 15.5, 4.5, 4.5, 1) + p("M5.75 15.5c0-4.9 2.4-8.5 6.25-8.5s6.25 3.6 6.25 8.5", "M4.5 7h15") + punkt(4.5, 7, 1) + punkt(19.5, 7, 1),
    "abspielen": rechteck(3.5, 4.5, 17, 15, 2.5) + p("M10 9.1v5.8a.5.5 0 0 0 .76.43l4.7-2.9a.5.5 0 0 0 0-.86l-4.7-2.9a.5.5 0 0 0-.76.43Z"),
    "kaefig": p("M5.5 18.75V12.5a6.5 6.5 0 0 1 13 0v6.25", "M4 18.75h16", "M9.5 6.5v12.25M14.5 6.5v12.25", "M12 6V3.75"),
    "schluessel": kreis(8, 16, 4) + p("m10.9 13.1 8.6-8.6", "m16 8 2.75 2.75"),
    "idee": p("M9.5 17.25v-1.2a5.75 5.75 0 1 1 5 0v1.2Z", "M10.25 20.25h3.5"),
    "pin": p("M9 4.5h6l-.75 5.25 3 3v1.5H6.75v-1.5l3-3Z", "M12 14.25v5.25"),
    "buch": p("M5 18.25V6a2.5 2.5 0 0 1 2.5-2.5H19v13H7a2 2 0 0 0 0 4h12v-4", "M9.5 7.5h5.5"),
    "leiste": rechteck(3.5, 4.5, 17, 15, 2.5) + p("M8.75 4.5v15") + punkt(6.1, 8, 0.9) + punkt(6.1, 11.25, 0.9) + punkt(6.1, 14.5, 0.9),
    "fenster": rechteck(3.5, 7.5, 12.5, 11, 2.5) + p("M7.5 7.5V7A2.5 2.5 0 0 1 10 4.5h8A2.5 2.5 0 0 1 20.5 7v6a2.5 2.5 0 0 1-2.5 2.5h-2", "M3.5 11.25H16"),
    "maus": rechteck(6.5, 3.5, 11, 17, 5.5) + p("M12 7.25v3.25"),
    "tastatur": rechteck(3.5, 6.5, 17, 11, 2.5) + punkt(7.25, 10.25, 0.9) + punkt(10.4, 10.25, 0.9) + punkt(13.6, 10.25, 0.9) + punkt(16.75, 10.25, 0.9) + p("M8.5 14h7"),
    "meldung": p("M6.5 16V10.75a5.5 5.5 0 0 1 11 0V16", "M4.75 16h14.5", "M10.25 19a1.9 1.9 0 0 0 3.5 0", "M12 5.25V3.75"),
    "usb": rechteck(7.5, 9.5, 9, 11, 2.25) + p("M9.5 9.5V4.5a1 1 0 0 1 1-1h3a1 1 0 0 1 1 1v5", "M12 13.25v3.5"),
    "wlan": p("M3.75 9.75a12 12 0 0 1 16.5 0", "M6.75 13a7.6 7.6 0 0 1 10.5 0", "M9.6 16a3.5 3.5 0 0 1 4.8 0") + punkt(12, 18.9, 1.1),
    "mensch": kreis(12, 5.4, 1.9) + p("M5.25 9.25c2.1.7 4.35 1.05 6.75 1.05s4.65-.35 6.75-1.05", "M9.9 10.2v3.9L8.25 20.5", "M14.1 10.2v3.9l1.65 6.4", "M9.9 14.1h4.2"),
    "werkstatt": p("M14.6 4.6a4.25 4.25 0 0 1 5.3 5.3l-9 9-4.4 1.6a1 1 0 0 1-1.3-1.3l1.6-4.4Z", "m13.2 6 4.8 4.8"),
}
GROSS = ("blitz", "tacho", "blatt")       # stehen groß auf den Tasten und bekommen eine feinere Linie
FEIN = 40                                 # rechnet vergrößert, das macht die Kanten genauer


def umrisse(inhalt, strich, groesse=1.0):
    """Linien in Flächen umwandeln; groesse vergrößert die Zeichnung um die Mitte."""
    inhalt = inhalt.replace('class="fill"', 'fill="#000" stroke="none"')
    s = SVG.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {24 * FEIN} {24 * FEIN}">'
                       f'<g transform="scale({FEIN}) translate(12 12) scale({groesse}) translate(-12 -12)" fill="none" stroke="#000" '
                       f'stroke-width="{strich}" stroke-linecap="round" stroke-linejoin="round">{inhalt}</g></svg>').topicosvg()
    wege = "".join(f'<path d="{f.as_path().round_floats(1).d}"/>' for f in s.shapes())
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 {24 * FEIN} {24 * FEIN}">{wege}</svg>\n'


if __name__ == "__main__":
    ZIEL.mkdir(parents=True, exist_ok=True)
    for alt in ZIEL.glob("*.svg"):
        alt.unlink()
    for name, inhalt in SYMBOLE.items():
        (ZIEL / f"wichtel-{name}-symbolic.svg").write_text(umrisse(inhalt, 1.35 if name in GROSS else 1.6))
    # Das Zeichen: fein für Startmenü, Dock und Fenster, kräftig und randfüllend für die Leiste
    (ZIEL / "de.systempflege.Zeichen-symbolic.svg").write_text(umrisse(WICHTEL, 1.05, 1.18))
    (ZIEL / "de.systempflege.App-symbolic.svg").write_text(umrisse(WICHTEL_KLEIN, 1.4, 1.28))
    print(len(list(ZIEL.glob("*.svg"))), "Symbole erzeugt")
