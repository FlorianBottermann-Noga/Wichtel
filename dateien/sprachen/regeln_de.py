"""Frag Wichtel auf Deutsch. Nur Daten, der Ablauf steht in systempflege-helfer.

Alle Muster treffen auf Kleinbuchstaben ohne Satzzeichen, Umlaute sind ausgeschrieben (ERSATZ). Reihenfolge:
Erinnerung, NIE, VORHER, Einstellungen, NACHHER, Öffnen, Suchen. Die erste Regel mit einem Ergebnis gilt.
Eine Regel ist (Muster, außer wenn, Aktion, Wert). Wert ist ein Text oder eine Liste aus (Wert, Muster[, außer wenn]), bei der
wieder das erste passende gilt. Besondere Muster: None passt immer, "?" bei einer Frage. MENGE ist die genannte Prozentzahl.
"""
MENGE = "<menge>"
ERSATZ = (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"))
KURZFORMEN = {}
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
UPDATEN = (r"\b(such\w*|hol\w*|lad\w*|spiel\w*|installier\w*|mach\w*|start\w*|zieh\w*)\b.*\b(updates?|aktualisierung\w*)\b|\b(updates?|aktualisierung\w*) (?:jetzt |bitte |mal )*(suchen|holen|laden|einspielen|installieren|machen|starten|ziehen)\b"
           r"|^(?:bitte |jetzt )*(aktualisier\w*|update) (?:jetzt |bitte |mal )*(den |das |mein\w* )?(rechner|computer|pc|laptop|system|ubuntu|alles|alle programme)\b|\b(rechner|computer|pc|laptop|system|ubuntu|alles) (?:jetzt |bitte |mal )*(aktualisieren|updaten)\b")
NIE = [
    ("wichtel", r"\b(entfern|deinstallier|loesch|werd)\w* (den |dich )?wichtel\b|\bwichtel (wieder )?(entfern|deinstallier|loesch|los)"),
    ("loeschen", r"\b(loesch|vernicht|formatier|ueberschreib|zerstoer|leer\w* (den|die|das|mein)|schmeiss|wirf)"),
    ("programme", r"\b(deinstallier|installier)|\b(entfern|wirf)\w* (das programm|die app)"),
    ("geld", r"\b(ueberweis|bezahl|kauf|bestell|buch(e|en)?\b)"),
    ("nachrichten", r"\b(antwort\w*|schick\w*|sende\w*|verschick\w*|maile|twitter\w*|poste\w*)|\bschreib(?!tisch)\w* (?!mir)(meine|an|ein|dem|der|den|herr|frau|papa|mama)|\bruf\w*\b.* an$"),
    ("schutz", r"\b(firewall|virenscanner|virenschutz|updates?|schutz)\b.*\b(aus|ab|weg|deaktivier\w*|abschalt\w*|ausschalt\w*)\b|\b(deaktivier|abschalt)\w*.*(firewall|schutz|update)"),
]

# ---- Aktionen
VORHER = [
    (r"^(hilfe|hilf mir( mal| bitte)?|help|anleitung|was (kannst|machst) du( alles| so)*|wer bist du|was kann (ich|man) (hier |dich |dir |alles )*(sagen|fragen|tun|machen|schreiben)"
     r"|wie (geht|funktioniert|bedient man) (das|das hier|wichtel))$", None, "hilfe_zeigen", ""),
    (r"\b(sperr(?!bild)\w*|verriegel\w*)\b|\bschliess\w* .*\bab\b|\babschliessen\b", r"entsperr|\b(app|seite|website|kinder)\b", "bildschirm_sperren", ""),
    (r"\b(beleg\w*|rechnung\w*|quittung\w*|brief\w*|unterlagen)\b.*\b(ab(zu)?leg\w*|ablage|sortier\w*|einsortier\w*|aufraeum\w*|umbenenn\w*)\b|^(die |meine )?belege$",
     None, "belege_zeigen", ""),
    (r"\b(fest)?platte\b.*\b(voll|frei|platz)|\bspeicherplatz|\b(wenig|kein\w*|viel|mehr|genug|ganzer|ganze) (speicher|platz)\b|\bspeicher\b.*\b(voll|frei|weg|hin|belegt)\b"
     r"|\bplatte laeuft ueber\b|\b(was|welche[rs]?|wer)\b.*\b(platz|speicher)\b", r"\b(symbol\w*|leiste\w*|fenster\w*|nehm\w*|nimmt) .*\bplatz\b", "speicherplatz_zeigen", ""),
    (r"\b(vir(us|en)\w*|trojaner|malware|schadsoftware|schadprogramm\w*)\b|\b(datei\w*|rechner|computer|alles|download\w*)\b.*\bscann\w*|\bscann?\w*.*\b(datei\w*|rechner|computer|alles|download\w*)\b",
     r"\b(letzte\w*|wann)\b", "virenpruefung_starten", ""),
    (r"\b(backup|datensicherung|sicherung)\b|^(jetzt |bitte )*sichern( bitte| jetzt)*$|\bsicher\w* .*\b(daten|dateien|sachen|dokumente|fotos|alles)\b"
     r"|\b(daten|dateien|sachen|dokumente|fotos)\b.*\bsichern?\b", None, "sicherung_starten",
     [(("zustand_zeigen", ""), "?"), (("zustand_zeigen", ""), r"\b(letzte\w*|wann|aktuell|gesichert)\b"), ("", None)]),
    (r"\bbluetooth\b", None, "bluetooth",
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("an", r"\bist (?:immer |schon wieder |gerade |leider )?aus\b"), ("aus", AUS), ("an", r"\b(an|ein|aktivier\w*|einschalt\w*|anmach\w*|brauche?)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
    (r"\bnicht stoeren\b|\bruhe modus\b", None, "nicht_stoeren", [("aus", r"\b(aus|weg|beend\w*|ab|ausschalt\w*)\b"), ("an", None)]),
    (r"\b(meldung\w*|benachrichtigung\w*|mitteilung\w*|hinweise)\b", None, "nicht_stoeren",
     [("aus", r"\b(wieder|an|ein|zulass\w*|einschalt\w*|erlaub\w*)\b", r"\b(keine|aus|nicht)\b"), ("an", r"\b(keine|aus|nicht|weg|ruhe|stumm|ab|unterdrueck\w*|nerv\w*)\b")]),
    (r"\b(dunkel|dunkl|nacht)(es|er|en|e)? ?(modus|design|mode|aussehen|thema|ansicht)\b|\bdark ?mode\b", None, "dunkles_design", [("aus", AUS), ("an", None)]),
    (r"\b(design|aussehen|modus)\b.* auf hell$|\bhelle?(s|r|n)? ?(modus|design|mode|aussehen|thema|ansicht)\b|\blight ?mode\b", None, "dunkles_design", [("an", AUS), ("aus", None)]),
    (r"^(mach\w*|stell\w*)( mal| bitte| es| alles| hier| wieder)* dunkel$|\balles (ist |soll |wird )?dunkel\b(?!er)", r"\bbildschirm\b|\b(zu|nicht|warum|ploetzlich) ", "dunkles_design", "an"),
    (r"^(mach\w*|stell\w*)( mal| bitte| es| alles| hier| wieder)* hell$|\balles (?:ist |soll |wird |wieder )*hell\b", None, "dunkles_design", "aus"),
    (r"\b(energie|strom|akku|batterie)\w* ?spar\w*|\bspar\w* .*(strom|energie|akku|batterie)|\b(strom|energie|akku|batterie)\w*\b.* (spar\w*|schon\w*)|\bsparmodus\b"
     r"|\b(nur noch|noch) \d{1,2} ?(%|prozent)|\b(akku|batterie)\b.*\b(haelt|halten|laenger|leer|schwach|schnell)\b|\b(luefter|lueftung)\b.*\b(laut|lauter|leise|leiser|ruhig\w*|nerv\w*)\b", None, "energiemodus", "sparen"),
    (r"\b(volle|maximale|max|hoechste|mehr) (leistung|power|pulle|kraft)|\bhochleistung\w*|\bturbo\b|\bleistungsmodus\b"
     r"|\b(rechner|computer|pc|laptop)\b.*\b(schnell|schneller|flott|flotter)\b", "?", "energiemodus", "leistung"),
    (r"\bausgewogen\w*|\bnormal\w* (energie|leistung|modus|energiemodus)\b|\benergiemodus normal", None, "energiemodus", "ausgewogen"),
    (r"helligkeit\b|\b(bildschirm|monitor|display)\b.*\b(hell\w*|dunkl\w*|dunkel)\b|^(mach\w* |bitte |etwas |mal |es |den bildschirm )*(heller|dunkler)\b", None, "helligkeit",
     [(MENGE, None), ("100", r"\b(ganz|volle?|maximal\w*|max|so) hell\w*|\b(volle|maximale) helligkeit"),
      ("+20", r"\bheller\b|\bzu dunkel\b|\b(erhoeh\w*|hoch|rauf|mehr)\b"), ("-20", r"\bdunkler\b|\b(senk\w*|runter|weniger|zu hell|grell)\b")]),
    (r"\b(ton|sound|laut\w*|leise\w*|stumm\w*|musik|volume|mute)\b", r"\b(lautsprecher|mikro\w*|einstell\w*|laeuft)\b", "lautstaerke",
     [("aus", r"\b(stumm\w*|mute|kein(en)? (ton|sound))\b|\b(ton|sound|musik)\b.*\b(aus|weg|ab|(aus|ab)(schalt|stell|mach)\w*)\b"), (MENGE, None), ("100", r"\b(ganz|volle|maximale) laut\w*"),
      ("+15", r"\blauter\b"), ("-15", r"\bleiser\b|\bzu laut\b"), ("an", r"\b(ton|sound)\b.*\b(an|ein|wieder|(an|ein)(schalt|stell|mach)\w*)\b")]),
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
          r"passwort|kennwort|benutzer|benutzerkonto|benutzerkonten": "benutzer", r"barrierefrei\w*|vorlesen|lupe|bedienungshilfe\w*": "bedienungshilfen",
          r"energie|akku|strom": "energie", r"benachrichtigungen|meldungen": "meldungen", r"datenschutz|privatsphaere|standort|kamera": "privatsphaere", r"online ?konten|konto|konten": "konten",
          r"programm\w*|apps?|anwendungen|standardprogramme": "programme", r"suche|such": "suche", r"fenster|arbeitsflaechen?|multitasking": "fenster", r"schreibtisch|desktop|dock|leiste": "schreibtisch",
          r"datum|uhrzeit|uhr|zeitzone|datums?|zeit": "datum", r"sprache|sprach|region|laender": "sprache", r"info|rechner|geraete?|rechnername": "rechner", r"fernzugriff|remote ?desktop|fernsteuerung": "fernzugriff",
          r"freigaben?": "freigaben", r"farbprofile?|farbmanagement": "farben", r"stift|grafiktablett|zeichentablett|wacom": "stift"}
NACHHER = [
    (r"^(alles|laeuft alles|ist alles)( so)? (ok|okay|gut|klar|in ordnung|sicher|rund|aktuell)\b|\bwie geht\w* .*\b(rechner|computer|pc|system|dir)\b|^(status|zustand|ueberblick)$"
     r"|\b(update\w*|aktualisier\w*)\b|\bauf dem neuesten stand\b|\b(rechner|computer|pc|system)\b.*\b(in ordnung|sicher|geschuetzt|okay|aktuell)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = (r"^(?:bitte )?(?:oeffne?|starte?|start)(?: bitte| mal| mir)?(?: das programm| die app| den| die| das)? (?P<a>.+?)(?: bitte| mal| jetzt| fuer mich)*$"
           r"|^(?:bitte )?mach\w*(?: bitte| mal| mir)*(?: den| die| das)? (?P<b>.+) auf$")
OEFFNEN_AUCH = (r"^(?:(?:bitte|kannst du|koenntest du|ich (?:will|moechte|wuerde gerne?)|mal|mir|jetzt|schnell) )*(?:das programm |die app |den |die |das |mein\w* )?"
                r"(?!(?:rechner|computer|pc|laptop)\b)(?P<a>\w+(?: \w+){0,2}?)(?: bitte| mal| jetzt| fuer mich)* (?:oeffnen|starten|aufmachen|aufrufen)(?: bitte)?$")        # „Terminal öffnen“, nur wenn es das Programm gibt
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

# ---- Der Katalog. Woran man erkennt, wovon die Rede ist. Die Namen stehen in systempflege-aktionen unter „begriffe“.
BEGRIFFE = {
    # Orte und Dinge
    "leiste": r"seitenleiste\w*|dock\w*|(?<!obere )(?<!oberen )(?<!oberer )leisten?|taskleiste\w*|startleiste\w*|programmleiste\w*|symbolleiste\w*|anwendungsleiste\w*|launcher\w*|linke[nr]? (?:rand|seite)|links (?:am rand|in der leiste)|starter(?:leiste)?",
    "obere_leiste": r"obere[nr]? leiste|leiste oben|kopfleiste|statusleiste|menueleiste|panel|oben (?:rechts|links|in der leiste|im bildschirm)|neben der uhr",
    "schreibtisch": r"schreibtisch\w*|desktop\w*|arbeitsoberflaeche|startbildschirm",
    "laufwerk": r"datentraeger\w*|laufwerk(?!e?s?\w*netz)\w*|festplatten?\w*|platten?|partition\w*|volumes?|usb ?sticks?|usb|usb geraet\w*|sticks?|speicherkarten?|externe\w* (?:platte|geraet)\w*",
    "netzlaufwerk": r"netzlaufwerk\w*|netzwerklaufwerk\w*|nas|netzwerkordner|freigaben?|serverlaufwerk\w*",
    "papierkorb": r"papierkorb\w*|muelleimer|abfalleimer|muell|tonne",
    "persoenlich": r"persoenliche[nrms]? ordner|ordner mit (?:meinem|dem eigenen|meinem eigenen) namen|home ?(?:ordner|verzeichnis)?|mein(?:en|em)? (?:eigene[nrm]? )?ordner|benutzerordner|heimverzeichnis|persoenlicher",
    "symbole": r"\w*symbole?n?|(?:so viel|lauter|das ganze|zu viel)? ?(?:zeugs?|krams?|kruemel|sachen)|(?:her)?um ?lieg\w*|liegt (?:\w+ ){0,4}(?:he)?rum|icons?|bildchen|piktogramme?|zeichen|knoepfe",
    "programme": r"programme?n?|apps?|anwendung\w*|software",
    "fenster": r"fenstern?|fensters",
    "dialog": r"dialoge?n?|dialogfenster\w*|unterfenster\w*",
    "arbeitsflaeche": r"arbeitsflaechen?\w*|arbeitsbereiche?n?|workspaces?|virtuelle\w* (?:desktops?|schreibtische?)",
    "bildschirm": r"bildschirme?n?s?|monitore?n?s?|displays?|screens?",
    "hauptbildschirm": r"haupt(?:bildschirm|monitor)\w*|ersten? (?:bildschirm|monitor)|(?:nur|blos) (?:auf )?(?:einem|dem ersten) (?:bildschirm|monitor)",
    "programmknopf": r"(?:apps|anwendungen|programme) anzeigen|(?:knopf|symbol|schalter|taste|button|icon)\w* (?:fuer |mit )?(?:den |die |das )?(?:alle[nr]? )?(?:apps?|programme?n?|anwendungen)|(?:app|programm)(?:uebersicht|starter|raster|menue)s?\w*|alle programme knopf|startmenue\w*|neun punkte|punkteknopf",
    "zaehler": r"(?:rote?[nrs]?|gruene?[nrs]?|kleine?[nrs]?)? ?(?:zahl|zahlen|nummern?|zaehler|ziffern?)(?: an| auf| bei| ueber)?(?= (?:den|dem|am|der|an|in|auf|bei|ueber))|ungelesen\w*|zaehler|anzahl (?:der )?(?:neue[nr] )?(?:meldungen|nachrichten)|badges?",
    "wackeln": r"wackel\w*|zappel\w*|huepf\w*|zitter\w*|ruettel\w*",
    "name": r"name[ns]?|namentlich|beschriftung\w*|dateiname[ns]?|alphabet\w*",
    "uhr": r"\w*uhr\w*|uhrzeit\w*|zeitanzeige",
    "sekunden": r"sekunden?\w*",
    "minuten": r"minuten?|min",
    "wochentag": r"wochentage?\w*|(?:name des )?tag(?:es)? der woche",
    "datum": r"datums?|aenderungsdatum|datumsanzeige",
    "kalenderwoche": r"kalenderwochen?\w*|wochennummern?|wochenzahl\w*|kws?",
    "woche_beginnt": r"(?:beginn\w*|faengt|start\w*) (?:\w+ ){0,2}woche|woche\w* (?:\w+ ){0,3}(?:beginn\w*|start\w*|anfang\w*|anfaengt)|(?:beginn\w*|erste[nr]? tag|start\w*) (?:der |die )?woche|wochen(?:beginn|anfang|start)",
    "zeitzone": r"zeitzonen?|ortszeit",
    "akku": r"akkus?\w*|batterien?\w*",
    "prozent": r"prozent\w*|%",
    "heisse_ecke": r"(?:links oben|oben links)\b.{0,15}\becke|ecke links oben|heisse[nr]? ecken?|hot ?corners?|aktive[nr]? ecken?(?: oben links| links oben)?|ecken? oben links|linke[nr]? oberen? ecke|obere[nr]? linken? ecke",
    "akzentfarbe": r"akzentfarbe\w*|(?:farbe|farbton|farben) (?:von |fuer |der |fuer die |von den |bei den )?(?:knoepfen?|schaltern?|schaltflaechen|ordnern?|symbolen?|auswahl|hervorhebung\w*|markierung\w*)|(?:knoepfe|schalter|ordner|ordnersymbole|hervorhebungen|systemfarbe|designfarbe)(?= .*\b(?:farbe|farbig|blau|rot|gruen|lila|violett|orange|gelb|pink|rosa|braun|tuerkis|grau)\w*)|systemfarbe|designfarbe|themenfarbe",
    "farbe": r"\w*farben?|farbig\w*|farbton",
    "animation": r"animation\w*|animiert\w*|bewegung(?:en|seffekte)?|effekte?n?|uebergaenge|uebergang|zappelei|fenstereffekte",
    "schrift": r"schrift\w*|texte?|buchstaben?|text(?:groesse|en)|lesbar\w*|lesen",
    "unleserlich": r"(?:kann|koennen) .*(?:kaum|nicht|schlecht|schwer) (?:mehr )?(?:lesen|entziffern|erkennen)|unleserlich|zu klein (?:zum|um zu|geschrieben)|schlecht lesbar|nicht lesbar",
    "terminal": r"terminals?|konsole|kommandozeile",
    "glaettung": r"glaett\w*|antialias\w*|kantenglaett\w*|pixelig\w*|ausgefranst|geglaettet\w*|verwaschen",
    "mauszeiger": r"(?:maus)?zeigers?|mauszeiger\w*|cursor|mauspfeil\w*|pfeil(?:chens?|s)?(?! (?:nach|taste))|maus ?cursor",
    "kontrast": r"\w*kontrast\w*|(?:schlecht|schwer|kaum|nicht) (?:\w+ ){0,5}unterscheid\w*",
    "nachtlicht": r"nacht ?licht\w*|blau(?:licht|lichtfilter|filter)\w*|nachtmodus (?:der|fuer die) augen|waermere[ns]? (?:farben|licht)|gelbliche\w* (?:licht|bildschirm)|augenschonend\w* (?:licht|farben)?|weniger blau\w*|f ?lux|redshift",
    "waermeres_licht": r"(?:bildschirm|display|monitor|anzeige) (?:\w+ ){0,4}(?:gelb|gelblich|orange|roetlich)(?! machen)|(?:bildschirm|licht|display|farben)\w* (?:\w+ ){0,3}(?:waermer\w*|gelblicher|zu blau|so blau|zu kalt)|waermere\w* (?:licht|farben|bildschirm)",
    "waerme": r"warm|waermer\w*|kaelter\w*|roetlich\w*|farbtemperatur|gelber|gelblicher|orangener",
    "zeitplan": r"(?:den )?ganzen tag|tagsueber|rund um die uhr|immer|sofort|jetzt gleich|sonnenuntergang|sonnenaufgang|zeitplan|auch am tag",
    "abends": r"abends|nachts|sonnenuntergang|automatisch",
    "bildlaufleiste": r"bildlaufleisten?|scroll ?(?:balken|leisten?|bars?)|rollbalken|schieberegler am rand",
    "ausgehen": r"(?:nicht )?(?:mehr )?(?:so (?:schnell|frueh) )?(?:aus(?:geht|gehen|schalten|schaltet)?|abschalten|abschaltet)|geht (?:\w+ ){0,4}aus|schaltet (?:\w+ ){0,5}(?:aus|ab)|abschaltzeit|schwarz",
    "schwarz_werden": r"(?:wird|werden|bleibt) (?:\w+ ){0,4}(?:schwarz|dunkel)|dunkel wird|schwarz wird|bleiben (?:an|hell)|bleib\w* (?:\w+ ){0,3}an\b|anbleib\w*|anlassen",
    "anbleiben": r"(?:nie|nicht|niemals) (?:mehr )?(?:\w+ ){0,3}(?:aus|ausgeh\w*|ausschalt\w*|abschalt\w*|schwarz|ab)|immer an(?:bleib\w*|lassen)?|anbleib\w*|(?:soll|muss|dauerhaft) (?:\w+ ){0,3}an(?:bleiben|lassen)?|geht (?:\w+ ){0,3}aus (?:und )?das (?:stoert|nervt)|dauernd an",
    "abdunkeln": r"wird (?:\w+ ){0,5}(?:immer |von allein |automatisch )dunkler|abdunkel\w*|abgedunkelt|dimm\w*|gedimmt|(?:von allein|automatisch|nach einer weile|ploetzlich|immer wieder|staendig) (?:\w+ ){0,2}(?:dunkler|dunkel)|dunkler wird|wird (?:\w+ ){0,3}dunkler",
    "helligkeit": r"helligkeit\w*|heller|dunkler|(?<=bildschirm )hell",
    "umgebungslicht": r"umgebungslicht|raumlicht|licht im raum|lichtsensor|tageslicht|umgebung",
    "fensterknoepfe": r"(?:fenster)?(?:knoepfe|schaltflaechen|buttons|tasten|knopf|kreuz|x) (?:zum |fuer das |der )?(?:schliessen|minimieren|fenster|verkleinern|maximieren|im fenster)\w*|fenster ?(?:knoepfe|tasten|buttons|schaltflaechen|leiste)|schliessen ?(?:knopf|button|kreuz)|kreuz(?:chen)? (?:zum schliessen)?|knoepfe (?:\w+ ){0,3}(?:fenstern?|fensters)|(?:schliessen|minimieren) und (?:minimieren|maximieren|schliessen)",
    "knopf": r"knopf|knoepfe|button\w*|schaltflaechen?|taste zum",
    "minimieren": r"minimier\w*|ableg\w*|legt? .*\bab|verklein\w*|klein machen|wegklappen|einklappen|runterklappen|verschwinden lassen|strich",
    "maximieren": r"maximier\w*|vergroesser\w*|gross (?:zu )?mach\w*|ganzen? bildschirm|vollbild|grossmachen|viereck|ganz gross",
    "titelleiste": r"titelleisten?|fenstertitel|fensterleiste|titelzeile|(?:oberen? )?rand des fensters|kopf des fensters",
    "einrasten": r"einrast\w*|rasten (?:\w+ ){0,3}ein|andock\w*|kacheln?|anheften am rand|(?:halbe[nr]?|halben) bildschirm\w*|nebeneinander\w*|am (?:bildschirm)?rand (?:einrast\w*|haeng\w*|kleb\w*|andock\w*)|snap\w*|spring(?:t|en) (?:\w+ ){0,3}(?:rand|ecke)|klebt? .*rand",
    "vorschlag": r"vorschlag\w*|vorschlaeg\w*|schlaegt? .*vor|vorschla\w*|andere haelfte",
    "abstand": r"abstand|abstaende|luecken?|zwischenraum|zwischenraeume|rahmen zwischen",
    "fokus": r"fokus\w*|aktivier\w* wenn|ohne klick\w*|folgt? der maus",
    "aktiv": r"aktiv\w*|angewaehlt|ausgewaehlt",
    "nach_vorn": r"(?:nach )?vorne?|in den vordergrund|vordergrund",
    "ueberfahren": r"darueber ?fahr\w*|ueberfahr\w*|darueber|drueber|ohne (?:zu )?klick\w*|mit der maus drueber",
    "super": r"super ?(?:taste)?|windows ?taste|wintaste|win",
    "tab_taste": r"alt ?(?:und|\+|plus)? ?tab\w*|alt ?\+ ?tab|tab ?taste|strg tab|fensterwechsler|programmwechsler|beim wechseln",
    # Maus, Touchpad, Tastatur
    "maus": r"maus|maus(?:beschleunig|geschwindig|empfindlich|tempo)\w*|mouse|funkmaus",
    "touchpad": r"touch ?pads?|trackpads?|mauspad|tastfeld|touchfeld|beruehrungsfeld",
    "mausrad": r"maus ?rads?|scroll ?rads?|radl?\b",
    "maustasten_tauschen": r"maustasten (?:\w+ )?(?:ver)?tausch\w*|tausch\w* (?:\w+ ){0,3}maustasten|(?:linke|rechte) (?:und|mit) (?:rechte\w*|linke\w*) maustaste (?:\w+ )?(?:ver)?tausch\w*|maustasten (?:\w+ )?(?:andersrum|umdreh\w*|anders ?herum)|(?:umdreh\w*|dreh\w*) (?:\w+ ){0,3}maustasten(?: um)?",
    "linkshaender": r"linkshaend\w*|links ?haend\w*|mit links|(?:mit )?der (?:linken|anderen) hand|linke hand",
    "rechtshaender": r"rechtshaend\w*|mit der rechten hand|rechte hand",
    "tempo": r"\w*tempo|\w*geschwindigkeit\w*|\w+empfindlichkeit|schnell\w*|langsam\w*|traege|empfindlich\w*|flott\w*|lahm\w*|rast|schleicht",
    "schnell": r"schnell\w*|flott\w*|frueh\w*",
    "langsam": r"langsam\w*|gemaechlich\w*|mehr zeit|lahm\w*",
    "zu_schnell": r"(?:ich bin|bin ich) (?:\w+ )?zu langsam|zu schnell|nicht (?:mehr )?so schnell|zu flott|zu kurz|zu frueh",
    "zu_langsam": r"zu langsam|nicht (?:mehr )?so langsam|zu traege|zu lang\w*|zu lahm|zu spaet",
    "spaeter": r"spaeter|laenger warten",
    "scrollen": r"scroll\w*|blaetter\w*|roll\w*|rauf und runter",
    "richtung": r"richtung\w*|andersrum|anders ?(?:herum|rum)|umgekehrt\w*|umdreh\w*|umkehr\w*|herum",
    "verkehrt": r"verkehrt\w*|falsch ?(?:herum|rum)?|umgekehrt\w*|andersrum|spiegelverkehrt|natuerlich\w*",
    "gewohnt": r"gewohnt\w*|normal\w*|klassisch\w*|wie (?:frueher|immer|vorher)|traditionell\w*",
    "beschleunigung": r"beschleunig\w*|mausbeschleunig\w*",
    "doppelklick": r"doppel ?klick\w*|zweimal (?:\w+ )?klick\w*|doppelt klick\w*",
    "einfachklick": r"einfach ?klick\w*|(?:einem|einen|ein) (?:einzigen? |einfachen? )?(?:maus)?klick\w*|(?:einmal|einfach) (?:\w+ )?klick\w*|einzelklick",
    "mittelklick": r"mitt(?:el|lere[nr]?) ?(?:klick|maustaste|taste)\w*|(?:maus)?rad ?(?:taste|klick|druck\w*)",
    "einfuegen": r"einfueg\w*|fuegt (?:\w+ ){0,4}ein|kopier\w*|markiert\w*",
    "beide": r"beiden?|gleichzeitig|zusammen|linke und rechte|rechte und linke",
    "finden": r"(?:wieder)?finden|finde (?:\w+ ){0,4}nicht|sehe (?:\w+ )?nicht|suche|verlier\w*|verloren|hervorheb\w*|wo (?:ist|der)|anzeigen mit strg|strg",
    "angeschlossen": r"angeschlossen\w*|angesteckt\w*|(?:wenn|sobald|solange) (?:\w+ ){0,3}maus|mit maus|eingesteckt\w*|verbunden\w*|haengen",
    "tippen": r"tipp\w*(?: (?:\w+ ){0,3}nicht (?:\w+ ){0,2}druecken)?|antipp\w*|beruehr\w*|tap",
    "schreiben": r"schreib(?!tisch|marke)\w*|(?:beim|waehrend des) tippen|handballen|schreibe",
    "rechtsklick": r"rechts ?klick\w*|rechte[nr]? (?:maus)?taste|kontextmenue",
    "zwei_finger": r"zwei fingern?|2 fingern?|beiden fingern|zweifinger\w*",
    "ecke": r"ecken?",
    "rand": r"rand(?:e|es)?|raender",
    "ziehen": r"zieh\w*|drag\w*|verschieb\w*",
    "tastatur": r"tastatur\w*|keyboard\w*",
    "tastaturbelegung": r"tastatur ?(?:belegung|layout|sprache)\w*|tastenbelegung|layouts?|belegung\w*|y und z|z und y|umlaute?",
    "taste": r"tasten?|tastendr\w*|buchstaben?|anschlaeg\w*|anschlag",
    "wiederholen": r"(?:viele|mehrere|lauter) (?:gleiche )?buchstaben|wiederhol\w*|mehrfach|gedrueckt (?:halt\w*|bleib\w*)|gedrueckte\w*|festhalt\w*",
    "schreibmarke": r"schreibmarke\w*|textcursor|eingabemarke|einfuegemarke|cursor|strich (?:beim schreiben|im text)",
    "blinken": r"blink\w*",
    "feststelltaste": r"feststell ?taste\w*|caps ?lock|shift ?lock|grossschreib\w*|grossschreibtaste|umschaltsperre",
    "strg": r"strg|steuerung|control|ctrl",
    "esc": r"esc|escape",
    "compose": r"compose\w*|sonderzeichentaste|taste fuer sonderzeichen",
    "menuetaste": r"menue ?taste",
    "alt_taste": r"alt ?(?:gr|taste)?",
    "ziffernblock": r"ziffernblock\w*|nummernblock\w*|num ?(?:lock|block|taste|pad)|zahlenblock\w*|numerische\w*",
    "taste_e": r"\be\b",
    "nummer": r"\d+x?|\w+fach|zahl|zahlen|nummern?|ein|zwei|drei|vier|fuenf|sechs|sieben|acht|neun|zehn|zwoelf",
    # Ton, Energie, Meldungen
    "ton": r"ton|sound|audio|musik|klang",
    "klang": r"klaenge?|toene?|ton|geraeusche?|gepiepse?|klick ?geraeusch\w*|sounds?|piep\w*|klackern",
    "systemklang": r"ton (?:\w+ ){0,5}(?:meldung|benachrichtigung|ereignis)\w*|(?:geraeusche?|piep\w*|klingel\w*|ton|bimmel\w*) (?:\w+ ){0,4}(?:wenn|sobald|bei) (?:\w+ ){0,3}(?:meldung|nachricht|benachrichtigung)\w*(?: (?:kommt|da ist|erscheint|ankommt|reinkommt))?|system ?(?:klaenge?|toene|sounds|geraeusche)|benachrichtigungs(?:ton|toene|sounds)|warnton|warntoene|hinweiston|hinweistoene|(?:toene|klaenge|sounds|geraeusche|ton|gepiepse|piepen|pling|gebimmel) (?:bei|von|fuer|der|zu) (?:\w+ )?(?:meldung\w*|ereignis\w*|benachrichtigung\w*|fehler\w*|warnung\w*|hinweis\w*)|(?:meldung\w*|benachrichtigung\w*) (?:\w+ ){0,2}(?:ton|toene|klang|geraeusch|sound)|pling\w*|gebimmel|signalton|signaltoene",
    "mikrofon": r"mikro(?:fon|phon)?\w*|mic",
    "stumm": r"stumm\w*|mute\w*",
    "lautstaerke": r"laut\w*|leise\w*|lautstaerke\w*",
    "ueber_100": r"(?:ueber|mehr als) (?:100|hundert) ?(?:%|prozent)?|uebersteuer\w*|noch lauter als|lauter als (?:100|erlaubt|maximal)|verstaerk\w* ueber",
    "ausgang": r"ausgang\w*|ausgaben?|tonausgabe\w*|audioausgabe",
    "lautsprecher": r"lautsprecher\w*|boxen",
    "kopfhoerer": r"kopfhoerer\w*|headset\w*|ohrhoerer\w*",
    "ueber": r"ueber (?:den|die|das|meine?n?)|auf (?:den|die) (?:kopfhoerer|lautsprecher|fernseher|monitor)|kommt (?:aus|ueber)|woher",
    "verbinden": r"verbind\w*|verbunden|koppel\w*|anschliess\w*",
    "ein_aus_taste": r"(?:ein ?aus|ein ?und ?aus|power|an ?aus|netz|einschalt) ?(?:schalter|taste|knopf|button)\w*|(?:taste|knopf) (?:zum|fuer das) (?:ein|aus)schalten|geraetetaste",
    "fragen": r"frag\w*|nachfrag\w*",
    "bereitschaft": r"bereitschaft\w*|stand ?by|energiesparmodus|schlaf\w*|ruhezustand|einschlaf\w*|suspend|ruhemodus",
    "meldung": r"meldung\w*|benachrichtigung\w*|nachrichten? (?:von|aus)|nachrichten(?= (?:\w+ ){0,3}(?:angezeigt|anzeig\w*|erschein\w*|sichtbar|sehen|zeig\w*))|mitteilung\w*|hinweise|notification\w*|popups?",
    "sperrbildschirm": r"sperr ?bildschirm\w*|gesperrt\w* (?:bildschirm|zustand)|wenn (?:\w+ ){0,3}gesperrt|anmeldebildschirm|im gesperrten",
    "spende": r"spenden?\w*",
    "pause": r"(?=augen (?:aus(?:zu)?ruhen|entspannen|schonen))|aus(?:zu)?ruhen|pausen?\w*|unterbrechung\w*",
    "augen": r"augen\w*",
    "bewegen": r"beweg\w*|aufsteh\w*|streck\w*|dehn\w*|rueckenpause",
    "erinnern": r"erinner\w*|bescheid",
    "bildschirmzeit": r"bildschirm ?zeit\w*|nutzungszeit\w*|nutzungsdauer|wie lange ich (?:am|vor)",
    "grenze": r"grenze|begrenz\w*|limit\w*|hoechstens|maximal|beschraenk\w*",
    # Privatsphäre, Dateien
    "zuletzt_benutzt": r"zuletzt (?:\w+ ){0,3}(?:auf ?gemacht|aufgemacht|auf ?hatte|offen|geoeffnet|angesehen)\w*|(?:zuletzt|kuerzlich|letzte[nr]?|juengst) (?:\w+ )?(?:benutzt\w*|verwendet\w*|geoeffnet\w*|benutzen|gebraucht\w*|dateien|dokumente|sachen)|dateiverlauf|verlauf (?:der|von) (?:dateien|dokumente\w*)|datei ?historie|zuletzt verwendet",
    "merken": r"merk\w*|speicher\w*|aufzeichn\w*|protokollier\w*|aufschreib\w*",
    "oft": r"oft|haeufig\w*|meist\w*|nutzung\w*|benutze",
    "tage": r"tage?n?|wochen?|monate?n?",
    "woche": r"(?:eine )?woche",
    "monat": r"(?:einen )?monat",
    "standort": r"standort\w*|ortung\w*|gps|position\w*|aufenthaltsort|wo ich (?:\w+ )?(?:bin|wohne|sitze)|in welcher stadt",
    "kamera": r"kameras?|webcams?|cam",
    "erlauben": r"erlaub\w*|zulass\w*|darf|duerfen|zugriff\w*|zugreif\w*|wieder (?:an|zeigen|einschalten|erlauben)",
    "versteckte_dateien": r"(?:versteckt\w*|unsichtbar\w*|verborgen\w*) (?:\w+ )?(?:dateien|ordner|sachen|elemente)|(?:dateien|ordner) (?:\w+ ){0,2}mit (?:einem )?punkt|punkt ?dateien|hidden files",
    "dateien": r"dateien?|dateimanagers?|explorers?|dateiverwaltung|nautilus|dateifenster|dateibrowser",
    "ordner": r"(?<!persoenlicher )(?<!persoenlichen )ordnern?|ordners|verzeichniss?e?n?|ordner\w*",
    "ordner_neu": r"(?:erstell|anleg|leg|mach|erzeug)\w* (?:\w+ ){0,5}ein\w* (?:neue\w* )?(?:ordner|verzeichnis)|(?:neue[nr]?|erstell\w*|anleg\w*|leg\w*|mach\w*|erzeug\w*|brauche?) (?:mir |bitte |mal )*(?:einen? )?(?:neuen? )?(?:ordner|verzeichnis)|(?:ordner|verzeichnis) (?:\w+ ){1,6}(?:anleg\w*|an(?:legen)?|erstell\w*|erzeug\w*)$",
    "zuerst": r"(?:oben|zuerst) (?:\w+ ){0,5}(?=dateien)|zuerst|oben|vor den|am anfang|ganz oben|erst",
    "ordner_vor": r"ordner (?:[\w.]+ ){0,6}(?:oben|zuerst|vor|am anfang) (?:[\w.]+ ){0,6}dateien",
    "gemischt": r"gemischt\w*|durcheinander|zwischen|alphabetisch gemischt",
    "ansicht_liste": r"listen?(?:ansicht|form|darstellung)?|als liste|tabelle\w*|untereinander",
    "ansicht_symbole": r"symbol ?(?:ansicht|darstellung)|als (?:symbole?|icons?|kacheln|raster|bilder)|rasteransicht|kachelansicht",
    "sortieren": r"sortier\w*|reihenfolge\w*|anordn\w*|geordnet nach|ordne\w* .*nach|nach (?:name\w*|datum|groesse|art|typ)",
    "ordnen": r"geordnet\w*|ordne(?!r)\w*|ordentlich\w*|ordnung|aufgeraeumt|aufraeum\w*|ausgerichtet|ausricht\w*|raster",
    "frei": r"frei|beliebig|wo ich will|selbst anordnen|unordnung",
    "stapel": r"stapel\w*|gestapelt\w*|gruppier\w*|zusammenfass\w*",
    "neueste": r"(?:zuletzt|heute|gestern|gerade|eben) (?:gespeichert|geaendert|angelegt|geladen|heruntergeladen)\w*|neu(?:este|sten?|eren?)\w*|aktuellste\w*|juengste\w*",
    "art": r"art|typ|sorte|dateityp|endung",
    "aufklappen": r"(?:auf|aus)klapp\w*|baum ?(?:ansicht|struktur)?|aufgeklappt",
    "pfad": r"pfade?s?|adresse|dateipfad\w*",
    "adresszeile": r"adress(?:zeile|leiste|feld)|pfadleiste|pfad ?(?:zeile|feld)|adresse eintippen",
    "eintippen": r"eintipp\w*|eingeb\w*|hinschreib\w*|als text|textfeld",
    "vorschaubild": r"vorschau ?bild\w*|miniatur\w*|thumbnails?|vorschau (?:von|der|fuer) (?:\w+ )?(?:bilder\w*|fotos|dateien|dokumenten?|videos)|(?:bilder|fotos|dateien) (?:\w+ ){0,3}vorschau|kleine[nr]? (?:vorschau|bilder der)",
    "anzahl": r"anzahl|(?:mehr|weniger|zu wenige?|zu viele?|noch eine?|weitere|zusaetzliche)(?= (?:arbeitsflaech|arbeitsbereich|virtuell|workspace)\w*)|wie ?viele?|zahl der|(?:dateien|elemente|inhalt) (?:\w+ )?(?:zaehl\w*|gezaehlt)|zaehl\w*",
    "suche": r"suche\w*|suchfeld|suchen|sucht|durchsuch\w*",
    "unterordner": r"unter ?(?:ordner\w*|verzeichnis\w*)|tiefer",
    "genau": r"genau\w*|ausfuehrlich\w*|vollstaendig\w*|mit uhrzeit|detailliert\w*|exakt\w*",
    "einfach": r"einfach\w*|kurz\w*|knapp\w*",
    "verknuepfung": r"verknuepf\w*|links? (?:anleg\w*|erstell\w*)|symlink\w*|shortcuts?",
    "packen": r"(?:ein)?pack(?:en|t|e)?|gepackt\w*|komprimier\w*|archiv(?:format|e)?|zippen",
    "zip": r"zip", "tar": r"tar\w*", "siebenzip": r"7 ?z(?:ip)?|siebenzip",
    "downloads": r"downloads?|download ?ordner|heruntergeladen\w*", "dokumente": r"dokumenten?|dokument\w*ordner|unterlagen", "bilder": r"bilder\w*|fotos?\w*", "musik": r"musik\w*|lieder", "videos": r"videos?\w*|filme",
    "oeffnen": r"oeffn\w*|zeig\w*|aufmach\w*|auf(?= *$)|geh\w* (?:in|zu)|spring\w*",
    "auswerfen": r"auswerf\w*|(?:aus|ab)wirf|wirf .*\baus|sicher (?:entfern\w*|abzieh\w*|herausnehm\w*|trenn\w*)|(?:stick|laufwerk|festplatte|platte|speicherkarte)\w* (?:\w+ ){0,3}(?:abzieh\w*|herausziehen|rausziehen|abmelden|trennen|entnehmen|mitnehm\w*|rausnehm\w*)|aushaeng\w*|abzieh\w*",
    "einstecken": r"einsteck\w*|eingesteckt\w*|anschliess\w*|anschliesse|reinsteck\w*|ansteck\w*|anstecke|einstecke|stecke",
    "eingehaengt": r"ein(?:ge)?haeng\w*|ein(?:ge)?bind\w*|eingebunden\w*|nicht (?:geoeffnet\w*|benutzt\w*|eingehaengt\w*)|mount\w*|gemountet\w*|alle laufwerke|automatisch (?:verbinden|erkennen|einlesen)",
    # Netz, Drucker
    "wlan": r"wlan\w*|wifi|wi fi|w lan|funknetz\w*",
    "passwort": r"passwort\w*|kennwort\w*|schluessel",
    "angaben": r"angaben|daten",
    "flugmodus": r"flug(?:zeug)?modus|flugzeug|aller? funk|funk (?:aus|ab)\w*|offline ?modus",
    "vpn": r"vpn\w*",
    "trennen": r"trenn\w*|getrennt|beend\w*|abbau\w*|ab|aus",
    "einrichten": r"einricht\w*|hinzufueg\w*|neu(?:es)? anleg\w*|konfigurier\w*",
    "drucker": r"\w*drucker\w*",
    "druckauftrag": r"druck(?:en|vorgang)?(?= (?:abbrech|stopp))|druck ?(?:auftrag|auftraege\w*|warteschlange|jobs?|schlange)\w*|was wird gedruckt|drucken .*(?:haengt|klemmt)|ausdrucke? (?:\w+ )?(?:abbrech\w*|stopp\w*)",
    "abbrechen": r"abbrech\w*|brich .*ab|stopp\w*|anhalten|hoer\w* auf|streich\w*|weg|loesch\w*|leer\w*",
    # Barrierefreiheit
    "barrierefrei": r"barriere ?frei\w*|bedienungshilf\w*|eingabehilf\w*|zugangshilf\w*",
    "vorlesen": r"vorlesen (?:\w+ ){0,2}was (?:\w+ ){0,4}steht|vorles\w*|lies .*\bvor|screen ?reader|bildschirm ?(?:leser|vorleser)|sprachausgabe|orca|blind\w*|spricht|stimme",
    "lupe": r"(?:bildschirm)?lupe\w*|vergroesserungsglas|zoom\w*|heranzoom\w*|bildschirmausschnitt",
    "bildschirmtastatur": r"tastatur\b.{0,40}\bauf dem (?:bildschirm|monitor)|bildschirm ?tastatur\w*|tastatur auf dem bildschirm|virtuelle\w* tastatur\w*|mit der maus tippen|touch ?tastatur",
    "schalter_wort": r"schaltern?|(?:fuer )?an und aus|an aus schalter\w*",
    "zeichen": r"zeichen|symbole?n?|formen?|i und o",
    "einrastfunktion": r"einrast ?funktion\w*|sticky ?keys|tasten nacheinander|(?:strg|umschalt|shift|alt) (?:\w+ ){0,4}nacheinander|nicht (?:\w+ ){0,3}gleichzeitig (?:\w+ )?drueck\w*|mit einer hand|einhaendig",
    "traege": r"anschlagverzoegerung|erst nach (?:laengerem|einer weile)|laenger(?:em)? drueck\w*|slow ?keys|verzoeger\w* (?:an)?nehm\w*|versehentlich\w* (?:\w+ ){0,3}(?:tasten|beruehr\w*|anschlaeg\w*)",
    "doppelt": r"doppelt\w*|prell\w*|bounce ?keys|zweimal|zitter\w*|mehrmals",
    "steuern": r"steuer(?!ung)\w*|bedien\w*|beweg\w*",
    "aufblitzen": r"(?:bei (?:\w+ )?(?:warnt\w+|alarmt\w+) )?(?:den )?(?:bildschirm )?(?:auf)?blitz\w*|aufleuchten|blink\w* (?:\w+ ){0,3}(?:statt|warn\w*|ton)|(?:warn\w*|ton) (?:\w+ ){0,3}blink\w*|sichtbare[nr]? (?:alarm|warnung|signal)\w*|gehoerlos\w*|schwerhoerig\w*|optische[nr]? (?:signal|warnung|alarm)\w*",
    "stehenbleiben": r"steh\w* ?bleib\w*|stillhalt\w*|stillsteh\w*|verweil\w*|ohne (?:eine )?(?:taste|druecken|zu druecken)|automatisch (?:\w+ )?klick\w*|schweb\w*",
    "halten": r"halt\w*|lange? (?:druecken|klicken|gedrueckt)|langes? druecken|gedrueckt\w*",
    "klick": r"klick ?geraeusch\w*|klicks?|klicken?|anklick\w*|geklickt|klickt|draufklick\w*|daraufklick\w*",
    # Programme
    "anheften": r"an(?:ge)?heft\w*|an(?:ge)?pinn\w*|pinn?\w*|fest (?:in|an)|festmach\w*|favorit\w*|hinzufueg\w*|aufnehm\w*|in die (?:leiste|dock|seitenleiste|taskleiste)|ins dock",
    "angeheftet": r"angeheftet\w*|angepinnt\w*|favoriten|feste[nr]? programme",
    "abloesen": r"loes(?:en|e|t)?|abloes\w*|entfern\w*|raus\w*|weg|nicht mehr|aus (?:der|dem) (?:leiste|dock|seitenleiste|taskleiste)|loswerden|abheft\w*|runter",
    "starten": r"start\w*|(?:mit|hoch)fahr\w*|oeffn\w*|aufgeh\w*|hochfahren|losleg\w*|autostart\w*",
    "anmelden": r"anmeld(?!ebildschirm)\w*|anmeldung|einschalt\w*|hochfahr\w*|systemstart|autostart\w*|beim (?:start|hochfahren|booten)|mit (?:dem )?(?:rechner|computer|system)|boot\w*",
    "zeigen_was": r"was|welche\w*|liste|zeig\w*",
    "standard_programm": r"standard\w*|immer (?:mit|in)|(?:voreingestellt|bevorzugt)\w*|automatisch mit|(?:links?|webseiten|internetseiten|mails?|e mails?|pdfs?|bilder|fotos|videos|musik|textdateien|lieder|filme) (?:\w+ ){0,3}(?:mit|in)",
    "offen": r"offen\w*|geoeffnet\w*|laufend\w*|gestartet\w*",
    "welche": r"welche\w*|was fuer|wieviele?|wie viele|zeig\w*|liste",
    # Auskunft
    "rechner_welcher": r"(?:was|welchen?) (?:\w+ ){0,4}fuer ein\w* (?:rechner|computer|pc|laptop|geraet|notebook)|(?:was fuer|welche[nrs]?) (?:\w+ )?(?:rechner|computer|pc|laptop|geraet|hardware|modell|notebook)|hardware\w*|technische daten|(?:rechner|computer|pc|laptop|geraete?|system) ?(?:daten|infos?|informationen|modell|angaben)|systeminfo\w*|ausstattung|infos? (?:ueber|zu) (?:\w+ )?(?:rechner|computer|pc|laptop|geraet|system)|wie heisst (?:mein|der|dieser) (?:rechner|computer|pc|laptop)",
    "ubuntu_fassung": r"was (?:\w+ ){0,3}fuer ein (?:ubuntu|linux)|welche\w* (?:ubuntu|linux) (?:version|fassung)|(?:welche[sr]? |was fuer ein )(?:ubuntu\w*|linux\w*|version|fassung|betriebssystem|kernel)|ubuntu ?(?:version|fassung)|version (?:von|des) (?:ubuntu|linux|betriebssystem\w*)|kernel ?version|linux ?version",
    "prozessor": r"(?:welche[nrs]?|was fuer) (?:\w+ )?(?:prozessor|cpu)",
    "grafikkarte": r"(?:welche[nrs]?|was fuer) (?:\w+ )?(?:grafik(?:karte|chip|prozessor)\w*|gpu)",
    "arbeitsspeicher_wieviel": r"(?:wie ?viel|welche[nr]?|groesse) (?:\w+ )?(?:arbeitsspeicher|ram|speicher hat|hauptspeicher)",
    "ip_adresse": r"ip ?(?:adresse)?|netzwerkadresse|meine adresse im netz\w*",
    "internet_pruefen": r"(?:internet|netz|netzwerk|verbindung|online|wlan)\w* (?:\w+ ){0,3}(?:pruef\w*|geht|da|langsam|funktioniert|test\w*|kaputt|tot|weg|laeuft|ok|in ordnung)|(?:pruef\w*|test\w*) (?:\w+ ){0,2}(?:internet|netz|verbindung|wlan)\w*|(?:habe|hab) ich (?:\w+ )?(?:internet|netz|verbindung)|(?:geht|ist|funktioniert|laeuft) (?:das|mein|der) (?:internet|netz|netzwerk|wlan)\w*|bin ich (?:\w+ )?(?:online|verbunden|im internet|im netz)|kein internet",
    "wlan_welches": r"(?:welche[smn]?|in welchem|mit welchem) (?:\w+ )?(?:wlan|netz\w*|funknetz)|name (?:des|vom) (?:wlan|netz\w*)|wlan ?name|wie gut ist (?:\w+ )?(?:wlan|empfang|signal)|wlan (?:empfang|signal|staerke)",
    "zustand": r"zustand\w*|gesund\w*|kaputt|verschleiss|lebensdauer|wie (?:geht es|es (?:\w+ ){0,3}geht)|wie gut|noch gut|hinueber",
    "stand": r"(?:akku|lade|batterie) ?stand\w*|stand|wie voll|wie lange (?:haelt|reicht|noch)|reicht|haelt (?:\w+ )?noch|restlaufzeit|laedt|aufgeladen",
    "wieviel": r"wie ?viel\w*|wie (?:voll|lange)",
    "auslastung": r"auslast\w*|ausgelastet|(?:was|welche\w*|wer) (?:\w+ ){0,6}(?:langsam|ausbremst|bremst|verbraucht|frisst|belastet|beschaeftigt|rechnet)|warum (?:\w+ ){0,5}(?:langsam|lahm|traege|laut|haengt)|(?:rechner|computer|pc|laptop|system)\w* (?:\w+ ){0,3}(?:langsam|lahm|traege|haengt|ruckelt|stockt|schnarcht)|(?:laufende|aktive) (?:prozesse|programme|anwendungen)|prozesse|(?:arbeitsspeicher|ram) (?:\w+ ){0,3}(?:voll|frei|belegt|verbrauch\w*)|speicherfresser|top|htop|system ?ueberwachung|task ?manager",
    "temperatur": r"temperatur\w*|wie (?:warm|heiss)|ueberhitz\w*|zu (?:warm|heiss)|(?:rechner|computer|pc|laptop|prozessor|cpu)\w* (?:\w+ ){0,3}(?:warm|heiss|gluehend|kocht)",
    "laufzeit": r"laufzeit|uptime|(?:seit wann|wie lange) (?:\w+ ){0,4}(?:laeuft|an|eingeschaltet|hochgefahren|online|gestartet)|wann (?:\w+ ){0,5}(?:neu ?gestartet|eingeschaltet|hochgefahren|neustart)|letzte[nr]? neustart",
    "startdauer": r"(?:start|boot|hochfahr)\w* ?(?:dauer|zeit)\w*|(?:start\w*|hochfahr\w*|boot\w*|einschalt\w*) (?:\w+ ){0,5}(?:lange?|langsam|dauert|ewig)|(?:lange?|langsam|dauert|ewig) (?:\w+ ){0,6}(?:start\w*|hochfahr\w*|boot\w*|einschalten|hochgefahren|bereit)",
    "wie_spaet": r"wie ?viel uhr|wie spaet|welche[rsn]? (?:tag|datum|wochentag|kalenderwoche|kw)|(?:der )?wievielte|aktuelle[sr]? (?:datum|uhrzeit|zeit)|was fuer ein tag",
    # Sitzung
    "rechner_aus": r"(?:fahr\w*|schalt\w*|mach\w*) (?:\w+ ){0,4}(?:rechner|computer|pc|laptop|system|ubuntu|geraet) (?:\w+ ){0,3}(?:aus|herunter|runter|ab)|(?:rechner|computer|pc|laptop|system) (?:\w+ )?(?:ausschalt\w*|ausmach\w*|herunterfahr\w*|runterfahr\w*|abschalt\w*)|(?:herunter|runter)fahr\w*|feierabend",
    "rechner_neu": r"neu ?(?:zu ?)?start\w*|starte?n? (?:\w+ ){0,4}neu|reboot\w*|neu (?:booten|hochfahren)|durchstart\w*",
    "abmelden": r"abmeld\w*|meld\w* (?:\w+ ){0,3}ab|ausloggen|logg\w* .*aus|benutzer wechseln|sitzung beenden",
    # Orte, Mengen, Werte
    "ort": r"wohin|platz\w*|position|versetz\w*|verschieb\w*|setz\w*|verleg\w*|leg\w*",
    "ort_links": r"links|linke[nrms]?|nach links",
    "ort_rechts": r"rechts|rechte[nrms]?|nach rechts",
    "ort_unten": r"unten|untere[nrms]?|nach unten|unterem?|unterer rand",
    "ort_oben": r"oben|obere[nrms]?|nach oben",
    "anfang": r"(?:an den |am )?anfang|vorne?|nach oben|ganz oben|oben|zuerst|nach vorne?",
    "ende": r"(?:ans? |am )?ende|hinten|nach unten|ganz unten|unten|zuletzt|nach hinten",
    "mitte": r"mitte|mittig\w*|zentrier\w*|in der mitte",
    "groesse": r"(?:text|schrift|symbol|icon|zeiger|cursor)?groessen?\w*|gross|grosse[nrs]?|groesser\w*|klein\w*|kleiner\w*|winzig\w*|riesig\w*|vergroesser\w*|verkleiner\w*|dicker?|breiter?|schmaler?|duenner?",
    "gross": r"gross\w*|groesser\w*",
    "groesser": r"groesser\w*|vergroesser\w*|zu klein",
    "klein": r"klein\w*|verkleiner\w*",
    "winzig": r"winzig\w*|sehr klein|ganz klein|mini\w*",
    "riesig": r"riesig\w*|sehr gross|ganz gross|riesen\w*|extra gross|noch groesser",
    "am_groessten": r"am groessten|so gross wie moeglich|maximal\w*|groesstmoeglich\w*", "auch": r"auch|ebenfalls|mit",
    "mittel": r"mittel\w*|mittlere?\w*|etwas groesser|ein bisschen groesser",
    "mehr": r"(?<!nicht )(?<!kein )(?<!keine )mehr(?! so| als)|staerker\w*|hoeher\w*|erhoeh\w*",
    "weniger": r"weniger|schwaecher\w*|niedriger\w*|verringer\w*|reduzier\w*",
    "stark": r"stark\w*|kraeftig\w*|staerker\w*|intensiv\w*",
    "schwach": r"schwach\w*|leicht\w*|dezent\w*|sanft\w*|schwaecher\w*",
    "durchsichtig": r"durchsichtig\w*|transparen\w*|durchscheinend\w*|glasig\w*|undurchsichtig\w*",
    "deckkraft": r"deckkraft|deckend\w*",
    "verstecken": r"(?:nur )?bei bedarf|(?:automatisch |von allein |selbst )?(?:aus(?:ge)?blend\w*|versteck\w*|verschwind\w*|wegklapp\w*|einfahr\w*|verberg\w*)|autohide|blendet? (?:\w+ ){0,4}aus",
    "immer_sichtbar": r"immer (?:\w+ )?(?:sichtbar|anzeig\w*|zeig\w*|da|sehen|eingeblendet|zu sehen|bleiben)|dauerhaft\w*|staendig (?:sichtbar|da|sehen)|(?:soll|muss) (?:\w+ )?(?:stehen ?bleib\w*|da ?bleib\w*|bleiben)|fest\w* bleiben",
    "ganzer_rand": r"(?:ganze[nr]?|volle[nr]?|komplette[nr]?|gesamte[nr]?) (?:\w+ )?(?:hoehe|breite|laenge|rand|seite|bildschirm)|durchgehend\w*|von oben bis unten|panelmodus",
    "nur_noetig": r"(?:nur )?so (?:lang|breit|hoch|kurz|gross) wie noetig|nicht (?:ueber )?(?:die |den )?(?:ganze[nr]?|volle|komplette)|kuerzer|schwebend\w*",
    "alle": r"alle[nrm]?|jede[mrsn]?|beiden?|saemtliche\w*|ueberall",
    "nur": r"nur|blos|lediglich|ausschliesslich",
    "immer": r"immer|dauernd|staendig|unbegrenzt|fuer immer|ganzen tag|rund um die uhr|tagsueber",
    "sofort": r"sofort|jetzt gleich|gleich|auch am tag",
    "nie": r"das soll (?:er|sie|es) nicht|(?:will|moechte) ich nicht|soll (?:das )?aufhoeren|nie|niemals|gar nicht|ueberhaupt nicht",
    "nichts": r"nichts|nix|deaktivier\w*|keine? (?:funktion|wirkung|aktion)|ohne funktion|aus|abschalt\w*|ausschalt\w*|keine?|nicht",
    "standard": r"standard\w*|normal\w*|wie (?:vorher|frueher|immer|gewohnt|von ubuntu)|ueblich\w*|urspruenglich\w*",
    "automatisch": r"automatisch\w*|von (?:allein\w*|selbst)|selbst(?:aendig|staendig)?|anpass\w*|passt (?:\w+ ){0,3}an",
    "von_hand": r"von hand|manuell\w*|haendisch|selber|selbst",
    "nach_bedarf": r"nach bedarf|bei bedarf|dynamisch\w*",
    "feste_zahl": r"feste (?:zahl|anzahl)|fest\w*|immer gleich viele|statisch\w*",
    "fest": r"fest\w*",
    "wechseln": r"wechsel\w*|umschalt\w*|durchschalt\w*|blaettern",
    "vorschau": r"vorschau\w*",
    "punkte": r"punkte?n?|puenktchen", "striche": r"striche?n?|linien?", "balken": r"balken",
    "zeigen": r"zeig\w*|anzeig\w*|ein(?:ge)?blend\w*|sichtbar\w*|sehen|seh|an|ein|ein(?:ge)?schalt\w*|aktivier\w*|verbinden",
    "ausschalten": r"ausschalt\w*|abschalt\w*|ausmach\w*|ausgeh\w*",
    "dunkel": r"dunkel\w*|dunkl\w*|schwarz\w*", "hell": r"hell\w*|weiss\w*",
    "montag": r"montags?", "sonntag": r"sonntags?",
    "format_24": r"24 ?(?:stunden?\w*|h|uhr)|vierundzwanzig stunden\w*|24stunden\w*|(?:ohne|kein) (?:am|pm)\b.*", "format_12": r"12 ?(?:stunden?\w*|h)|zwoelf stunden\w*|am (?:und|oder|/)? ?pm|amerikanische (?:uhr|zeit)\w*",
    "hintergrund": r"\w*hintergrund\w*|wallpaper",
    "f_orange": r"orange\w*", "f_blau": r"\w*blau\w*", "f_tuerkis": r"tuerkis\w*|petrol|cyan", "f_gruen": r"\w*gruen\w*", "f_gelb": r"gelb\w*", "f_rot": r"(?:dunkel|hell|wein)?rot\w*", "f_pink": r"pink\w*|rosa|magenta",
    "f_lila": r"lila\w*|violett\w*|purpur", "f_grau": r"graugruen\w*|grau\w*|salbei", "f_braun": r"braun\w*",
    "s_deutsch": r"deutsch\w*|qwertz|umlaute?n?|y und z|z und y", "s_schweiz": r"schweiz\w*", "s_oesterreich": r"oesterreich\w*", "s_englisch": r"englisch\w*|qwerty", "s_usa": r"amerikanisch\w*|us|usa", "s_britisch": r"britisch\w*|uk",
    "s_spanisch": r"spanisch\w*", "s_lateinamerika": r"lateinamerika\w*", "s_franzoesisch": r"franzoesisch\w*|azerty", "s_italienisch": r"italienisch\w*", "s_portugiesisch": r"portugiesisch\w*",
    "s_niederlaendisch": r"niederlaendisch\w*|hollaendisch\w*", "s_polnisch": r"polnisch\w*", "s_tuerkisch": r"tuerkisch\w*", "s_russisch": r"russisch\w*|kyrillisch\w*", "s_ukrainisch": r"ukrainisch\w*", "s_arabisch": r"arabisch\w*",
}
# An oder aus, mehr oder weniger. WEG wird durch ein „nicht“ davor zum Gegenteil: „nicht mehr ausblenden“
WEG = (r"aus(?! (?:de[rmn]|mein\w*|ein\w*|versehen)\b)|ab|weg\w*|raus\w*|aus(?:ge)?blend\w*|blende?t? (?:\w+ ){0,6}aus|versteck\w*|verberg\w*|unsichtbar|(?:ent|ge)fern\w*|loesch\w*|loswerden|verschwind\w*|verschwunden|deaktivier\w*|abschalt\w*|abgeschaltet"
       r"|ausschalt\w*|ausgeschaltet|ausmach\w*|abstell\w*|unterbind\w*|verhinder\w*|verbiet\w*|verboten|aufhoer\w*|hoer\w* (?:\w+ )?auf|schluss|stopp\w*|stumm\w*|sperr\w*|unterdrueck\w*|beend\w*|(?:brauche|will|moechte|mag) (?:\w+ ){0,5}nicht|nehmen|entzieh\w*|wegnehm\w*|lass\w* (?:\w+ ){0,4}weg")
STOERT = r"stoer(?!ung)\w*|nerv\w*|aerger\w*|lenk\w* (?:\w+ ){0,2}ab|ablenk\w*|geht mir auf|haesslich\w*|unnoetig\w*|ueberfluessig\w*|unuebersichtlich\w*|im weg|zu viel\w*|hass\w*|bloed\w*|satt|(?:das |die )?will (?:ich )?(?:das |die )?nicht(?: mehr)?(?= *$| *\.)|aus versehen|versehentlich\w*|unabsichtlich\w*|ungewollt\w*|wahnsinnig|verrueckt"
NICHT = r"nicht|nie|niemals|niemand\w*|kein\w*|ohne|nix|nichts"
DOCH = r"zeig\w*|anzeig\w*|angezeigt\w*|ein(?:ge)?blend\w*|blende?t? (?:\w+ ){0,6}ein|sichtbar\w*|sehen|an|ein|ein(?:ge)?schalt\w*|aktivier\w*|erlaub\w*|her|hinzufueg\w*|brauche?|vermiss\w*|haette gern\w*|zulass\w*|fehl\w*"
WIEDER = r"wieder\w*|zurueck\w*"            # zählt nur, wenn sonst nichts eine Richtung nennt: „blende sie wieder aus“
MEHR = (r"groesser\w*|hoeher\w*|(?<!nicht )(?<!kein )(?<!keine )mehr|schneller\w*|staerker\w*|rauf|hoch|hochdreh\w*|erhoeh\w*|vergroesser\w*|beschleunig\w*|zu (?:klein\w*|winzig\w*|langsam\w*|traege|niedrig|wenig\w*|schwach|kurz|lahm|schmal|leise|duenn|dunkel)|winzig\w*|laenger\w*|breiter\w*|dicker\w*"
        r"|flotter\w*|(?:so|sehr|total|echt|ziemlich|extrem) (?:langsam|klein|traege|lahm|leise|schwach)|schleicht|lahm\w*|traege|lauter|(?:kaum|nicht|schlecht|schwer) (?:mehr )?(?:\w+ )?(?:lesen|lesbar|erkennen|entziffern|sehen|hoeren|verstehen)|unleserlich|undurchsichtig\w*|gross|deckend\w*")
WENIGER = (r"kleiner\w*|niedriger\w*|weniger|langsamer\w*|schwaecher\w*|runter|runterdreh\w*|senk\w*|verkleiner\w*|verringer\w*|reduzier\w*|zu (?:gross\w*|riesig\w*|schnell\w*|empfindlich\w*|hoch|viel\w*|stark|lang|dick|flott|breit|laut|hell)|(?:so|sehr|total|echt|ziemlich|extrem) (?:schnell|gross|empfindlich|laut)|riesig\w*|rast|kuerzer\w*|schmaler\w*"
           r"|leiser|durchsichtig\w*|transparen\w*|gemaechlich\w*|empfindlich\w*|duenner\w*|klein")
# „werden nicht angezeigt“ ist eine Klage: Es soll wieder da sein
FEHLT = (r"(?:habe?n?|hat|gibt es|gibts) (?:\w+ ){0,2}kein\w*|(?:sehe?|finde?|sieht man|hoere?) (?:\w+ ){0,5}nicht(?: mehr)?|(?:wird|werden|ist|sind) (?:\w+ ){0,6}nicht (?:mehr )?(?:angezeigt|eingeblendet|sichtbar|zu sehen|da)|(?:ist|sind) (?:\w+ ){0,5}(?:weg|verschwunden)"
         r"|nicht (?:mehr )?(?:angezeigt|sichtbar|eingeblendet) (?:wird|werden|ist|sind)|fehlt|fehlen|vermisse")
NEBENSATZ = r"nimm\w* (?:\w+ ){0,4}platz weg|(?:wenn|solange|sobald) (?:ich|man|niemand) (?:[a-z]+ ){0,3}(?:nichts?|etwas) (?:tue?|mache?|tut|macht|arbeite)|(?:wenn|solange|falls|sobald) (?:ich|man) (?:sie|es|ihn|die|das|den|etwas)? ?(?:gerade |grad |mal )?nicht (?:brauche?|benutze?|verwende?|nutze?)"          # „verstecken, wenn ich sie nicht brauche“
SONDERN = r"sondern|soll\w*|lieber|aber|stattdessen|moechte|will|haette|brauche"
KANN_NICHT = r" (?:kann|koennen|laesst|lassen|geht)\b"           # „dass ich das nicht ausblenden kann“: Gewollt ist das Ausblenden
ORDNERNAME = (r"\b(?:namens|mit dem namen|mit namen|genannt|er soll|der|heißt|name:?)\s+(?:heißen\s+)?(\S.*?)(?:\s+(?:heißen|an|anlegen|erstellen))?$",
              r"\b(?:ordner|verzeichnis)\s+(?:für\s+(?:die\s+|den\s+|das\s+|meine?n?\s+)?)?(?!auf |in |im |an$|anlegen|erstellen|machen)(\S.*?)(?:\s+(?:auf|in|im|unter)\s.*?)?(?:\s+(?:an|anlegen|erstellen|machen))?$",
              r"\bfür\s+(?:die\s+|den\s+|das\s+|meine?n?\s+)?(\S.*?)(?:\s+(?:an|anlegen|erstellen|machen))?$")
WIE = r"^(?:wie|wo)\b(?! (?:viel\w*|lang\w*|warm|heiss|spaet|geht es|gross|voll))"       # „Wie richte ich … ein?“: Dann hilft die Ubuntu-Anleitung mehr als eine offene Einstellungsseite
BEFEHL = r"\b(?:befehl\w*|kommando\w*|terminal|konsole)\b"       # „Mit welchem Befehl sehe ich …?“ will eine Antwort und keinen Knopf
NICHT_MIT = r"(?:und |aber )?nicht (?:mehr )?(?:mit|in|von|der|den|das)|statt(?: mit| in)?|anstatt(?: mit)?|anstelle von"
HALBE = {r"(?:eine[rn]? )?halbe[rn]? stunde": "30 minuten", r"(?:eine[rn]? )?viertel ?stunde": "15 minuten"}
ZEITWORT = r"minute|tag|woche"
BEKANNTES = r"der|die|das|den|dem|diese\w*|meine?\w?"
DASS = r"dass|das"
WISSEN = r"^(?:was (?:ist|sind|heisst|bedeutet|bedeuten|versteht|kostet|kosten)|wer|erklaer\w*|wie funktionier\w*|was ist der unterschied|wozu|wofuer|definier\w*|uebersetz\w*)\b"
ARTIKEL = r"der|die|das|den|dem|am|im|ganz|so|mehr|noch"
ZU = "zu "
SO = r"(?:so|mehr so|ganz so|mehr|zu)"
STATT = r"statt|anstatt|anstelle|nicht|nicht mehr|von|vom|weg von|ist|sind|war|gerade|momentan|aktuell|jetzt"
STANDARDARTEN = {"browser": r"links?|webseiten?|internet\w*|web|browser\w*|seiten|surfen", "mail": r"mails?|emails?|e mails?|mailprogramm|post", "musik": r"musik\w*|lieder|songs?|mp3s?|audio\w*",
                 "video": r"videos?|filme?|mp4s?", "bilder": r"bilder?|fotos?|bildern|grafiken|jpgs?|pngs?", "pdf": r"pdfs?", "text": r"texte?|textdateien|txt"}
FUELLWORTE_KATALOG = """sie er es ihn ihm ihr ihnen dass damit wenn weil soll sollen sollte sollten benutzen nutzen duerfen hoeren kann koennen koennte lass lassen macht machen stell stelle stellen stellt einstellen aendern aendere wechsel sein werden wird wurde
dort da hier dann so sehr ganz ein bisschen etwas lieber gern gerne haette wuerde bitte danke hallo hey wichtel diese dieser dieses diesen diesem jede jeder jedes jeden mein meinen ihre ihren sich selbst also auch noch schon
schalte schalt schalten mach mache machst nimm setz setze tu dauernd staendig komme kommen passiert passieren eigentlich gleich irgendwelche ganze ganzen alten
immer kein keine keinen keiner nicht mehr um bis als wie ob was man abgebildet angezeigt dargestellt befindet befinden gibt geht gehen funktion einstellung einstellungen option ubuntu rechner computer pc laptop system
bekommen kriegen tun tut klappt ja nein okay ok eben halt einfach moechten wollen wollte uns unser unsere bei beim vom ins ans aufs sobald solange waehrend gegen durch"""
