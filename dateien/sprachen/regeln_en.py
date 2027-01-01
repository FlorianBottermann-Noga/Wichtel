"""Frag Wichtel auf Englisch. Aufbau und Bedeutung wie in regeln_de.py."""
MENGE = "<menge>"
ERSATZ = ()
FRAGE = r"^(is|are|has|have|did|does|do|when|am|how|why|what|who|which|was|were|where)\b"
HOEFLICH = r"^(please )?(can|could|would|will) you\b"
PROZENT = r"\b(\d{1,3}) ?(?:%|per ?cent)|\b(?:to|at|brightness|volume) (\d{1,3})\b"
HAELFTE = r"\bhalf\b"
AUS = r"\b(off|no|not|without|stop|end|disabl\w*|deactivat\w*|don t|remove|quit|leave)\b"
KAPUTT = r"\b(not work\w*|doesn t work|isn t working|broken|won t|can t)\b"
DING = r"(computer|pc|laptop|machine|system|notebook)"
PAPIER = r"(receipts?|invoices?|bills?|letters?|paperwork|documents)"

# ---- Erinnerungen
STUNDE = "hour|noon|midnight"
ZAHLWORTE = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
             "twelve": 12, "fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "ninety": 90}
ZEITWORTE = {"half past": 30, "quarter past": 15, "a quarter past": 15, "quarter to": -15, "a quarter to": -15}
ERINNERN = r"\b(remind\w*|remember|wake|timer|alarm|let me know|need to|have to|must|forget)\b"
ERINNERN_OHNE_ZEIT = r"\b(remind me|reminder|wake me|timer|alarm)\b"
FESTE_DAUER = [(r"\bin (?:an hour and a half|one and a half hours|one hour and a half)\b", 90), (r"\bin half an hour\b", 30),
               (r"\bin (?:a |three )?quarters of an hour\b", 45), (r"\bin (?:a )?quarter of an hour\b", 15)]
DAUER = r"\b(?:(?:in|for) |(?=\w+ ?\w+ (?:timer|alarm)\b))(?P<zahl>\w+) ?(?:(?P<minuten>min\w*)|hours?|hrs?|h)\b"
UHRZEIT = (r"\b(?:tomorrow (?:morning |afternoon |evening )?)?at (?:(?P<wort>half past|a quarter past|quarter past|a quarter to|quarter to) )?(?P<stunde>\d{1,2})"
           r"(?::(?P<minute>\d\d)| (?P<minute2>[0-5]\d)(?= ?(?:[ap] ?m)\b))?(?: ?(?:o clock|(?P<nachmittags>p ?m|in the (?:afternoon|evening))|(?P<vormittags>a ?m|in the morning)))?\b(?: tomorrow\b)?")
MORGEN = r"\btomorrow\b"
ERINNERUNG_KUERZEN = [
    r"^\W*(timer|alarm)\b|\b(please|remind(er)?( me)?|remember|wake me( up)?|let me know|(set|start|create|make) (me )?(an? |the )?(timer|alarm|reminder)|don['’]?t (let me )?forget|i (have|need) to|i must)\b",
    r"^[\s,.:;-]*(that i (should|need to|have to|must)|to|that|about( the)?|of( the)?|for( the)?)?\s+"]

# ---- Was Wichtel grundsätzlich nicht tut
NIE = [
    ("wichtel", r"\b(remove|uninstall|delete|get rid of) (yourself|wichtel)\b|\bwichtel\b.*\b(remove|uninstall|delete)\b"),
    ("programme", r"\b(un)?install\w*\b|\b(remove|delete) (the |this )?(app|application|program\w*)\b"),
    ("loeschen", r"\b(delete|deleting|erase|wipe|format|overwrite|destroy|shred|purge|remove)\b|\bempty (the |my )?\w+|\bthrow (away|out|all|the|my)\b|\bget rid of\b|\btrash (the|my|all)\b"
                 r"|\bclear (out )?(my |the |all )*(disk|drive|downloads|folder|files|history|cache|desktop)\b"),
    ("geld", r"\b(buy|purchase)\b|\bpay\b(?! ?(slip|check|roll|stub))|\btransfer\b.*\b(euros?|dollars?|pounds?|money|\d+)\b|\border (me|a|an|some|the)\b|\bbook (me|a|an|the)\b"),
    ("nachrichten", r"\b(send|reply|forward|tweet)\b|\b(answer|write|post|text|email|mail|message|call|phone|ring) (?!me\b)(to|a|an|my|the|him|her|them|back|mum|mom|dad)\b|\bcall \w+$"),
    ("schutz", r"\b(firewall|virus (scanner|protection)|antivirus|updates?|protection)\b.*\b(off|disable\w*|deactivat\w*|away)\b"
               r"|\b(disable|deactivate|(switch|turn) off|stop|kill)\b.*\b(firewall|protection|antivirus|virus (scanner|protection)|updates?)\b"),
    ("neustart", rf"\b(reboot|shut ?down|power (off|down))\b|\brestart( (the|my|this))?( {DING})?$|\b(turn|switch) off (the |my |this )?{DING}\b|\b(turn|switch) (the |my |this )?{DING} off\b"),
]

