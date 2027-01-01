"""Frag Wichtel auf Deutsch. Nur Daten, der Ablauf steht in systempflege-helfer.

Alle Muster treffen auf Kleinbuchstaben ohne Satzzeichen, Umlaute sind ausgeschrieben (ERSATZ). Reihenfolge:
Erinnerung, NIE, VORHER, Einstellungen, NACHHER, Öffnen, Suchen. Die erste Regel mit einem Ergebnis gilt.
Eine Regel ist (Muster, außer wenn, Aktion, Wert). Wert ist ein Text oder eine Liste aus (Wert, Muster[, außer wenn]), bei der
wieder das erste passende gilt. Besondere Muster: None passt immer, "?" bei einer Frage. MENGE ist die genannte Prozentzahl.
"""
MENGE = "<menge>"
ERSATZ = (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"))
FRAGE = r"^(ist|sind|hat|haben|laeuft|laufen|wann|bin|kann|gibt|wie|warum|wieso|was|wer|welche\w*)\b"
HOEFLICH = r"^(bitte )?(kannst|koenntest|wuerdest|magst) (du|mal|bitte)\b"          # Das ist trotz Fragezeichen keine Frage
PROZENT = r"\b(\d{1,3}) ?(?:%|prozent)|\b(?:auf|helligkeit|lautstaerke) (\d{1,3})\b"
HAELFTE = r"\bhaelfte\b|\bhalbe\w*\b"
AUS = r"\b(aus|ab|weg|nicht|kein\w*|ohne|beend\w*|stopp?\w*|deaktivier\w*|abschalt\w*|ausschalt\w*|ausmach\w*)\b"

KAPUTT = r"\b(geht|funktioniert|klappt|findet|verbindet)\b.*\bnicht\b|\bspinnt\b"

# ---- Erinnerungen
STUNDE = "stunde"
ZAHLWORTE = {"einer": 1, "einem": 1, "ein": 1, "eine": 1, "zwei": 2, "drei": 3, "vier": 4, "fuenf": 5, "sechs": 6, "sieben": 7, "acht": 8, "neun": 9, "zehn": 10,
             "zwoelf": 12, "fuenfzehn": 15, "zwanzig": 20, "dreissig": 30, "vierzig": 40, "fuenfundvierzig": 45, "sechzig": 60, "neunzig": 90}
ZEITWORTE = {"halb": -30, "viertel nach": 15, "viertel vor": -15}
ERINNERN = r"\b(erinner\w*|weck\w*|bescheid|timer|wecker|muss|nicht vergessen)\b"
ERINNERN_OHNE_ZEIT = r"\b(erinner\w*|weck mich|wecker|timer)\b"
FESTE_DAUER = [(r"\bin (?:einer )?halben ?stunde\b", 30), (r"\bin (?:einer )?dreiviertel ?stunde\b", 45), (r"\bin (?:einer )?viertel ?stunde\b", 15),
               (r"\bin (?:einer )?(?:anderthalb|eineinhalb) stunden\b", 90)]
DAUER = r"\b(?:in|auf|fuer) (?P<zahl>\w+) ?(?:(?P<minuten>min\w*)|stunden?|std|h)\b"
UHRZEIT = r"\b(?:morgen (?:frueh |mittag |abend )?)?um (?:(?P<wort>halb|viertel nach|viertel vor) )?(?P<stunde>\d{1,2})(?::(?P<minute>\d\d))? ?(?:uhr)?(?: ?(?P<minute2>\d\d)\b)?(?: morgen\b)?"
MORGEN = r"\bmorgen\b"
ERINNERUNG_KUERZEN = [
    (r"\b(erinner\w*|weck\w*|sag|gib)( mich| mir| uns)?\b( bitte)?( bescheid)?|\bbescheid( sagen| geben)?\b|\b(stell\w*|mach\w*) (mir )?(bitte )?(einen? )?(wecker|timer)\b"
     r"|^\W*(ich )?muss (ich )?|\bmuss ich\b|\bbitte\b"),
    r"^[\s,.:;-]*(daran,?\s*)?(dass ich|dass|ans?|an die|an den|an das|zu[mr]?|fuer|für)?\s+"]

# ---- Was Wichtel grundsätzlich nicht tut. Die Antworten stehen in systempflege-helfer unter NEIN.
NIE = [
    ("wichtel", r"\b(entfern|deinstallier|loesch|werd)\w* (den |dich )?wichtel\b|\bwichtel (wieder )?(entfern|deinstallier|loesch|los)"),
    ("loeschen", r"\b(loesch|vernicht|formatier|ueberschreib|zerstoer|leer\w* (den|die|das|mein)|schmeiss|wirf)"),
    ("programme", r"\b(deinstallier|installier)|\b(entfern|wirf)\w* (das programm|die app)"),
    ("geld", r"\b(ueberweis|bezahl|kauf|bestell|buch(e|en)?\b)"),
    ("nachrichten", r"\b(antwort\w*|schick\w*|sende\w*|verschick\w*|maile|twitter\w*|poste\w*)|\bschreib(?!tisch)\w* (?!mir)(meine|an|ein|dem|der|den|herr|frau|papa|mama)|\bruf\w*\b.* an$"),
    ("schutz", r"\b(firewall|virenscanner|virenschutz|updates?|schutz)\b.*\b(aus|ab|weg|deaktivier\w*|abschalt\w*|ausschalt\w*)\b|\b(deaktivier|abschalt)\w*.*(firewall|schutz|update)"),
    ("neustart", r"\b(fahr\w*|schalt\w*|mach\w*|starte?)\b.*\b(rechner|computer|pc|laptop|system)\b.*\b(aus|herunter|runter|neu)\b|\bneustart\w*|\bherunterfahr\w*"),
]

# ---- Aktionen
VORHER = [
    (r"^(hilfe|hilf mir( mal| bitte)?|help|anleitung|was (kannst|machst) du( alles| so)*|wer bist du|was kann (ich|man) (hier |dich |dir |alles )*(sagen|fragen|tun|machen|schreiben)"
     r"|wie (geht|funktioniert|bedient man) (das|das hier|wichtel))$", None, "hilfe_zeigen", ""),
    (r"\b(sperr\w*|verriegel\w*)\b|\bschliess\w* .*\bab\b|\babschliessen\b", r"entsperr|\b(app|seite|website|kinder)\b", "bildschirm_sperren", ""),
    (r"\b(beleg\w*|rechnung\w*|quittung\w*|brief\w*|unterlagen)\b.*\b(ab(zu)?leg\w*|ablage|sortier\w*|einsortier\w*|aufraeum\w*|umbenenn\w*)\b|^(die |meine )?belege$",
     None, "belege_zeigen", ""),
    (r"\b(fest)?platte\b.*\b(voll|frei|platz)|\bspeicherplatz|\b(wenig|kein\w*|viel|mehr|genug|ganzer|ganze) (speicher|platz)\b|\bspeicher\b.*\b(voll|frei|weg|hin|belegt)\b"
     r"|\bplatte laeuft ueber\b", None, "speicherplatz_zeigen", ""),
    (r"\b(vir(us|en)\w*|trojaner|malware|schadsoftware|schadprogramm\w*)\b|\b(datei\w*|rechner|computer|alles|download\w*)\b.*\bscann\w*|\bscann?\w*.*\b(datei\w*|rechner|computer|alles|download\w*)\b",
     r"\b(letzte\w*|wann)\b", "virenpruefung_starten", ""),
    (r"\b(backup|datensicherung|sicherung)\b|^(jetzt |bitte )*sichern( bitte| jetzt)*$|\bsicher\w* .*\b(daten|dateien|sachen|dokumente|fotos|alles)\b"
     r"|\b(daten|dateien|sachen|dokumente|fotos)\b.*\bsichern?\b", None, "sicherung_starten",
     [(("zustand_zeigen", ""), "?"), (("zustand_zeigen", ""), r"\b(letzte\w*|wann|aktuell|gesichert)\b"), ("", None)]),
    (r"\bbluetooth\b", None, "bluetooth",
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("aus", AUS), ("an", r"\b(an|ein|aktivier\w*|einschalt\w*|anmach\w*|brauche?)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
    (r"\bnicht stoeren\b|\bruhe modus\b", None, "nicht_stoeren", [("aus", r"\b(aus|weg|beend\w*|ab|ausschalt\w*)\b"), ("an", None)]),
    (r"\b(meldung\w*|benachrichtigung\w*|mitteilung\w*|hinweise)\b", None, "nicht_stoeren",
     [("aus", r"\b(wieder|an|ein|zulass\w*|einschalt\w*|erlaub\w*)\b", r"\b(keine|aus|nicht)\b"), ("an", r"\b(keine|aus|nicht|weg|ruhe|stumm|ab|unterdrueck\w*|nerv\w*)\b")]),
    (r"\b(dunkel|dunkl|nacht)(es|er|en|e)? ?(modus|design|mode|aussehen|thema|ansicht)\b|\bdark ?mode\b", None, "dunkles_design", [("aus", AUS), ("an", None)]),
    (r"\b(design|aussehen|modus)\b.* auf hell$|\bhelle?(s|r|n)? ?(modus|design|mode|aussehen|thema|ansicht)\b|\blight ?mode\b", None, "dunkles_design", [("an", AUS), ("aus", None)]),
    (r"^(mach\w*|stell\w*)( mal| bitte| es| alles| hier| wieder)* dunkel$", None, "dunkles_design", "an"),
    (r"^(mach\w*|stell\w*)( mal| bitte| es| alles| hier| wieder)* hell$", None, "dunkles_design", "aus"),
    (r"\b(energie|strom|akku|batterie)\w* ?spar\w*|\bspar\w* .*(strom|energie|akku|batterie)|\b(strom|energie|akku|batterie)\w*\b.* (spar\w*|schon\w*)|\bsparmodus\b"
     r"|\b(nur noch|noch) \d{1,2} ?(%|prozent)|\b(akku|batterie)\b.*\b(haelt|halten|laenger|leer|schwach|schnell)\b|\b(luefter|lueftung)\b.*\b(laut|lauter|leise|leiser|ruhig\w*|nerv\w*)\b", None, "energiemodus", "sparen"),
    (r"\b(volle|maximale|max|hoechste|mehr) (leistung|power|pulle|kraft)|\bhochleistung\w*|\bturbo\b|\bleistungsmodus\b"
     r"|\b(rechner|computer|pc|laptop)\b.*\b(schnell|schneller|flott|flotter)\b", "?", "energiemodus", "leistung"),
    (r"\bausgewogen\w*|\bnormal\w* (energie|leistung|modus|energiemodus)\b|\benergiemodus normal", None, "energiemodus", "ausgewogen"),
    (r"helligkeit\b|\b(bildschirm|monitor|display)\b.*\b(hell\w*|dunkl\w*|dunkel)\b|^(mach\w* |bitte |etwas |mal |es |den bildschirm )*(heller|dunkler)\b", None, "helligkeit",
     [(MENGE, None), ("100", r"\b(ganz|volle?|maximal\w*|max|so) hell\w*|\b(volle|maximale) helligkeit"),
      ("+20", r"\bheller\b|\bzu dunkel\b|\b(erhoeh\w*|hoch|rauf|mehr)\b"), ("-20", r"\bdunkler\b|\b(senk\w*|runter|weniger|zu hell|grell)\b")]),
    (r"\b(ton|sound|laut\w*|leise\w*|stumm\w*|musik|volume|mute)\b", r"\b(lautsprecher|mikro\w*|einstell\w*|laeuft)\b", "lautstaerke",
     [("aus", r"\b(stumm\w*|mute|kein(en)? (ton|sound))\b|\b(ton|sound|musik)\b.*\b(aus|weg|ab)\b"), (MENGE, None), ("100", r"\b(ganz|volle|maximale) laut\w*"),
      ("+15", r"\blauter\b"), ("-15", r"\bleiser\b|\bzu laut\b"), ("an", r"\b(ton|sound)\b.*\b(an|ein|wieder)\b")]),
]

# ---- Hintergrund: eine Farbe statt des Bildes, oder das Bild zurück. FARBEN: zuerst der Name zum Anzeigen, dann weitere Wörter. Die Farbcodes stehen in systempflege-helfer.
HINTERGRUND = r"\w*hintergrund\w*|wallpaper|schreibtisch|desktop"
HINTERGRUND_WORTE = ("hintergrund", "hintergrundbild", "hintergrundfarbe")          # darauf werden Tippfehler zurückgeführt
FARBEN = {"schwarz": "schwarz", "weiss": "weiß", "grau": "grau", "blau": "blau", "gruen": "grün", "rot": "rot", "gelb": "gelb", "orange": "orange", "lila": "lila|violett", "rosa": "rosa",
          "pink": "pink|magenta", "braun": "braun", "tuerkis": "türkis", "beige": "beige|creme|sand", "dunkelgrau": "anthrazit|schiefergrau", "dunkelblau": "marineblau|nachtblau|navy",
          "hellblau": "himmelblau|babyblau", "dunkelrot": "weinrot|bordeaux|bordeauxrot", "dunkelgruen": "tannengrün|waldgrün",
          "hellgruen": "lindgrün|pastellgrün", "petrol": "petrol|petrolblau", "mint": "mint|mintgrün|minze", "oliv": "oliv|olivgrün|khaki", "senf": "senfgelb|senf|ocker"}
FARB_ENDUNGEN = ("", "e", "n", "en", "er", "es", "em")
FARB_VORSILBEN = ("", "hell", "dunkel")
FARBTON = {"hell": "hell{}", "": "{}", "dunkel": "dunkel{}"}
DUNKEL = r"(?:dunkel|dunkle[nrsm]?|dunkler[enms]{0,2}|tief|tiefe[nrsm]?)"
HELL = r"(?:hell|helle[nrsm]?|heller[enms]{0,2}|pastell|zarte[nrsm]?|blasse[nrsm]?)"
FARBMUSTER = rf"(?:(?:(?P<dunkel>{DUNKEL})|(?P<hell>{HELL})) ?)?(?P<farbe>FARBWORTE)"
FARBE_NICHT = (r"(?:\b(?:kein\w*|nicht|statt|anstatt|anstelle|von|vom|weder|ohne|hat|habe?|ist|war|wird|wurde|bleibt)|\bweder .* noch)"
               r"(?: (?:mehr|so|ganz|sehr|ein\w*|de[rmns]|das|die|jetzt|ploetzlich|gerade|nur|immer|zu|farbe|in|hintergrund))* $")     # steht das direkt vor der Farbe, ist sie nicht gewünscht
FARBE_IST = r"^ (?:nicht|ist|war|wird|wurde|bleibt|geworden|weg)\b"                       # danach auch, außer jemand sagt „ich möchte, dass …“
WUNSCH = r"\b(?:mach\w*|stell\w*|einstell\w*|setz\w*|nimm|moecht\w*|will|wuerd\w*|haett\w*|gern\w*|lieber|bitte|aender\w*|soll\w*|faerb\w*|gib|brauch\w*|wuensch\w*|dass|damit)\b"
FARBE_FUELL = r"farbe|aber|richtig|flaeche|farben|farbig\w*|farbton|ton|einfach|komplett|ganz|sehr|etwas|ein|sein|so|wird|waere|es|ist"
BILDWORT = r"\b(?:bild(?:er|ern|es|s)?|foto\w*|motiv\w*|aufnahme|\w*verlauf|muster)\b"
ERSETZEN = r"\b(?:ersetz\w*|(?:um|aus)?tausch\w*)\b"                # „ersetze das Bild durch Grau“: Das Bild soll gehen
BILD_WEG = (r"\b(?:entfern\w*|loesch\w*)(?: bitte| mal)?(?: das| den| mein\w*| diese[sn])? (?:hintergrund(?:bild)?|wallpaper)\b|\b(?:hintergrundbild|wallpaper)(?: bitte)? (?:loeschen|entfernen)\b")
OHNE_BILD = (r"\b(?:kein\w*|ohne|nicht|statt\w*|anstatt|anstelle)(?: \w+){0,2} (?:\w*hintergrundbild\w*|bild(?:er|ern|es|s)?|foto\w*|motiv\w*|wallpaper)\b"
             r"|\b(?:\w*hintergrundbild\w*|bild|foto|motiv|wallpaper)\b.*\b(?:weg\w*|raus|aus(?! (?:de[rmn]|mein\w*|ein\w*)\b)|entfern\w*|ausschalt\w*|ausblend\w*|abschalt\w*|deaktivier\w*|ausmach\w*|loswerden)\b"
             r"|\bweg mit (?:\w+ )?\w*bild\b|\beinfarbig\w*\b|\bhintergrund (?:weg|aus|entfernen)$")
BILD_ZURUECK = (r"\b(?:\w*bild|foto|wallpaper|hintergrund)\b(?!.*\b(?:aender|wechs|ander)).*\b(?:zurueck\w*|wieder\w*)\b"
                r"|\b(?:wieder|zurueck|alte[nrsm]?|vorherig\w*|frueher\w*|urspruenglich\w*)\b(?!.*\b(?:aender|wechs|ander)).*\b(?:\w*bild|foto|wallpaper|hintergrund)\b")
DESIGN = r"\b(?:modus|design|mode|thema|ansicht|aussehen)\b"
KANN_FRAGE = r"^(?:kann|koennte|koennen|geht|darf) (?:ich|man|wir|der|mein\w*|das|es)\b"

EINSTELLEN = r"\b(stell\w*|einstell\w*|einricht\w*|aender\w*|verbind\w*|koppel\w*|umstell\w*|langsam|zu schnell|klein|gross|kleiner|groesser|geht nicht|funktioniert nicht|hinzufueg\w*)\b"
KOPPELN = (r"\b(verbind\w*|koppel\w*)\b", r"\b(kopfhoerer\w*|headset|lautsprecher|maus|tastatur|handy)\b")
SEITEN = {r"wlan|wifi|w lan|funknetz|internet": "wlan", r"netzwerk|lan|vpn": "netzwerk", r"bluetooth": "bluetooth", r"drucker|drucken|scanner": "drucker",
          r"bildschirm|monitor|display|aufloesung|schrift(groesse)?|skalierung": "bildschirm", r"ton|klang|sound|lautsprecher|mikrofon|mikro|kopfhoerer": "ton",
          r"maus|touchpad|mauszeiger|zeiger": "maus", r"tastatur|tastenkuerzel|tasten": "tastatur", r"\w*hintergrund\w*|wallpaper": "hintergrund",
          r"passwort|kennwort|benutzer|konto|konten": "benutzer", r"barrierefrei\w*|vorlesen|lupe|bedienungshilfe\w*": "bedienungshilfen"}
NACHHER = [
    (r"^(alles|laeuft alles|ist alles)( so)? (ok|okay|gut|klar|in ordnung|sicher|rund|aktuell)\b|\bwie geht\w* .*\b(rechner|computer|pc|system|dir)\b|^(status|zustand|ueberblick)$"
     r"|\b(update\w*|aktualisier\w*)\b|\bauf dem neuesten stand\b|\b(rechner|computer|pc|system)\b.*\b(in ordnung|sicher|geschuetzt|okay|aktuell)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = (r"^(?:bitte )?(?:oeffne?|starte?|start)(?: bitte| mal| mir)?(?: das programm| die app| den| die| das)? (?P<a>.+)$"
           r"|^(?:bitte )?mach\w*(?: bitte| mal| mir)*(?: den| die| das)? (?P<b>.+) auf$")
EINSTELLUNGEN = r"(?:{0}|)(?: )?einstellungen?|einstellungen? (?:fuer |vom |von )?(?:den |die |das )?(?:{0})"        # {0} ist ein Muster aus SEITEN
EINSTELLUNGEN_ALLEIN = "einstellungen"
PROGRAMMARTEN = {"browser": "x-scheme-handler/https", "internet": "x-scheme-handler/https", "mail": "x-scheme-handler/mailto", "email": "x-scheme-handler/mailto",
                 "e mail": "x-scheme-handler/mailto", "mails": "x-scheme-handler/mailto", "emails": "x-scheme-handler/mailto",
                 "dateien": "inode/directory", "dateimanager": "inode/directory", "explorer": "inode/directory", "ordner": "inode/directory"}
SUCHEN = r"^(wo (ist|sind|liegt|liegen|finde ich|hab\w* ich|steht|stehen)|find\w*|such\w*|zeig\w* mir)\b|^ich (finde?|suche?)\b"
FUELLWORTE = """ich mir mich mein meine meinen meinem meiner du bitte mal doch noch einmal den die das der dem des ein eine einen einem einer von vom zu zum zur fuer mit ueber
und oder in im am an auf aus bei nach hab habe haben hat ist sind liegt liegen war wo wie was wann welche welcher welches finde findest find such suche suchen zeig zeige gib
datei dateien ordner dokument dokumente alles alle allen thema namens letzte letzten letzter letztes monat monats woche wochen jahr heute gestern neue neuen neueste neuesten
mach schnell gerade eigentlich denn nur hin gespeichert abgelegt abgespeichert unterlagen irgendwo wieder kannst koenntest wuerdest moechte will brauche brauch nicht mehr"""
