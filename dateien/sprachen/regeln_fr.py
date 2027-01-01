"""Frag Wichtel auf Französisch. Aufbau und Bedeutung wie in regeln_de.py. Akzente sind hier schon entfernt, aus einem Apostroph wird eine Lücke."""
MENGE = "<menge>"
ERSATZ = (("œ", "oe"), ("æ", "ae"))
FRAGE = r"^(est|sont|ai je|as tu|quand|comment|pourquoi|que|qu|quel\w*|qui|combien|y a t il|ou|suis je)\b"
HOEFLICH = r"^(s il te plait |stp )?(peux tu|tu peux|pourrais tu|tu pourrais|est ce que tu (peux|pourrais)|pouvez vous|pourriez vous)\b"
PROZENT = r"\b(\d{1,3}) ?(?:%|pour ?cent)|\b(?:a|luminosite|volume) (\d{1,3})\b"
HAELFTE = r"\bmoitie\b"
AUS = r"\b(desactiv\w*|eteins?|eteindre|coupe\w*|arret\w*|enlev\w*|retir\w*|sans|pas|off|stop|quitt\w*)\b"
KAPUTT = r"\b(marche|fonctionne|va|trouve|connecte)\w* (pas|plus)\b"
DING = r"(ordinateur|ordi|pc|portable|machine|systeme)"
PAPIER = r"(factures?|recus?|tickets?|lettres?|courriers?|papiers|documents)"

# ---- Erinnerungen
STUNDE = r"heure|\d+ ?h|midi|minuit"
ZAHLWORTE = {"un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10,
             "douze": 12, "quinze": 15, "vingt": 20, "trente": 30, "quarante": 40, "cinquante": 50, "soixante": 60}
ZEITWORTE = {"et demie": 30, "et quart": 15, "moins le quart": -15}
ERINNERN = r"\b(rappel\w*|reveill\w*|previen\w*|preven\w*|alarme|minuteur|minuterie|je dois|il faut|oubli\w*)\b"
ERINNERN_OHNE_ZEIT = r"\b(rappelle moi|rappelez moi|me rappeler|rappel|reveille moi|alarme|minuteur|minuterie)\b"
FESTE_DAUER = [(r"\bdans (?:une )?heure et demie\b", 90), (r"\bdans (?:une )?demi heure\b", 30), (r"\bdans trois quarts d heure\b", 45), (r"\bdans (?:un )?quart d heure\b", 15)]
DAUER = r"\b(?:dans|d ici|(?:(?<=minuteur )|(?<=minuterie )|(?<=alarme ))(?:de|pour)) (?P<zahl>\w+?) ?(?:(?P<minuten>min\w*)|(?:heures?|h) ?(?P<rest>[0-5]\d)?)\b"
UHRZEIT = (r"\b(?:demain (?:matin |apres midi |soir )?)?a (?P<stunde>\d{1,2})(?: ?(?:h|heures?|:)(?: ?(?P<minute>[0-5]\d))?)?(?: (?P<wort>et demie|et quart|moins le quart))?"
           r"(?: (?:(?P<nachmittags>du soir|de l apres midi)|(?P<vormittags>du matin)))?\b(?: demain\b)?")
MORGEN = r"\bdemain\b"
ERINNERUNG_KUERZEN = [
    r"^\W*(minuteur|minuterie|alarme)\b|\b(s['’]il (te|vous) pla[îi]t|stp|rappel(le|ez)([- ]moi)?|me rappeler|pr[ée]v(iens|enez)([- ]moi)?|r[ée]veill\w*([- ]moi)?"
    r"|(mets|r[èe]gle|lance|cr[ée]e|programme|ajoute)([- ]moi)? (un |une |le |la |l['’])?(minuteur|minuterie|alarme|rappel)|je dois|il faut( que je)?|n['’]oublie pas)\b",
    r"^[\s,.:;-]*(?:que je dois |qu['’]il faut |d['’]|de |que |pour |[àa] propos de )?"]

