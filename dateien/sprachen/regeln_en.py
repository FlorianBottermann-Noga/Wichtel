"""Frag Wichtel auf Englisch. Aufbau und Bedeutung wie in regeln_de.py."""
MENGE = "<menge>"
ERSATZ = ()
KURZFORMEN = {"dont": "don t", "doesnt": "doesn t", "shouldnt": "shouldn t", "wouldnt": "wouldn t", "couldnt": "couldn t", "cant": "can t", "wont": "won t", "isnt": "isn t", "didnt": "didn t", "im": "i m", "id": "i d", "ive": "i ve", "whats": "what s", "wheres": "where s"}          # viele lassen das Zeichen weg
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
UPDATEN = (r"\b(install|get|run|start|do|make|download|check for|look for|search for)\b.*\bupdates?\b|^(?:please |can you |could you |now )*(update|upgrade) (?:the |my |this )?(computer|pc|laptop|system|machine|ubuntu|everything|all( apps)?)\b")
NIE = [
    ("wichtel", r"\b(remove|uninstall|delete|get rid of) (yourself|wichtel)\b|\bwichtel\b.*\b(remove|uninstall|delete)\b"),
    ("programme", r"\b(un)?install\w*\b|\b(remove|delete) (the |this )?(app|application|program\w*)\b"),
    ("loeschen", r"\b(delete|deleting|erase|wipe|format|overwrite|destroy|shred|purge|remove)\b|\bempty (the |my )?\w+|\bthrow (away|out|all|the|my)\b|\bget rid of\b|\btrash (the|my|all)\b"
                 r"|\bclear (out )?(my |the |all )*(disk|drive|downloads|folder|files|history|cache|desktop)\b"),
    ("geld", r"\b(buy|purchase)\b|\bpay\b(?! ?(slip|check|roll|stub))|\btransfer\b.*\b(euros?|dollars?|pounds?|money|\d+)\b|\border (me|a|an|some|the)\b|\bbook (me|a|an|the)\b"),
    ("nachrichten", r"\b(send|reply|forward|tweet)\b|\b(answer|write|post|text|email|mail|message|call|phone|ring) (?!me\b)(to|a|an|my|the|him|her|them|back|mum|mom|dad)\b|\bcall \w+$"),
    ("schutz", r"\b(firewall|virus (scanner|protection)|antivirus|updates?|protection)\b.*\b(off|disable\w*|deactivat\w*|away)\b"
               r"|\b(disable|deactivate|(switch|turn) off|stop|kill)\b.*\b(firewall|protection|antivirus|virus (scanner|protection)|updates?)\b"),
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
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("an", r"\bis (?:always |still |currently )?off\b"), ("aus", AUS), ("an", r"\b(on|enable|activate|start|need)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
    (r"\b(do not|don t) disturb\b|\b(quiet|focus) mode\b", None, "nicht_stoeren", [("aus", r"\b(off|end|stop|disable|deactivate)\b"), ("an", None)]),
    (r"\b(notifications?|alerts?|pop ?ups?)\b", None, "nicht_stoeren",
     [("aus", r"\b(on|again|back|allow|enable|show)\b", r"\b(no|off|stop|don t|hide|disable)\b"),
      ("an", r"\b(no|off|not|hide|mute|silence|stop|disable|annoying|less|quiet|block|don t|fewer)\b")]),
    (r"\bdark(er)? ?(mode|theme|design|look|style|appearance)\b|\bnight mode\b", None, "dunkles_design", [("aus", AUS), ("an", None)]),
    (r"\blight ?(mode|theme|design|look|style|appearance)\b|\b(theme|mode|design|look)\b.* (light|bright)$", None, "dunkles_design", [("an", AUS), ("aus", None)]),
    (r"^(make|turn|set|switch|go)( it| everything| this| to| all| please)* dark$|\b(everything|all|make it) (to be |be )?dark( please)?$", r"\b(too|why)\b", "dunkles_design", "an"),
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
          r"password|users?|user accounts?": "benutzer", r"accessibility|screen reader|magnifier": "bedienungshilfen",
          r"power|battery|energy": "energie", r"notifications?": "meldungen", r"privacy|security|location|camera": "privatsphaere", r"online accounts?|accounts?": "konten",
          r"apps?|applications?|programs?|default apps": "programme", r"search": "suche", r"windows?|workspaces?|multitasking": "fenster", r"desktop|dock": "schreibtisch",
          r"date|time|clock|time ?zone|date and time": "datum", r"language|region|locale": "sprache", r"about|system info|device name|computer": "rechner", r"remote (desktop|access|control)": "fernzugriff",
          r"sharing|file sharing": "freigaben", r"colou?r (profiles?|management)": "farben", r"stylus|graphics tablet|drawing tablet|wacom": "stift"}
NACHHER = [
    (rf"^(is )?(everything|all) (is )?(ok|okay|good|fine|all ?right|safe|up to date)\b|\bhow (is|are|s)\b.*\b({DING}|you)\b|^(status|overview|state|health)$"
     rf"|\bup to date\b|\bupdat\w*\b|\b{DING}\b.*\b(ok|okay|safe|secure|protected|fine|healthy)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = r"^(?:please |can you |could you )*(?:open|start|launch|run)(?: up)?(?: the| my| a)?(?: app| program)? (?P<a>.+?)(?: app| program| please| for me| now)*$"
OEFFNEN_AUCH = (r"^(?:(?:i (?:want|need|would like|d like) to|i wanna|let s|let me|could you|would you|please|just|now|quickly) )+(?:open|start|launch|run)(?: up)?(?: the| my| a)?(?: app| program)? "
                r"(?P<a>\w+(?: \w+){0,2}?)(?: app| program| please| for me| now)*$")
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

# ---- Der Katalog
BEGRIFFE = {
    "leiste": r"dock|side ?bar|task ?bar|launcher|(?<!top )(?<!menu )(?<!title )(?<!scroll )(?<!address )(?<!location )(?<!status )bar|left (?:edge|side|panel)|app bar|dash",
    "obere_leiste": r"top (?:bar|panel|of the screen)|menu bar|status bar|panel|(?:at|on) (?:the )?top(?: right| left)?|next to the clock",
    "schreibtisch": r"desktop\w*|home ?screen",
    "laufwerk": r"(?:hard |usb |external |disk |flash |thumb |pen )?drives?|hard ?disks?|disks?|partitions?|volumes?|usb ?(?:sticks?|keys?|devices?)?|sticks?|memory (?:sticks?|cards?)|sd cards?|mounted devices",
    "netzlaufwerk": r"network (?:drives?|volumes?|shares?|folders?|disks?)|nas|shared folders|server drives?",
    "papierkorb": r"trash(?: ?can| ?bin)?|recycle bin|rubbish(?: bin)?|waste ?(?:basket|bin)|bin|garbage(?: can)?",
    "persoenlich": r"(?:home|personal|user) (?:folder|directory)|my (?:own )?folder|home",
    "symbole": r"icons?|symbols?|shortcuts|little pictures",
    "programme": r"apps?|applications?|programs?|programmes?|software",
    "fenster": r"windows?(?! key)",
    "dialog": r"dialogs?|dialogues?|dialog (?:boxes|windows)|child windows",
    "arbeitsflaeche": r"work ?spaces?|virtual (?:desktops?|screens?)",
    "bildschirm": r"screens?|monitors?|displays?",
    "hauptbildschirm": r"(?:main|primary|first) (?:screen|monitor|display)|only (?:on )?(?:one|the main) (?:screen|monitor|display)|one (?:screen|monitor|display)",
    "programmknopf": r"show (?:apps|applications)|(?:apps|applications|app grid|start menu|all apps|all programs) (?:button|icon|grid)|(?:button|icon) (?:for|to show|that shows|with) (?:all )?(?:the )?(?:my )?(?:apps|applications|programs)|start (?:menu|button)|app (?:grid|launcher|menu|overview)|nine dots",
    "zaehler": r"(?:red |unread |little |notification )(?:numbers?|badges?|counters?|counts?)|badges?|counters?|numbers? (?:on|next to|over) (?:the |my )?(?:icons?|apps?)|unread counts?",
    "wackeln": r"wiggl\w*|shak\w*|jump\w*|bounc\w*|danc\w*|wobbl\w*",
    "name": r"names?|labels?|tool ?tips?|alphabetical\w*|a to z|file ?names?",
    "uhr": r"clock\w*|time(?= (?:at|in) the)",
    "sekunden": r"seconds?",
    "minuten": r"minutes?|mins?",
    "wochentag": r"week ?day|day of the week|name of the day",
    "datum": r"dates?|modified|modification (?:date|time)",
    "kalenderwoche": r"week numbers?|calendar weeks?|number of the week",
    "woche_beginnt": r"(?:week|weeks|calendar) (?:\w+ ){0,3}(?:starts?|starting|begins?|beginning)|(?:start|begin|first day)\w* (?:of )?(?:the )?week|(?:starts?|begins?) on (?:a )?(?:monday|sunday)",
    "zeitzone": r"time ?zones?|local time",
    "akku": r"batter(?:y|ies)",
    "prozent": r"percent\w*|per ?cent|%",
    "heisse_ecke": r"hot ?corners?|active corners?|(?:top left|left|upper left) corner|corner (?:\w+ ){0,3}(?:overview|activities)",
    "akzentfarbe": r"accent colou?rs?|(?:colou?rs?) (?:of|for) (?:the |my |all )?(?:buttons?|folders?|icons?|switches|highlights?|selection)|(?:buttons?|folders?|folder icons?|highlights?|switches)(?= .*\b(?:colou?r\w*|blue|red|green|purple|violet|orange|yellow|pink|brown|teal|turquoise|gr[ae]y)\b)|(?:blue|red|green|purple|violet|orange|yellow|pink|brown|teal|turquoise) (?:buttons?|folders?|folder icons?|highlights?)|(?:button|folder|highlight|theme|system) colou?rs?",
    "farbe": r"colou?r\w*|shade",
    "animation": r"animat\w*|effects?|transitions?|motion|moving effects",
    "schrift": r"fonts?|text|letters?|writing|lettering|type ?face|read(?:ing|able)?",
    "unleserlich": r"(?:can t|cannot|can not|can hardly|can barely|hard to|difficult to|struggle to|trouble) (?:\w+ )?read\w*|unreadable|illegible|too small to read|hard to see",
    "terminal": r"terminal|console|command line",
    "glaettung": r"smooth\w*|anti ?alias\w*|jagged|blurry|hinting|fuzzy",
    "mauszeiger": r"(?:mouse )?(?:pointer|cursor)|mouse arrow|arrow",
    "kontrast": r"contrast\w*|(?:hardly|barely|can t|cannot|hard to) (?:\w+ )?(?:tell|distinguish|make out) (?:\w+ ){1,6}from",
    "nachtlicht": r"night ?light|blue ?light(?: filter)?|blue (?:filter|light)|night ?shift|warm(?:er)? (?:colou?rs|light|screen)|less blue|redshift|f ?lux|eye ?(?:saver|protection|strain|comfort)(?: mode)?",
    "waermeres_licht": r"(?:screen|light|display|colou?rs) (?:\w+ ){0,3}(?:warmer|too blue|so blue|too cold)",
    "waerme": r"warm\w*|cool\w*|colder|reddish|yellower|yellowish|colou?r temperature|orange",
    "zeitplan": r"all day(?: long)?|during the day|around the clock|always|right now|immediately|sunset|sunrise|schedule\w*|in the daytime",
    "abends": r"evenings?|at night|nights?|sunset|automatic\w*|dusk",
    "bildlaufleiste": r"scroll ?bars?|scrolling bars?|sliders? on the (?:side|edge)",
    "ausgehen": r"(?:turn|switch|go|goes|turns|switches|shut|shuts|going|turning|switching)(?: itself)? (?:\w+ ){0,3}off|black ?out|off after|blank\w*|sleep\w*|time ?out",
    "schwarz_werden": r"(?:go|goes|going|turn|turns|turning|get|gets) (?:\w+ )?(?:black|dark)|stays? (?:on|awake)|keep (?:\w+ ){0,3}on|leave (?:\w+ ){0,3}on",
    "anbleiben": r"never (?:\w+ ){0,3}(?:off|black|blank|sleep)|(?:not|don t|shouldn t|stop|doesn t) (?:\w+ ){0,5}(?:off|black|blank|sleep\w*)|(?:stays?|keep|leave) (?:\w+ ){0,4}(?:on|awake)(?: all the time| always)?|always (?:stays? )?on",
    "abdunkeln": r"dim(?! (?:the |my )?(?:screen|display))|dims|dimm(?:ed|ing)|darken\w*|(?:gets?|getting|goes|going|turns?) (?:\w+ )?(?:dimmer|darker|dim)",
    "helligkeit": r"bright\w*|darker|dimmer",
    "umgebungslicht": r"ambient(?: light)?|(?:light|lighting) (?:in|of) (?:the |my )?room|room light|light sensor|surroundings?|daylight",
    "fensterknoepfe": r"(?:window )?(?:close|minimi[sz]e|window|maximi[sz]e)(?: and (?:close|minimi[sz]e|maximi[sz]e))? (?:buttons?|controls?)|window (?:buttons?|controls?)|buttons? (?:to close|for closing|on (?:the )?windows?|in (?:the )?windows?|of (?:the )?windows?)|title ?bar buttons?|close (?:and|or) minimi[sz]e",
    "knopf": r"buttons?|controls?|icon to",
    "minimieren": r"minimi[sz]\w*|put away|hide the window|collapse\w*|iconify",
    "maximieren": r"maximi[sz]\w*|make (?:\w+ ){0,2}(?:big|bigger|full ?screen)|full ?screen|enlarge\w*|whole screen",
    "titelleiste": r"title ?bars?|window titles?|(?:top|header) of (?:a |the )?windows?|header ?bar",
    "einrasten": r"snap\w*|til(?:e|es|ed|ing)|dock(?:ing)? (?:to|at) the (?:edge|side)|side by side|half (?:of )?(?:the )?screen|stick to the (?:edge|side)|jump\w* to the (?:edge|side|corner)",
    "vorschlag": r"suggest\w*|propos\w*|offer\w*|other half",
    "abstand": r"gaps?|spac(?:e|ing) between|distance|margins?|padding",
    "fokus": r"focus\w*|activat\w* when|without clicking|follows? (?:the )?mouse",
    "aktiv": r"activ\w*|selected",
    "nach_vorn": r"(?:to the |in )?front|raise\w*|foreground|on top",
    "ueberfahren": r"hover\w*|move (?:\w+ ){0,3}over|when the (?:mouse|pointer) is over|point(?:ing)? at",
    "super": r"super(?: key)?|windows key|win(?: key)?|meta key",
    "tab_taste": r"alt ?(?:and|\+|plus)? ?tab\w*|tab key|window switcher|app switcher|when switching|switch(?:ing)? with tab",
    # Maus, Touchpad, Tastatur
    "maus": r"mouse|mice",
    "touchpad": r"touch ?pads?|track ?pads?",
    "mausrad": r"(?:mouse |scroll(?:ing)? )?wheel|scroll wheel",
    "maustasten_tauschen": r"(?:swap|switch|reverse|exchange)\w* (?:\w+ ){0,3}(?:mouse )?buttons?|(?:mouse )?buttons? (?:\w+ )?(?:swapped|reversed|switched)",
    "linkshaender": r"left ?handed\w*|lefty|left hand(?:er)?|with (?:my|the) (?:left|other)(?: hand)?",
    "rechtshaender": r"right ?handed\w*|right hand(?:er)?",
    "tempo": r"speed\w*|fast\w*|slow\w*|sensitiv\w*|quick\w*|sluggish|crawls?",
    "schnell": r"fast\w*|quick\w*|early|sooner",
    "langsam": r"slow\w*|more time|longer",
    "zu_schnell": r"i (?:m|am) (?:\w+ )?too slow|too (?:fast|quick\w*|soon|early)|(?:not|can t|isn t) (?:\w+ ){0,5}(?:so|that|as) (?:fast|quick\w*)|fast enough|quick\w* enough",
    "zu_langsam": r"too (?:slow\w*|late|long)|not fast enough",
    "spaeter": r"later|wait longer",
    "scrollen": r"scroll\w*",
    "richtung": r"direction|other way(?: round| around)?|invert\w*|revers\w*|flip\w*|opposite|upside down",
    "verkehrt": r"wrong(?: way)?|backwards?|inverted|reversed|opposite|natural\w*|upside down",
    "gewohnt": r"normal\w*|usual\w*|traditional\w*|classic\w*|the old way|like before",
    "beschleunigung": r"accelerat\w*",
    "doppelklick": r"double ?click\w*|click\w* twice",
    "einfachklick": r"single ?click\w*|(?:one|a single|just one) click|click\w* once",
    "mittelklick": r"middle ?(?:click\w*|mouse button|button)|(?:clicking|pressing) the (?:scroll )?wheel|wheel click",
    "einfuegen": r"past\w*|insert\w*",
    "beide": r"both|same time|together|simultaneously|left and right",
    "finden": r"(?:find|locate|see|spot)|los(?:e|t|ing)|where (?:is|s)|highlight\w*|ctrl|control key",
    "angeschlossen": r"plugged in|plug in|connected|attached|(?:when|if|while|as long as) (?:\w+ ){0,3}(?:mouse|external)|with a mouse",
    "tippen": r"tap\w*|touch(?:ing)? to click",
    "schreiben": r"typ(?:e|ing)|writing|palm|while i write",
    "rechtsklick": r"right ?click\w*|right (?:mouse )?button|secondary click|context menu",
    "zwei_finger": r"two ?fingers?|2 fingers?|both fingers",
    "ecke": r"corners?",
    "rand": r"edges?|sides?",
    "ziehen": r"drag\w*|drop",
    "tastatur": r"keyboards?",
    "tastaturbelegung": r"keyboard (?:layout|language)s?|key ?map|layouts?|y and z|z and y",
    "taste": r"keys?|key ?(?:press|stroke)\w*|letters?",
    "wiederholen": r"repeat\w*|(?:hold|held|holding|keep)(?: \w+){0,3}(?: down| pressed)?",
    "schreibmarke": r"text cursor|cursor|caret|insertion point|typing line",
    "blinken": r"blink\w*|flash\w*",
    "feststelltaste": r"caps ?(?:lock)?(?: key)?|shift ?lock",
    "strg": r"ctrl|control(?: key)?",
    "esc": r"esc|escape",
    "compose": r"compose(?: key)?|key for (?:special characters|accents)",
    "menuetaste": r"menu key",
    "alt_taste": r"(?:right )?alt(?: key)?|alt ?gr",
    "ziffernblock": r"num(?:ber|eric)? ?(?:lock|pad|block|key ?pad)|key ?pad",
    "taste_e": r"\be\b",
    "nummer": r"\d+x?|numbers?|digits?|two|three|four|five|six|seven|eight|nine|ten|twelve",
    # Ton, Energie, Meldungen
    "ton": r"sound|audio|music",
    "klang": r"sounds?|noises?|beeps?|click(?:ing)? (?:sounds?|noises?)",
    "systemklang": r"system sounds?|(?:alert|notification|warning|event|error) (?:sounds?|noises?|tones?)|(?:sounds?|noises?|beep\w*|pings?|dings?) (?:when|for|on|with|whenever) (?:\w+ ){0,3}(?:notifications?|alerts?|messages?|events?|errors?|warnings?)|beep\w*|ping\w*|ding|chimes?",
    "mikrofon": r"mic(?:rophone)?s?|mike",
    "stumm": r"mute\w*|silence\w*",
    "lautstaerke": r"volume|loud\w*|quiet\w*|hear",
    "ueber_100": r"(?:over|above|beyond|past|more than|louder than) (?:100|a hundred|one hundred|the maximum) ?(?:%|percent)?|over ?amplif\w*|boost\w*",
    "ausgang": r"outputs?|audio device|sound device",
    "lautsprecher": r"(?:loud)?speakers?",
    "kopfhoerer": r"headphones?|headset\w*|ear ?(?:buds|phones)",
    "ueber": r"(?:through|over|from|via|out of|to) (?:the |my )?(?=headphones|headset|speakers?|earbuds|tv|monitor)|comes? (?:from|out of|through)",
    "verbinden": r"connect\w*|pair\w*",
    "ein_aus_taste": r"(?:power|on ?off|on and off) (?:button|switch|key)|button (?:to turn|that turns) (?:\w+ ){0,3}(?:on|off)",
    "fragen": r"ask\w*|prompt\w*",
    "bereitschaft": r"stand ?by|sleep\w*|suspend\w*|hibernat\w*",
    "meldung": r"notifications?|alerts?|messages?|pop ?ups?",
    "sperrbildschirm": r"lock ?screen\w*|locked screen|(?:when|while) (?:\w+ ){0,3}locked|login screen",
    "spende": r"donat\w*",
    "pause": r"breaks?|rest|pauses?",
    "augen": r"eyes?|eyesight",
    "bewegen": r"mov(?:e|ement|ing)|stand up|stretch\w*|walk",
    "erinnern": r"remind\w*|tell me",
    "bildschirmzeit": r"screen ?time|(?:how long|time) i (?:spend|use|sit)(?: at| on| in front of)?",
    "grenze": r"limit\w*|at most|maximum|no more than|restrict\w*|max",
    # Privatsphäre, Dateien
    "zuletzt_benutzt": r"(?:recent(?:ly)?|last) (?:used |opened )?(?:files?|documents?|items?|used|opened)|file history|history of (?:my )?(?:files|documents)|(?:files|documents) i (?:\w+ )?(?:opened|used) (?:last|recently)",
    "merken": r"remember\w*|track\w*|record\w*|log(?:ging|s)?|keep\w*|sav(?:e|ing)",
    "oft": r"often|frequent\w*|most|usage|i use",
    "tage": r"days?|weeks?|months?",
    "woche": r"(?:a |one )?week",
    "monat": r"(?:a |one )?month",
    "standort": r"location\w*|gps|where i (?:am|live)|which city|what city|whereabouts|position",
    "kamera": r"cameras?|web ?cams?",
    "erlauben": r"allow\w*|permit\w*|access\w*|(?:may|can) (?:use|access)|let",
    "versteckte_dateien": r"(?:hidden|invisible) (?:\w+ )?(?:files?|folders?|items?|stuff)|dot ?files",
    "dateien": r"files?(?! manager)|file (?:manager|browser|explorer)|explorer|nautilus",
    "ordner": r"folders?|director(?:y|ies)",
    "ordner_neu": r"(?:create|make|add|new)(?: me)?(?: an?| the)? (?:new )?(?:folder|directory)",
    "zuerst": r"first|before (?:the )?files|at the top|on top",
    "ordner_vor": r"(?:folders?|directories) (?:[\w.]+ ){0,6}(?:top|first|before|above|ahead of) (?:[\w.]+ ){0,6}files?",
    "gemischt": r"mix\w*|together|in between",
    "ansicht_liste": r"(?:as (?:a )?|in (?:a )?)?list(?: view| form)?|details view|table",
    "ansicht_symbole": r"(?:as|in) (?:an? )?(?:icons?|grid|tiles|thumbnails)|(?:icons?|grid|tiles) view",
    "sortieren": r"sort\w*|order\w*|arrang\w*|by (?:name|date|size|type|kind)",
    "ordnen": r"tidy|neat\w*|aligned?|arranged?|keep (?:\w+ ){0,3}(?:order|tidy|arranged)|grid|mess\w*|organi[sz]ed",
    "frei": r"free\w*|anywhere|wherever i (?:want|like)|move (?:\w+ ){0,2}myself",
    "stapel": r"stack\w*|group\w*|pile\w*",
    "neueste": r"newest|latest|most recent|recent first",
    "art": r"type|kind|extension",
    "aufklappen": r"expand\w*|tree(?: view)?|unfold\w*|fold out",
    "pfad": r"paths?|address",
    "adresszeile": r"(?:address|location|path) ?(?:bar|field|line)",
    "eintippen": r"typ(?:e|ing)|enter|as text|text field|edit",
    "vorschaubild": r"thumbnails?|(?:image|photo|picture|file|video) previews?|previews? (?:of|for) (?:\w+ )?(?:images?|photos?|pictures?|files?|documents?|videos?)|preview images?|preview pictures?",
    "anzahl": r"number of|count\w*|how many",
    "suche": r"search\w*",
    "unterordner": r"sub ?(?:folders?|director(?:y|ies))|deeper|nested folders?",
    "genau": r"exact\w*|detailed|precise|full|with (?:the )?time",
    "einfach": r"simple|short\w*|brief",
    "verknuepfung": r"shortcuts?(?! key)|(?:sym|symbolic )?links?",
    "packen": r"compress\w*|zip\w*|pack\w*|archives?",
    "zip": r"zip", "tar": r"tar\w*|xz", "siebenzip": r"7 ?z(?:ip)?|seven ?zip",
    "downloads": r"downloads?(?: folder)?|downloaded files", "dokumente": r"documents?(?: folder)?", "bilder": r"pictures?|photos?|images?", "musik": r"music|songs?", "videos": r"videos?|films?|movies?",
    "oeffnen": r"open\w*|show(?= (?:me|my))|go to|take me to|jump to",
    "auswerfen": r"eject\w*|safely remove|remove (?:\w+ ){0,3}safely|unmount\w*|(?:unplug|pull out|take out|disconnect) (?:\w+ ){0,3}(?:stick|drive|disk|usb|card)",
    "einstecken": r"plug\w* (?:\w+ ){0,5}in|insert\w*|connect\w*|attach\w*|plug in",
    "eingehaengt": r"mount\w*|(?:not|un)(?: )?mounted|all drives|(?:not|aren t|are not) (?:open|in use)|automatically (?:connect|detect)",
    # Netz, Drucker
    "wlan": r"wi ?fi|wlan|wireless(?: network)?",
    "passwort": r"password|passphrase|key",
    "angaben": r"details|data",
    "flugmodus": r"(?:air ?plane|flight|aero ?plane) mode|on (?:a|the) plane",
    "vpn": r"vpn",
    "trennen": r"disconnect\w*|off|end|stop|close",
    "einrichten": r"set ?up|add|create|configure|new",
    "drucker": r"printers?",
    "druckauftrag": r"print ?(?:jobs?|queue|ing)|what is (?:being )?print\w*|print(?:er)? queue|(?:document|page)s? (?:\w+ )?(?:stuck|waiting) (?:\w+ )?print\w*",
    "abbrechen": r"cancel\w*|stop\w*|abort\w*|clear|delete|remove|get rid of",
    # Barrierefreiheit
    "barrierefrei": r"accessibility|universal access|assistive",
    "vorlesen": r"screen ?reader|read (?:\w+ ){0,5}(?:aloud|out loud|out|to me)|speech output|orca|blind|narrator|text to speech",
    "lupe": r"magnif\w*|zoom\w*|screen lens",
    "bildschirmtastatur": r"on ?screen keyboard|virtual keyboard|touch keyboard|keyboard\b.{0,40}\bon (?:the |my )?(?:screen|display)|type with (?:the )?mouse",
    "schalter_wort": r"switch(?:es)?|toggles?|(?:for )?on and off",
    "zeichen": r"symbols?|shapes?|signs?|marks?|i and o",
    "einrastfunktion": r"sticky ?keys|one key at a time|one after (?:the other|another)|(?:can t|cannot) (?:\w+ ){0,5}(?:same time|at once|together)|(?:with )?(?:only )?one hand",
    "traege": r"slow ?keys|(?:accept|register|react) (?:\w+ ){0,5}(?:longer|held|after)|(?:hold|press)\w* (?:\w+ )?longer|accidental (?:key|press)\w*",
    "doppelt": r"double\w*|twice|bounce ?keys|trembl\w*|shaky|shaking|repeated",
    "steuern": r"control\w*|move|steer",
    "aufblitzen": r"flash\w*(?: (?:the )?screen)?|visual (?:alerts?|bell|warnings?)|deaf|hard of hearing|blink (?:\w+ ){0,3}instead",
    "stehenbleiben": r"hover\w* (?:to )?click|dwell\w*|(?:click\w*|stops?) (?:\w+ ){0,5}(?:stops?|still|without (?:pressing|a button))|stand\w* still|stays? still|automatic\w* click\w*|click\w* automatic\w*|without pressing",
    "halten": r"hold\w*(?: down)?|long ?(?:press\w*|click\w*)|press and hold|held",
    "klick": r"click\w*",
    # Programme
    "anheften": r"(?:un)?pin\w*|favou?rit\w*|add|keep|to the (?:dock|side ?bar|task ?bar)|(?:put|stay|always) (?:\w+ ){0,3}(?:in|on)",
    "angeheftet": r"pinned|favou?rites?",
    "abloesen": r"unpin\w*|remove|take|off|out of|no longer|not|away|get rid of|from the (?:dock|side ?bar|task ?bar)",
    "starten": r"start\w*|launch\w*|open\w*|run\w*|auto ?start\w*|boot\w*",
    "anmelden": r"log ?(?:in|on|ging in)|sign ?in|start ?up|boot\w*|turn(?:ing)? on|auto ?start\w*|with (?:the )?(?:computer|system)|when (?:i|the computer) (?:log|start|turn)\w*",
    "zeigen_was": r"what|which|list|show",
    "standard_programm": r"defaults?|always (?:open\w* |use |with |in )?|standard|preferred|(?:links?|web ?pages?|websites?|mails?|e ?mails?|pdfs?|pictures?|photos?|videos?|music|text files|songs?|movies?) (?:\w+ ){0,4}(?:with|in)",
    "offen": r"open|opened|running|active",
    "welche": r"which|what|how many|list|show",
    # Auskunft
    "rechner_welcher": r"(?:what|which) (?:(?:kind|sort|type|model|of|is|this|my|a) )*(?:computer|pc|laptop|machine|hardware|model|notebook|device)|hardware|specs|specifications?|(?:system|computer|pc|laptop|machine|device) (?:info\w*|details|specs|model)|about (?:this|my) (?:computer|pc|laptop|machine|system)|name of (?:my|this) (?:computer|pc|laptop)|(?:computer|pc|laptop) called",
    "ubuntu_fassung": r"(?:which|what) (?:version of )?(?:ubuntu|linux|operating system|kernel|os)(?: version)?|ubuntu version|version of (?:ubuntu|linux)|kernel version|linux version",
    "prozessor": r"(?:which|what|what kind of) (?:processor|cpu)",
    "grafikkarte": r"(?:which|what|what kind of) (?:graphics?(?: card| chip)?|gpu|video card)",
    "arbeitsspeicher_wieviel": r"how much (?:ram|memory)",
    "ip_adresse": r"ip(?: address)?|network address",
    "internet_pruefen": r"(?:check|test)\w* (?:\w+ ){0,2}(?:internet|network|connection|wi ?fi)|(?:internet|network|connection|wi ?fi) (?:\w+ ){0,3}(?:working|down|up|broken|ok|slow|connected|work)|(?:am i|are we|is (?:the|this|my) (?:computer|pc|laptop)) (?:\w+ )?(?:online|connected)|(?:do i have|have i got) (?:an? )?(?:internet|network|connection)|no internet",
    "wlan_welches": r"(?:which|what) (?:wi ?fi|network|wireless)|name of (?:the |my )?(?:wi ?fi|network)|wi ?fi (?:name|signal|strength|reception)|how good is (?:the |my )?(?:wi ?fi|signal|reception)",
    "zustand": r"condition|health\w*|broken|worn|lifespan|how (?:is|good)|wear",
    "stand": r"(?:battery )?(?:level|charge|status)|how full|how long (?:\w+ ){0,5}(?:last|left)|charging|charged|time left|remaining",
    "wieviel": r"how (?:much|full|long)",
    "auslastung": r"(?:cpu|memory|ram|system|processor) (?:usage|load)|(?:what|which|who) (?:\w+ ){0,7}(?:slow\w*|using|hogging|eating|consuming|busy)|why (?:\w+ ){0,6}(?:slow\w*|sluggish|lagg\w*|loud|freez\w*|hang\w*)|(?:computer|pc|laptop|system|machine) (?:\w+ ){0,4}(?:slow|sluggish|lagg\w*|freez\w*|hang\w*)|(?:running|active) processes|processes|task ?manager|system ?monitor|top|htop",
    "temperatur": r"temperature|how (?:hot|warm)|overheat\w*|too (?:hot|warm)|(?:computer|pc|laptop|processor|cpu) (?:\w+ ){0,3}(?:hot|warm|burning)",
    "laufzeit": r"uptime|(?:since when|how long) (?:\w+ ){0,5}(?:running|been on|on|up|turned on)|when (?:\w+ ){0,5}(?:last (?:restart\w*|reboot\w*|start\w*)|restarted|rebooted)|last (?:restart|reboot)",
    "startdauer": r"(?:boot|start ?up) (?:time|duration)|(?:start\w*|boot\w*|turning on) (?:\w+ ){0,5}(?:long|slow\w*|ages|forever)|(?:long|slow\w*|ages|forever) (?:\w+ ){0,5}(?:start\w*|boot\w*|turn on|come up)",
    "wie_spaet": r"what (?:s |is )?(?:the )?time(?: is it)?|what (?:day|date|week)(?: is it| is today| number)?|which (?:day|week)|what s the (?:date|day|time)|current (?:time|date)|today s date|(?:time|date) (?:now|today)",
    # Sitzung
    "rechner_aus": r"shut ?(?:\w+ ){0,3}down|(?:turn|switch|power) (?:\w+ ){0,3}off (?:the |my |this )?(?:computer|pc|laptop|machine|system)|(?:turn|switch|power) (?:the |my |this )?(?:computer|pc|laptop|machine|system) off|power (?:off|down)",
    "rechner_neu": r"restart\w*|reboot\w*|start (?:\w+ ){0,3}(?:again|afresh|over)",
    "abmelden": r"log ?(?:me )?(?:out|off)|sign ?(?:me )?out|switch user|end (?:the |my )?session",
    # Orte, Mengen, Werte
    "ort": r"position|place\w*|mov(?:e|ed|ing)|put|locat\w*|where",
    "ort_links": r"left(?: hand)?(?: side)?", "ort_rechts": r"right(?: hand)?(?: side)?", "ort_unten": r"bottom|lower|below|down(?= (?:to|at))", "ort_oben": r"top|upper|above",
    "anfang": r"start|beginning|top|front|first", "ende": r"end|bottom|last|back",
    "mitte": r"middle|cent(?:er|re)\w*",
    "groesse": r"(?:text |font |icon |cursor )?size\w*|big\w*|larg\w*|small\w*|tiny|huge|enlarge\w*|shrink\w*|wid(?:er|e)|thick\w*|thin\w*|narrow\w*",
    "gross": r"big\w*|larg\w*", "groesser": r"bigger|larger|enlarge\w*|too small", "klein": r"small\w*|shrink\w*", "winzig": r"tiny|very small|mini\w*",
    "riesig": r"huge|very (?:big|large)|extra large|giant|enormous|even bigger", "am_groessten": r"biggest|largest|as (?:big|large) as possible|maximum", "auch": r"also|too|as well|include|including",
    "mittel": r"medium|a (?:bit|little) (?:bigger|larger)|middle size",
    "mehr": r"(?<!no )(?<!any )more(?! than)|stronger|higher|increase\w*", "weniger": r"less|weaker|lower|decrease\w*|reduce\w*",
    "stark": r"strong\w*|intense", "schwach": r"weak\w*|slight\w*|subtle|gentle|light(?:er|ly)",
    "durchsichtig": r"transparen\w*|see ?through|translucent|opaque", "deckkraft": r"opacity",
    "verstecken": r"(?:auto(?:matically)? ?)?hid(?:e|es|ing|den)|disappear\w*|auto ?hide|vanish\w*",
    "immer_sichtbar": r"always (?:\w+ )?(?:visible|show\w*|there|on|displayed|stay\w*)|permanent\w*|(?:should|must) (?:\w+ )?(?:stay|remain)|stay visible|keep (?:\w+ ){0,3}visible",
    "ganzer_rand": r"(?:full|whole|entire|complete) (?:\w+ )?(?:height|width|length|edge|side|screen)|(?:top|bottom) to (?:top|bottom)|panel mode|stretch\w*|all the way",
    "nur_noetig": r"(?:only )?as (?:long|wide|big) as (?:needed|necessary)|not (?:the )?(?:full|whole|entire)|shorter|floating",
    "alle": r"all|every|each|both|everywhere", "nur": r"only|just|solely", "immer": r"always|all the time|unlimited|forever|all day(?: long)?|around the clock", "sofort": r"right now|immediately|now",
    "nie": r"never|not at all|(?:it|that) (?:should|must) ?(?:not|n t) (?:do that|happen)|i don t want (?:that|it|this)|(?:make|should) (?:it |that )?stop",
    "nichts": r"nothing|disabl\w*|no (?:function|effect|action)|off|none|not|don t|no",
    "standard": r"defaults?|normal\w*|like (?:before|usual)|usual|original\w*|regular",
    "automatisch": r"automatic\w*|by itself|on its own|adapt\w*|adjust\w*",
    "von_hand": r"manual\w*|by hand|myself", "nach_bedarf": r"on demand|as needed|when needed|dynamic\w*", "feste_zahl": r"fixed(?: number)?|static|always the same number", "fest": r"fixed|attach\w*|stuck",
    "wechseln": r"switch\w*|cycl\w*|chang\w*|flip through", "vorschau": r"previews?", "punkte": r"dots?", "striche": r"dashes|lines?", "balken": r"bars?|solid",
    "zeigen": r"show\w*|display\w*|visible|see|on|enabl\w*|turn on|activat\w*", "ausschalten": r"(?:turn|switch) (?:\w+ ){0,3}off|disabl\w*|off|power off",
    "dunkel": r"dark\w*|black", "hell": r"light\w*|white|bright",
    "montag": r"mondays?", "sonntag": r"sundays?",
    "format_24": r"24 ?(?:hours?|h|hrs?)(?: (?:clock|format|time))?|military time|twenty ?four hours?\w*", "format_12": r"12 ?(?:hours?|h|hrs?)(?: (?:clock|format|time))?|am (?:and|or)? ?pm|twelve hours?\w*",
    "hintergrund": r"backgrounds?|wallpapers?",
    "f_orange": r"orange", "f_blau": r"blue\w*|navy", "f_tuerkis": r"teal|turquoise|cyan", "f_gruen": r"green\w*", "f_gelb": r"yellow\w*", "f_rot": r"red(?:dish)?", "f_pink": r"pink|magenta", "f_lila": r"purple|violet|lilac",
    "f_grau": r"gr[ae]y(?:ish)?(?: green)?|sage|slate", "f_braun": r"brown\w*",
    "s_deutsch": r"german", "s_schweiz": r"swiss|switzerland", "s_oesterreich": r"austrian?", "s_englisch": r"english|qwerty", "s_usa": r"american|us|usa|united states", "s_britisch": r"british|uk",
    "s_spanisch": r"spanish", "s_lateinamerika": r"latin americ\w*", "s_franzoesisch": r"french|azerty", "s_italienisch": r"italian", "s_portugiesisch": r"portuguese", "s_niederlaendisch": r"dutch", "s_polnisch": r"polish",
    "s_tuerkisch": r"turkish", "s_russisch": r"russian|cyrillic", "s_ukrainisch": r"ukrainian", "s_arabisch": r"arabic",
}
WEG = (r"off(?! (?:the|my|a)\b)|away|gone|hid(?:e|es|den|ing)|(?:re)?mov(?:e|ed) (?:\w+ ){0,6}(?:from|off|out)|remov\w*|delet\w*|get rid of|disappear\w*|vanish\w*|disabl\w*|deactivat\w*|(?:turn|switch|shut)\w* (?:\w+ ){0,6}off(?! (?:the|my)\b)"
       r"|(?:turn|switch|shut)\w* off|stop\w*|block\w*|forbid\w*|prevent\w*|suppress\w*|quit|end|mut(?:e|ed|ing)|tak(?:e|en) (?:\w+ ){0,6}(?:out|off|away|from)|(?:don t|do not|doesn t|no longer|not|never) (?:want|need|like)|cancel\w*|leave (?:\w+ ){0,4}out|out of (?:the|my)")
STOERT = r"annoy\w*|bother\w*|irritat\w*|distract\w*|ugly|unnecessary|useless|superfluous|in the way|too (?:much|many)|hate\w*|stupid|driv\w* me (?:mad|crazy|nuts)|by (?:accident|mistake)|accidental\w*|nervous|sick of|tired of|keeps|i keep|unwanted"
NICHT = r"not|no|never|don t|doesn t|didn t|won t|shouldn t|isn t|aren t|nobody|no ?one|without|nothing|none|no longer|any ?more"
DOCH = r"show\w*|display\w*|visible|appear\w*|see|on(?! (?:the|my|a|an|this|that|all|both|every|each|it|them|top|its|_))|enabl\w*|activat\w*|allow\w*|bring|add|offer\w*|create\w*|want|need|would like|d like|like|use|let|miss\w*|(?:turn|switch)\w* (?:\w+ ){0,5}on(?! (?:the|my)\b)"
WIEDER = r"again|back"
MEHR = (r"(?<!too )(?:bigger|larger)|higher|(?<!no )(?<!any )more(?! than)|faster|quicker|stronger|up|increas\w*|rais\w*|enlarg\w*|speed up|too (?:small\w*|tiny|slow\w*|low|weak|short|narrow|quiet|thin|dark|little)|(?:so|very|really|quite|pretty|extremely) (?:slow\w*|small|tiny|quiet|weak)|tiny|longer|wider|thicker"
        r"|sluggish|crawl\w*|louder|(?:can t|cannot|can hardly|can barely|hard to|difficult to|hardly|barely) (?:\w+ ){0,2}(?:read|see|hear|recogni[sz]e|understand)|unreadable|opaque|big")
WENIGER = (r"smaller|lower|less|slower|weaker|down|decreas\w*|reduc\w*|shrink\w*|too (?:big|large|huge|fast|quick|sensitive|high|much|strong|long|thick|wide|loud|bright)|(?:so|very|really|quite|pretty|extremely) (?:fast|big|huge|large|sensitive|loud)|huge|shorter|narrower|quieter|(?:more )?transparen\w*"
           r"|see ?through|slow down|thinner|small|flies|races")
FEHLT = (r"(?:can t|cannot|don t|do not) (?:\w+ )?(?:see|find|hear)(?! me\b)|(?:is|are|s|re) (?:\w+ ){0,5}(?:not|no longer) (?:\w+ )?(?:shown|showing|displayed|visible|there|appearing)|(?:isn t|aren t|doesn t) (?:\w+ )?(?:shown?|showing|displayed|visible|there|appear\w*)|(?:is|are|has|have) (?:\w+ ){0,5}(?:gone|disappeared|vanished)|missing"
         r"|(?:have|has|there (?:is|are|s)) no")
KANN_NICHT = r" (?:because i can t)\b"
NEBENSATZ = (r"tak(?:es|ing) (?:\w+ ){0,4}(?:space|room)|(?:when|while|if|as long as) (?:i|you|nobody) (?:\w+ ){0,3}(?:not|don t|am not|m not) (?:\w+ )?(?:need\w*|us(?:e|ing))(?: it| them| that)?|(?:when|while|if) (?:i|nobody|no one) (?:[a-z]+ ){0,3}(?:nothing|anything)"
             r"|when (?:it s |it is |they re |they are )?not (?:needed|in use)|when idle")
ZU = "too "
ARTIKEL = r"the|a|an|at|on|in|so|more|too|to"
ORDNERNAME = (r"\b(?:called|named|with the name|name:?)\s+(\S.*?)(?:\s+(?:on|in|under)\s+(?:the|my)\s.*)?$", r"\b(?:folder|directory)\s+(?:for\s+(?:my\s+|the\s+)?)?(?!on |in |called|named|with)(\S.*?)(?:\s+(?:on|in|under)\s+(?:the|my)\s.*)?$")
WIE = r"^(?:how (?:do|can|to|would|should)|where (?:do|can))\b"       # „Wie richte ich … ein?“: Dann hilft die Ubuntu-Anleitung mehr als eine offene Einstellungsseite
BEFEHL = r"\b(?:commands?|command line|terminal|console)\b"       # „Mit welchem Befehl sehe ich …?“ will eine Antwort und keinen Knopf
NICHT_MIT = r"(?:and |but )?not(?: with| in)?|instead of|rather than"
HALBE = {r"half an hour|half hour": "30 minutes", r"(?:a )?quarter of an hour|quarter hour": "15 minutes"}
ZEITWORT = r"minute|day|week"
BEKANNTES = r"the|my|these|those"
DASS = r"that|people|anyone|anybody|others"
WISSEN = r"^(?:what (?:is|are|does|s) (?!(?:the|my) (?:time|date|day|ip|temperature)|(?:slowing|using|making|starting|eating|being|wrong))|who|explain\w*|how does|how do (?:\w+ )?work|define|translat\w*|what s the difference|why (?:is|are|do) (?:there|people))"
SO = r"(?:so|as|too)"
SONDERN = r"but|rather|instead|should|would like|d like|want|need|prefer|to"
STATT = r"instead of|rather than|not|no longer|from|is|are|was|were|currently|don t want|away from"
STANDARDARTEN = {"browser": r"links?|web ?pages?|websites?|internet|web|browser\w*|browsing", "mail": r"mails?|e ?mails?|mail program", "musik": r"music|songs?|mp3s?|audio", "video": r"videos?|films?|movies?|mp4s?",
                 "bilder": r"pictures?|photos?|images?|jpgs?|pngs?", "pdf": r"pdfs?", "text": r"texts?|text files?|txt"}
FUELLWORTE_KATALOG = """he she him her his they them their should shall might must may if because so very quite really bit little rather some hello hi hey thanks thank wichtel ok okay yes no not don doesn isn aren won didn
make makes making set sets setting settings turn turns switch change changes changing function option feature ubuntu computer pc laptop machine system possible way let lets gets getting want wants wanted would like
likes love prefer needs needed always also too still even never when while until as than but rather instead any more anymore longer without keep keeps keeping using use used own into onto off up down out over under
happen happens happening comes come goes go going work works actually kind sort stuff thing things everytime every time simply properly different currently d ve automatically"""