# ---- Aktionen
VORHER = [
    (r"^(help( me)?|what (can|do) you do|what can (i|you) (say|ask|do|type|write)( here| you| to you)*|who are you|how does (this|it|wichtel) work"
     r"|how (do|can) i use (this|it|you|wichtel)|manual|instructions|guide)( please)?$", None, "hilfe_zeigen", ""),
    (r"\block\b", r"unlock|\b(app|website|site|kids|children|files?|folder|caps|num)\b", "bildschirm_sperren", ""),
    (rf"\b{PAPIER}\b.*\b(sort\w*|tidy|organi[sz]e|rename|put away|filed)\b|\b(sort|tidy( up)?|organi[sz]e|rename|put away)\b.*\b{PAPIER}\b"
     rf"|^(please |can you |could you )*file (away )?(my |the |these |all )*{PAPIER}\b|^(my |the |show |open |me )*(receipts|paperwork|invoices)$", None, "belege_zeigen", ""),
    (r"\b(disk|drive|storage|ssd)\b.*\b(full|free|space|left|usage)\b|\b(disk|free|storage|enough|more|little|no|out of|much|low on) (storage|space|room)\b"
     r"|\b(space|storage)\b.*\b(left|full|used|using|free|taking|gone)\b|\b(taking|using|eating)( up)?( all| so much)?( of)?( my| the)? (space|disk|storage)\b", None, "speicherplatz_zeigen", ""),
    (r"\b(virus\w*|trojan\w*|malware|spyware)\b|\bscan\w*\b.*\b(files?|computer|pc|everything|downloads?|laptop)\b", r"\b(last|when)\b", "virenpruefung_starten", ""),
    (r"\bback(ed|ing)? ?ups?\b|\bsave (my |the |all )*(data|files|photos|documents)\b", None, "sicherung_starten",
     [(("zustand_zeigen", ""), "?"), (("zustand_zeigen", ""), r"\b(last|when|latest|backed)\b"), ("", None)]),
    (r"\bbluetooth\b", None, "bluetooth",
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("aus", AUS), ("an", r"\b(on|enable|activate|start|need)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
    (r"\b(do not|don t) disturb\b|\b(quiet|focus) mode\b", None, "nicht_stoeren", [("aus", r"\b(off|end|stop|disable|deactivate)\b"), ("an", None)]),
    (r"\b(notifications?|alerts?|pop ?ups?)\b", None, "nicht_stoeren",
     [("aus", r"\b(on|again|back|allow|enable|show)\b", r"\b(no|off|stop|don t|hide|disable)\b"),
      ("an", r"\b(no|off|not|hide|mute|silence|stop|disable|annoying|less|quiet|block|don t|fewer)\b")]),
    (r"\bdark(er)? ?(mode|theme|design|look|style|appearance)\b|\bnight mode\b", None, "dunkles_design", [("aus", AUS), ("an", None)]),
    (r"\blight ?(mode|theme|design|look|style|appearance)\b|\b(theme|mode|design|look)\b.* (light|bright)$", None, "dunkles_design", [("an", AUS), ("aus", None)]),
    (r"^(make|turn|set|switch|go)( it| everything| this| to| all| please)* dark$", None, "dunkles_design", "an"),
    (r"^(make|turn|set|switch|go)( it| everything| this| to| all| please)* light$", None, "dunkles_design", "aus"),
    (r"\b(sav\w*|conserv\w*|preserv\w*) (the |my |some |more )*(power|energy|battery|electricity)\b|\b(power|energy|battery) ?sav\w*"
     r"|\bbattery\b.*\b(last\w*|longer|low|empty|dying|drain\w*|dead|fast|quickly)\b|\b(only|just)\b.*\b\d{1,2} ?(%|per ?cent)|\b(eco|low power) mode\b|\bfans?\b.*\b(loud\w*|noisy|noise|quiet\w*|annoying)\b", None, "energiemodus", "sparen"),
    (rf"\b(full|max|maximum|high|highest|more|best|top) (performance|power|speed)\b|\bturbo\b|\bperformance( mode)?$|\bspeed up\b|\b(faster|quicker|fast)\b.*\b{DING}\b"
     rf"|\b{DING}\b.*\b(faster|quicker|fast)\b", "?", "energiemodus", "leistung"),
    (r"\bbalanced\b|\bnormal (power|energy|performance|mode)\b", None, "energiemodus", "ausgewogen"),
    (r"\bbrightness\b|\b(screen|display|monitor)\b.*\b(bright\w*|dark\w*|dim\w*)\b|\b(bright\w*|dim\w*|darker)\b.*\b(screen|display|monitor)\b"
     r"|^(make |please |a bit |a little |it |much |the screen )*(brighter|darker|dimmer|dim)\b", None, "helligkeit",
     [(MENGE, None), ("100", r"\b(full|max\w*) brightness\b|\bbrightness (to )?(full|max\w*)\b|\bas bright as\b|\bbrightest\b"),
      ("+20", r"\bbrighter\b|\btoo (dark|dim)\b|\b(increase|raise|up|higher|more)\b"), ("-20", r"\b(darker|dimmer|dim)\b|\b(decrease|lower|reduce|down|less|too bright)\b")]),
    (r"\b(sound|volume|loud\w*|quiet\w*|mute\w*|unmute|silent|silence|music|audio)\b", r"\b(speakers?|mic\w*|settings?)\b", "lautstaerke",
     [(MENGE, None), ("an", r"\bunmute\b|\b(sound|audio|volume)\b.*\bon\b|\bturn on\b"),
      ("aus", r"\bmuted?\b|\b(no|without) (sound|audio)\b|\b(silent|silence)\b|\b(sound|audio|music|volume)\b.*\boff\b|\b(turn|switch) off\b"),
      ("100", r"\b(full|max\w*) volume\b|\bvolume (to )?(full|max\w*)\b|\bas loud as\b"), ("+15", r"\blouder\b|\btoo quiet\b|\b(increase|raise|up|higher)\b"),
      ("-15", r"\bquieter\b|\btoo loud\b|\b(decrease|lower|reduce|down|softer)\b")]),
]

# ---- Hintergrund: eine Farbe statt des Bildes, oder das Bild zurück
HINTERGRUND = r"backgrounds?|wallpapers?|backdrop|desktop"
HINTERGRUND_WORTE = ("background", "wallpaper")
FARBEN = {"schwarz": "black", "weiss": "white", "grau": "grey|gray", "blau": "blue", "gruen": "green", "rot": "red", "gelb": "yellow", "orange": "orange", "lila": "purple|violet|lilac", "rosa": "pink|rose",
          "pink": "magenta|hot pink|fuchsia", "braun": "brown", "tuerkis": "turquoise|teal|cyan", "beige": "beige|cream|sand", "dunkelgrau": "charcoal|anthracite|slate", "dunkelblau": "navy|navy blue|midnight blue",
          "hellblau": "sky blue|baby blue", "dunkelrot": "burgundy|maroon", "dunkelgruen": "forest green",
          "petrol": "petrol|petrol blue|teal blue", "mint": "mint green|mint", "oliv": "olive green|olive|khaki", "senf": "mustard|mustard yellow|ochre"}
FARB_ENDUNGEN = ("",)
FARB_VORSILBEN = ("",)
FARBTON = {"hell": "light {}", "": "{}", "dunkel": "dark {}"}
DUNKEL = r"(?:dark|darker|deep)"
HELL = r"(?:light|lighter|pale|pastel|soft)"
FARBMUSTER = rf"(?:(?:(?P<dunkel>{DUNKEL})|(?P<hell>{HELL})) ?)?(?P<farbe>FARBWORTE)"
FARBE_NICHT = (r"(?:\b(?:no|not|don t want|do not want|never|without|instead of|rather than|from|than|has|i have|i ve got|is|was|turned|went|became|stays?)|\bneither .* nor)"
               r"(?: (?:a|an|the|so|very|all|just|suddenly|now|more|that|in|background))* $")
FARBE_IST = r"^ (?:not|is|was|away|any ?more|no longer)\b"
WUNSCH = r"\b(?:make|set|turn|chang\w*|switch|want|like|please|give|put|use|paint|colou?r it|need|prefer|should|let)\b"
FARBE_FUELL = r"colou?r\w*|shade|tone|simply|very|really|so|it|as|be|all|but|really|completely|some|bit|little|into|instead|have|one"
BILDWORT = r"\b(?:pictures?|images?|photos?|drawing|gradient|pattern)\b"
ERSETZEN = r"\b(?:replac\w*|swap\w*)\b"                # „ersetze das Bild durch Grau“: Das Bild soll gehen
BILD_WEG = r"\b(?:remove|delete|get rid of|clear)(?: the| my| this)? (?:desktop )?(?:backgrounds?|wallpaper)(?: image| picture| photo)?\b"
OHNE_BILD = (r"\b(?:no|without|not|don t want|do not want|instead of|hide|disable|turn off)(?: \w+){0,2} (?:pictures?|images?|photos?|wallpaper)\b"
             r"|\b(?:pictures?|images?|photos?|wallpaper)\b.*\b(?:off|away|gone)\b|\b(?:plain|solid)\b")
BILD_ZURUECK = (r"\b(?:pictures?|images?|photo|background|wallpaper)\b.*\b(?:back|again)\b"
                r"|\b(?:bring back|back to|restore|reset|old|previous|original|earlier)\b(?!.*\bchange).*\b(?:picture|image|photo|background|wallpaper)\b")
DESIGN = r"\b(?:mode|theme|design|look|appearance)\b"
KANN_FRAGE = r"^(?:can|could|may) (?:i|we|the|my|it)\b"

EINSTELLEN = rf"\b(set|setup|settings?|chang\w*|configure|adjust|connect\w*|pair\w*|add|slow|too fast|small\w*|bigger|big|larger?|turn|switch|working)\b|{KAPUTT}"
KOPPELN = (r"\b(connect\w*|pair\w*)\b", r"\b(headphones|headset|earbuds|speakers?|mouse|keyboard|phone)\b")
SEITEN = {r"wi ?fi|wireless|wlan|internet": "wlan", r"network|ethernet|lan|vpn": "netzwerk", r"bluetooth": "bluetooth", r"printers?|printing|scanner": "drucker",
          r"screens?|monitors?|displays?|resolution|fonts?|text|scaling": "bildschirm", r"sound|audio|speakers?|microphone|mic|headphones": "ton",
          r"mouse|touchpad|trackpad|pointer|cursor": "maus", r"keyboard|shortcuts?|keys": "tastatur", r"wallpaper|background": "hintergrund",
          r"password|users?|accounts?": "benutzer", r"accessibility|screen reader|magnifier": "bedienungshilfen"}
NACHHER = [
    (rf"^(is )?(everything|all) (is )?(ok|okay|good|fine|all ?right|safe|up to date)\b|\bhow (is|are|s)\b.*\b({DING}|you)\b|^(status|overview|state|health)$"
     rf"|\bup to date\b|\bupdat\w*\b|\b{DING}\b.*\b(ok|okay|safe|secure|protected|fine|healthy)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = r"^(?:please |can you |could you )*(?:open|start|launch|run)(?: up)?(?: the| my| a)?(?: app| program)? (?P<a>.+?)(?: app| program| please)*$"
EINSTELLUNGEN = r"(?:{0}) settings?|settings? (?:for |of )?(?:the |my )?(?:{0})"
EINSTELLUNGEN_ALLEIN = "settings|system settings"
PROGRAMMARTEN = {"browser": "x-scheme-handler/https", "web browser": "x-scheme-handler/https", "internet": "x-scheme-handler/https", "web": "x-scheme-handler/https",
                 "mail": "x-scheme-handler/mailto", "email": "x-scheme-handler/mailto", "e mail": "x-scheme-handler/mailto", "mails": "x-scheme-handler/mailto",
                 "emails": "x-scheme-handler/mailto", "files": "inode/directory", "file manager": "inode/directory", "file explorer": "inode/directory",
                 "explorer": "inode/directory", "folders": "inode/directory"}
SUCHEN = r"^(please |can you |could you )*(where (is|are|s|did i (put|save)|can i find|do i find)|find\w*|search\w*|look for|show me|locate)\b|^(i m |i am )?(looking|searching) for\b|^i (can t|cannot) find\b"
FUELLWORTE = """i me my mine we our you your please can could would will do did does just once a an the this that these those of for from to with about and or in on at by is are was were
be been have has had where s t m re ll how what when which who find finding found search searching look looking for show locate give get put save saved stored file files folder folders document
documents all every thing something named called last latest recent month months week weeks year today yesterday new newest old now again there here it its im cannot need want any somewhere"""