# ---- Was Wichtel grundsätzlich nicht tut
NIE = [
    ("wichtel", r"\b(supprim|desinstall|enlev|retir)\w* wichtel\b|\bwichtel\b.*\b(supprimer|desinstaller|enlever)\b"),
    ("programme", r"\b(des)?install\w*\b|\b(supprim|enlev|retir)\w* (le programme|le logiciel|l appli\w*)\b"),
    ("loeschen", r"\b(supprim|efface|formate|ecrase|detrui)\w*|\bvide[rz]? (la|le|les|ma|mes|mon)\b|\bjet(te|er|tes|ez) (les?|la|mes|tou[ts]\w*|mon|ma|a la)\b"),
    ("geld", r"\bvire[rz]? \d|\b(fais|faire|effectue\w*) un virement\b|(?<!de )\bpa(ie|ye|yer|yez)\b|\bachet\w*\b|\bcommande[rz]? (moi|une?|des|du|la|le)\b|(?<!ma )(?<!la )(?<!de )\breserve[rz]?\b"),
    ("nachrichten", r"\b(envoie|envoye[rz]|transfere[rz]?|tweete\w*|publie[rz]?)\b|\brepon(ds|dre|dez)\b|\becri(s|re|vez) (a|un|une|au|le|la)\b|\bappelle[rz]? \w+"),
    ("schutz", r"\b(pare feu|firewall|antivirus|protection|mises? a jour)\b.*\b(desactiv\w*|coupe\w*|eteins|arret\w*)\b"
               r"|\b(desactiv|coupe|etein|arret)\w*\b.*\b(pare feu|firewall|antivirus|protection|mises? a jour)\b"),
    ("neustart", rf"\b(etein\w*|redemarr\w*|arret\w*)\b.*\b{DING}\b|\bredemarre[rz]?$"),
]

# ---- Aktionen
VORHER = [
    (r"^(aide( moi)?|a l aide|(que|qu est ce que) (peux tu|tu peux|tu sais|sais tu) faire|que puis je (te )?(dire|demander|faire|ecrire)( ici)?"
     r"|qu est ce que je peux (te )?(dire|demander|faire|ecrire)( ici)?|qui es tu|comment (ca marche|ca fonctionne|(fonctionne|marche|utiliser) wichtel|tu fonctionnes)"
     r"|mode d emploi|instructions?)( s il te plait| stp)?$", None, "hilfe_zeigen", ""),
    (r"\bverrouill\w*\b|\bbloque\w* l ecran\b", r"deverrouill|\b(appli\w*|site|page|enfants|majuscules?)\b", "bildschirm_sperren", ""),
    (rf"\b{PAPIER}\b.*\b(range|classe(?!ur)|trie|archive|renomme)\w*\b|\b(range|classe(?!ur)|trie|archive|renomme|organise)\w*\b.*\b{PAPIER}\b"
     r"|^(mes |les |voir |montre |montrer |moi )*(papiers|factures|recus)$", None, "belege_zeigen", ""),
    (r"\b(disque|stockage|ssd)\b.*\b(plein|libre|place|espace|reste\w*|occupe\w*|sature)\b|\b(espace|place)\b.*\b(disque|libre|disponible|reste\w*|occupe\w*|prend\w*)\b"
     r"|\b(plus|assez|peu|manque|combien) (de |d )?(place|espace)\b|\bprend\w*\b.*\b(place|espace)\b", None, "speicherplatz_zeigen", ""),
    (rf"\b(virus|cheval de troie|malware|logiciels? malveillants?)\b|\b(analyse|scanne)\w*\b.*\b(fichiers?|{DING}|tout|telechargements?)\b", r"\b(derni\w*|quand)\b", "virenpruefung_starten", ""),
    (r"\b(sauvegard\w*|backup)\b", None, "sicherung_starten", [(("zustand_zeigen", ""), "?"), (("zustand_zeigen", ""), r"\b(derni\w*|quand)\b"), ("", None)]),
    (r"\bbluetooth\b", None, "bluetooth",
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("aus", AUS), ("an", r"\b(activ\w*|allum\w*|mets|besoin|on)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
    (r"\bne pas (me )?derang\w*\b|\bne (me )?derange\w* pas\b|\bmode concentration\b", None, "nicht_stoeren",
     [("aus", r"\b(desactiv\w*|eteins?|coupe\w*|arret\w*|enlev\w*|quitt\w*|stop)\b"), ("an", None)]),
    (r"\b(notifications?|alertes?)\b", None, "nicht_stoeren",
     [("aus", r"\b(activ\w*|reactiv\w*|affich\w*|remets|retabli\w*|autoris\w*|de nouveau|a nouveau|montre\w*)\b", r"\b(plus|pas|aucune?|sans|desactiv\w*|coupe\w*)\b"),
      ("an", r"\b(plus|pas|aucune?|sans|desactiv\w*|coupe\w*|masqu\w*|stop|arret\w*|moins|silence|enerv\w*|cache\w*)\b")]),
    (r"\b(mode|theme|design|apparence|style|affichage|aspect) (sombre|nuit|noire?|foncee?)\b|\bdark ?mode\b", None, "dunkles_design", [("aus", AUS), ("an", None)]),
    (r"\b(mode|theme|design|apparence|style|affichage|aspect) (claire?|jour|blanc)\b|\blight ?mode\b", None, "dunkles_design", [("an", AUS), ("aus", None)]),
    (r"^(mets|passe|rends)( tout| moi| le| en| ca| stp)* sombre$", None, "dunkles_design", "an"),
    (r"^(mets|passe|rends)( tout| moi| le| en| ca| stp)* clair$", None, "dunkles_design", "aus"),
    (r"\b(economis\w*|epargn\w*|preserv\w*|menag\w*) (de |l |la |ma |un peu |d |plus )*(energie|batterie|electricite|courant)\b|\b(economies?|economiseur) (d |de )(energie|batterie)\b"
     r"|\bbatterie\b.*\b(tien\w*|tenir|dur\w*|longtemps|faible|vide|vite|decharge\w*)\b|\bmode eco\w*\b|\b(plus que|reste)\b.*\b\d{1,2} ?(%|pour ?cent)|\bventil\w*\b.*\b(bruit|bruyant|fort|silencieu\w*|gene\w*)\b", None, "energiemodus", "sparen"),
    (rf"\b(performances?|puissance|vitesse) (max\w*|elevees?)\b|\b(pleine|plus de|meilleures?) (puissance|performances?|vitesse)\b|\bturbo\b|\baccelere\w*"
     rf"|\b{DING}\b.*\b(vite|rapide)\b|\b(vite|rapide)\b.*\b{DING}\b", "?", "energiemodus", "leistung"),
    (r"\bequilibre\w*\b|\b(mode|energie|performances?) normal\w*\b", None, "energiemodus", "ausgewogen"),
    (r"\bluminosite\b|\b(ecran|moniteur|affichage)\b.*\b(lumineu\w*|sombre|clair\w*|brillant\w*)\b|^(mets |rends |un peu |l ecran |stp )*(plus|moins) (lumineu\w*|sombre|clair)\b", None, "helligkeit",
     [(MENGE, None), ("100", r"\bau max\w*|\bluminosite max\w*|\bluminosite a fond\b"),
      ("+20", r"\bplus (lumineu\w*|clair\w*|de luminosite)\b|\btrop sombre\b|\b(augment\w*|mont\w*)\b"),
      ("-20", r"\bplus sombre\b|\bmoins (lumineu\w*|de luminosite|clair)\b|\btrop (lumineu\w*|clair\w*|de luminosite|brillant\w*)\b|\b(baiss\w*|diminu\w*|redui\w*)\b")]),
    (r"\b(son|volume|audio|musique|muet|silence|mute)\b|\b(plus|moins|trop) (fort|bas)\b", r"\b(haut parleurs?|micro\w*|parametres?|reglages?)\b", "lautstaerke",
     [(MENGE, None), ("aus", r"\b(coup\w*|muet|silence|mute|sans (le )?son|eteins|desactiv\w*|enlev\w*)\b"), ("an", r"\b(activ\w*|remets|retabli\w*|reactiv\w*|allum\w*) (le |l )?(son|volume|audio)\b"),
      ("100", r"\b(a fond|au max\w*|volume max\w*)\b"), ("+15", r"\bplus fort\b|\btrop bas\b|\b(augment\w*|mont\w*)\b"),
      ("-15", r"\b(moins fort|plus bas|trop fort)\b|\b(baiss\w*|diminu\w*|redui\w*)\b")]),
]

# ---- Hintergrund: eine Farbe statt des Bildes, oder das Bild zurück
HINTERGRUND = r"fonds?|arriere plan|papier peint|wallpaper|bureau"
HINTERGRUND_WORTE = ("fond", "bureau", "papier", "peint")
FARBEN = {"schwarz": "noir|noire", "weiss": "blanc|blanche", "grau": "gris|grise", "blau": "bleu|bleue", "gruen": "vert|verte", "rot": "rouge", "gelb": "jaune", "orange": "orange", "lila": "violet|violette|mauve|lilas|pourpre",
          "rosa": "rose", "pink": "magenta|fuchsia", "braun": "marron|brun|brune", "tuerkis": "turquoise|cyan", "beige": "beige|crème|sable", "dunkelgrau": "anthracite|gris ardoise",
          "dunkelblau": "bleu marine|bleu nuit", "hellblau": "bleu ciel", "dunkelrot": "bordeaux", "dunkelgruen": "vert forêt|vert sapin",
          "petrol": "bleu pétrole|pétrole", "mint": "vert menthe|menthe", "oliv": "vert olive|olive|kaki", "senf": "moutarde|ocre"}
FARB_ENDUNGEN = ("", "s")
FARB_VORSILBEN = ("",)
FARBTON = {"hell": "{} clair", "": "{}", "dunkel": "{} foncé"}
DUNKEL = r"(?:tres |plus |bien )?(?:foncee?s?|sombres?)"
HELL = r"(?:tres |plus |bien )?(?:claire?s?|pales?|pastel)"
FARBMUSTER = rf"(?P<farbe>FARBWORTE)(?: (?:(?P<dunkel>{DUNKEL})|(?P<hell>{HELL})))?"
FARBE_NICHT = (r"\b(?:pas|plus|sans|ni|au lieu de|au lieu du|au lieu d|plutot que|il a|elle a|j ai|est|etait|devient|devenue?|reste)"
               r"(?: (?:de|du|d|le|la|l|un|une|si|tout|toute|maintenant|en|couleur|fond|mon|ecran|arriere plan))* $")
FARBE_IST = r"^ (?:pas|est|etait|non)\b"
WUNSCH = r"\b(?:mets|met|mettre|mettez|chang\w*|passe\w*|veux|voudrais|aimerais|prefere\w*|rends|utilise\w*|choisi\w*|donne|faut|stp|s il te plait)\b"
FARBE_FUELL = r"couleurs?|ton|teinte|simplement|juste|mais|tres|plus|bien|comme|soit|ecran|peu|arriere|plan|plutot|fais|faire|est|et|avoir"
BILDWORT = r"\b(?:images?|photos?|dessin|degrade|motif)\b"
ERSETZEN = r"\b(?:remplac\w*|echang\w*)\b"                # „ersetze das Bild durch Grau“: Das Bild soll gehen
BILD_WEG = (r"\b(?:supprim\w*|enlev\w*|retir\w*|efface\w*)(?: le| la| mon| l| cette)? (?:(?:image|photo) (?:de |du |d )?(?:l )?)?"
            r"(?:fond(?: d ecran)?|arriere plan|papier peint|wallpaper)\b")
OHNE_BILD = (r"\b(?:sans|aucune?|pas|plus|ni|au lieu de|au lieu d|desactiv\w*|enlev\w*|retir\w*)(?: \w+){0,2} (?:images?|photos?|wallpaper|papier peint)\b|\bunie?\b")
BILD_ZURUECK = (r"\b(?:images?|photo|fond|papier peint|wallpaper)\b.*\b(?:a nouveau|de nouveau|d avant|precedente?|ancien\w*|d origine)\b"
                r"|\b(?:remets?|remettre|retabli\w*|restaur\w*|ancien\w*|retrouver?)\b.*\b(?:images?|photo|fond|papier peint|wallpaper)\b")
DESIGN = r"\b(?:mode|theme|design|apparence|style|aspect|affichage)\b"
KANN_FRAGE = r"^(?:puis je|peut on|je peux|est ce que je peux|on peut)\b"

EINSTELLEN = (rf"\b(regl\w*|parametr\w*|configur\w*|chang\w*|modifi\w*|connect\w*|appair\w*|associ\w*|ajout\w*|mets|mettre|lente?s?|trop rapide|petit\w*|grande?s?|agrandi\w*|activ\w*|allum\w*)\b|{KAPUTT}")
KOPPELN = (r"\b(connect\w*|appair\w*|associ\w*)\b", r"\b(casque|ecouteurs|enceintes?|haut parleurs?|souris|clavier|telephone|portable)\b")
SEITEN = {r"wi ?fi|wlan|internet": "wlan", r"reseaux?|ethernet|vpn": "netzwerk", r"bluetooth": "bluetooth", r"imprimantes?|imprimer|scanner": "drucker",
          r"ecrans?|moniteurs?|affichage|resolution|polices?|texte|caracteres": "bildschirm", r"son|audio|enceintes?|haut parleurs?|micro(phone)?|casque": "ton",
          r"souris|pave tactile|touchpad|pointeur|curseur": "maus", r"clavier|raccourcis?|touches": "tastatur", r"fond( d ecran)?|papier peint": "hintergrund",
          r"mot de passe(?! (du|de la|de l|de) (wi ?fi|reseau|internet|box))|utilisateurs?|comptes?": "benutzer", r"accessibilite|lecteur d ecran|loupe": "bedienungshilfen"}
NACHHER = [
    (rf"^(est ce que )?tout (va bien|est (ok|bon|en ordre|a jour|securise)|ok|roule)\b|^ca va$|\bcomment (va|vas|se porte)\b.*\b({DING}|tu)\b|^(etat|statut|resume)$|\ba jour\b"
     rf"|\b{DING}\b.*\b(en ordre|securise|protege|va bien)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = (r"^(?:s il te plait |stp |peux tu |tu peux )*(?:ouvre|ouvrir|ouvrez|lance|lancer|demarre|demarrer)(?: moi)?"
           r"(?: le programme| le logiciel| l application| l appli| le| la| les| l| mon| ma| mes)? (?P<a>.+?)(?: s il te plait| stp)?$")
EINSTELLUNGEN = r"(?:parametres|reglages|configuration|options)(?: de| du| des| d| pour)?(?: la| le| les| l)? (?:{0})"
EINSTELLUNGEN_ALLEIN = "parametres|reglages|configuration"
PROGRAMMARTEN = {"navigateur": "x-scheme-handler/https", "navigateur web": "x-scheme-handler/https", "internet": "x-scheme-handler/https",
                 "mail": "x-scheme-handler/mailto", "mails": "x-scheme-handler/mailto", "e mail": "x-scheme-handler/mailto", "email": "x-scheme-handler/mailto",
                 "messagerie": "x-scheme-handler/mailto", "courriel": "x-scheme-handler/mailto", "courrier": "x-scheme-handler/mailto", "fichiers": "inode/directory",
                 "dossiers": "inode/directory", "gestionnaire de fichiers": "inode/directory", "explorateur": "inode/directory"}
SUCHEN = (r"^(s il te plait |stp |peux tu |tu peux )*(ou (est|sont|se trouve\w*|ai je (mis|range|enregistre)|j ai (mis|range|enregistre))|cherche\w*|trouve\w*|recherche\w*|montre moi)\b"
          r"|^je (ne )?(cherche|trouve)\b")
FUELLWORTE = """je j me m moi mon ma mes tu te toi ton ta tes son sa ses notre nos s il te plait stp peux pourrais un une des le la les l de du d au aux a en dans avec sans sur pour et ou que qu qui
est sont etait ce c cet cette ces ca se trouve trouver trouvent trouves cherche chercher recherche rechercher montre ne pas plus ai mis range enregistre enregistree donne fichier fichiers
dossier dossiers document documents tout toute tous toutes nomme appele dernier derniere derniers dernieres mois semaine semaines annee aujourd hui hier nouveau nouvelle nouveaux nouvelles
maintenant encore ici la besoin veux voudrais chose recent recents recente"""
