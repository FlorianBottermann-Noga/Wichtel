"""Frag Wichtel auf Französisch. Aufbau und Bedeutung wie in regeln_de.py. Akzente sind hier schon entfernt, aus einem Apostroph wird eine Lücke."""
MENGE = "<menge>"
ERSATZ = (("œ", "oe"), ("æ", "ae"))
KURZFORMEN = {}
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
UPDATEN = (r"\b(installe\w*|cherche\w*|telecharge\w*|fais|faire|lance\w*|recherche\w*)\b.*\bmises? a jour\b|^(?:s il te plait |peux tu |tu peux )*(mets|met|mettre) a jour (?:l |le |la |mon |cet )?(ordinateur|ordi|pc|portable|systeme|ubuntu|tout)\b|^(mets|mettre) (?:l |le |mon )?(ordinateur|ordi|pc|systeme|tout) a jour\b")
NIE = [
    ("wichtel", r"\b(supprim|desinstall|enlev|retir)\w* wichtel\b|\bwichtel\b.*\b(supprimer|desinstaller|enlever)\b"),
    ("programme", r"\b(des)?install\w*\b|\b(supprim|enlev|retir)\w* (le programme|le logiciel|l appli\w*)\b"),
    ("loeschen", r"\b(supprim|efface|formate|ecrase|detrui)\w*|\bvide[rz]? (la|le|les|ma|mes|mon)\b|\bjet(te|er|tes|ez) (les?|la|mes|tou[ts]\w*|mon|ma|a la)\b"),
    ("geld", r"\bvire[rz]? \d|\b(fais|faire|effectue\w*) un virement\b|(?<!de )\bpa(ie|ye|yer|yez)\b|\bachet\w*\b|\bcommande[rz]? (moi|une?|des|du|la|le)\b|(?<!ma )(?<!la )(?<!de )\breserve[rz]?\b"),
    ("nachrichten", r"\b(envoie|envoye[rz]|transfere[rz]?|tweete\w*|publie[rz]?)\b|\brepon(ds|dre|dez)\b|\becri(s|re|vez) (a|un|une|au|le|la)\b|\bappelle[rz]? \w+"),
    ("schutz", r"\b(pare feu|firewall|antivirus|protection|mises? a jour)\b.*\b(desactiv\w*|coupe\w*|eteins|arret\w*)\b"
               r"|\b(desactiv|coupe|etein|arret)\w*\b.*\b(pare feu|firewall|antivirus|protection|mises? a jour)\b"),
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
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("an", r"\best (?:toujours )?(?:eteint|desactive|coupe)\b"), ("aus", AUS), ("an", r"\b(activ\w*|allum\w*|mets|besoin|on)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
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
          r"mot de passe(?! (du|de la|de l|de) (wi ?fi|reseau|internet|box))|utilisateurs?|comptes? utilisateurs?": "benutzer", r"accessibilite|lecteur d ecran|loupe": "bedienungshilfen",
          r"energie|batterie|alimentation": "energie", r"notifications?": "meldungen", r"confidentialite|vie privee|securite|localisation|camera": "privatsphaere", r"comptes? en ligne|comptes?": "konten",
          r"applications?|programmes?|applis?|logiciels?": "programme", r"recherche": "suche", r"fenetres?|espaces? de travail|multitache": "fenster", r"bureau|dock": "schreibtisch",
          r"date|heure|horloge|fuseau horaire|date et heure": "datum", r"langue|region": "sprache", r"a propos|infos? systeme|ordinateur": "rechner", r"(acces|bureau|controle) a? ?distance?|bureau distant": "fernzugriff",
          r"partage": "freigaben", r"(profils?|gestion) (de|des) couleurs?": "farben", r"stylet|tablette graphique|wacom": "stift"}
NACHHER = [
    (rf"^(est ce que )?tout (va bien|est (ok|bon|en ordre|a jour|securise)|ok|roule)\b|^ca va$|\bcomment (va|vas|se porte)\b.*\b({DING}|tu)\b|^(etat|statut|resume)$|\ba jour\b"
     rf"|\b{DING}\b.*\b(en ordre|securise|protege|va bien)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = (r"^(?:s il te plait |stp |peux tu |tu peux )*(?:ouvre|ouvrir|ouvrez|lance|lancer|demarre|demarrer)(?: moi)?"
           r"(?: le programme| le logiciel| l application| l appli| le| la| les| l| mon| ma| mes)? (?P<a>.+?)(?: s il te plait| stp)?$")
OEFFNEN_AUCH = (r"^(?:(?:je (?:veux|voudrais|souhaite)|j aimerais|pourrais tu|peux tu|tu peux|pouvez vous|s il te plait|stp|maintenant|m) )+(?:ouvrir|lancer|demarrer)"
                r"(?: le programme| le logiciel| l application| l appli| le| la| les| l| mon| ma| mes)? (?P<a>\w+(?: \w+){0,2}?)(?: s il te plait| stp| maintenant)*$")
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

# ---- Der Katalog
BEGRIFFE = {
    "leiste": r"dock|barre(?! (?:de (?:titre|defilement|menus?|statut|recherche)|d (?:adresse|etat)|superieure|du haut|en haut))(?: laterale| des taches| de gauche| d applications| des applications| de lancement)?|lanceur|panneau lateral|(?:bord|cote) gauche",
    "obere_leiste": r"barre (?:superieure|du haut|en haut|de menus?|de statut|d etat)|en haut(?: a (?:droite|gauche))?|a cote de l (?:horloge|heure)|panneau superieur",
    "schreibtisch": r"bureau|desktop",
    "laufwerk": r"disques?(?: durs?| externes?)?|lecteurs?(?! (?:d ecran|reseau))|volumes? montes?|volumes|partitions?|cles? usb|usb|cles?(?= usb)|peripheriques? (?:usb|montes?|externes?)|cartes? (?:sd|memoire)",
    "netzlaufwerk": r"(?:lecteurs?|disques?|dossiers?|partages?|volumes?) reseau|nas|dossiers? partages?",
    "papierkorb": r"corbeille|poubelle",
    "persoenlich": r"dossier (?:personnel|utilisateur|perso|home)|mon (?:propre )?dossier|home",
    "symbole": r"icones?|symboles?|pictogrammes?",
    "programme": r"applications?|applis?|programmes?|logiciels?|apps?",
    "fenster": r"fenetres?",
    "dialog": r"dialogues?|boites? de dialogue|fenetres? de dialogue",
    "arbeitsflaeche": r"espaces? de travail|bureaux virtuels|bureau virtuel",
    "bildschirm": r"ecrans?|moniteurs?|affichage",
    "hauptbildschirm": r"(?:ecran|moniteur) principal|premier (?:ecran|moniteur)|(?:seulement|uniquement) sur (?:un|l) ecran(?: principal)?|(?:un|l) seul (?:ecran|moniteur)",
    "programmknopf": r"afficher les applications|(?:bouton|icone) (?:de|des|pour|d|qui affiche)(?: voir| afficher)?(?: toutes)?(?: les| mes)? ?(?:applications|applis|apps|programmes)|menu demarrer|bouton demarrer|(?:menu|lanceur|grille) (?:des |d )(?:applications|applis)|neuf points",
    "zaehler": r"(?:nombres?|numeros?|chiffres?|compteurs?|pastilles?|badges?)(?: rouges?)?(?: (?:sur|a cote de|des|de) (?:les |mes )?(?:icones|notifications))?|compteurs?|badges?|pastilles?|non lus?",
    "wackeln": r"(?:se )?(?:boug\w*|secou\w*|saut\w*|sautill\w*|trembl\w*|remu\w*|gigot\w*|dans(?:er|ent))",
    "name": r"noms?|etiquettes?|infobulles?|alphabetique\w*",
    "uhr": r"horloge|l heure",
    "sekunden": r"secondes?",
    "minuten": r"minutes?|min",
    "wochentag": r"jour de la semaine|nom du jour",
    "datum": r"dates?",
    "kalenderwoche": r"numeros? (?:de |des )?(?:la )?semaines?|semaines? du calendrier|numero de la semaine",
    "woche_beginnt": r"semaines? (?:\w+ ){0,3}(?:commenc\w*|debut\w*|demarr\w*)|(?:commenc\w*|debut\w*|demarr\w*|premier jour) (?:\w+ ){0,3}semaine|(?:commenc\w*|debut\w*) (?:le |par )?(?:le )?(?:lundi|dimanche)",
    "zeitzone": r"fuseau\w* horaires?|heure locale",
    "akku": r"batteries?",
    "prozent": r"pourcentages?|pour ?cent|%",
    "heisse_ecke": r"coins? actifs?|hot ?corners?|coin (?:superieur gauche|en haut a gauche)|coin (?:\w+ ){0,5}(?:vue d ensemble|activites)",
    "akzentfarbe": r"couleurs? (?:d )?(?:accent\w*|de surlignage|de mise en valeur)|couleurs? (?:de|des|pour)(?: les| mes)? ?(?:boutons|dossiers|icones|interrupteurs|selection)|(?:boutons|dossiers|icones de dossiers?|surlignage|interrupteurs)(?= .*\b(?:couleurs?|bleus?|rouges?|verts?|violets?|mauves?|oranges?|jaunes?|roses?|marrons?|turquoises?|gris)\b)|couleur du (?:systeme|theme)",
    "farbe": r"couleurs?|teinte",
    "animation": r"animations?|animes?|effets?|transitions?|mouvements",
    "schrift": r"polices?|textes?|caracteres?|lettres?|ecriture|lire",
    "unleserlich": r"(?:ne (?:peux|parviens|arrive) (?:pas |plus |a peine )?(?:a )?|arrive a peine a |du mal a |peine a |difficile a )lire|illisible|je lis mal|pas lisible|trop petit pour lire",
    "terminal": r"terminal|console|ligne de commande",
    "glaettung": r"lissage|liss\w*|antialias\w*|anticrenelage|pixelise\w*|floues?",
    "mauszeiger": r"pointeurs?|curseurs?|fleche(?: de la souris)?",
    "kontrast": r"contrastes?|(?:mal a|peine a|pas a|distingue mal|distingue pas|distingue a peine)(?: distinguer)?(?= .*\b(?:fond|bords?|boutons?|couleurs?)\b)",
    "nachtlicht": r"(?:eclairage|mode|lumiere) (?:de )?nocturne|eclairage de nuit|lumiere bleue|filtre (?:de )?(?:la )?(?:lumiere )?bleue?|couleurs plus chaudes|moins (?:de )?(?:lumiere )?bleue?|lumiere (?:plus )?chaude|redshift|f ?lux|protection des yeux",
    "waermeres_licht": r"(?:ecran|lumiere|couleurs|affichage) (?:\w+ ){0,3}(?:plus chaude?s?|trop bleue?|si bleue?|plus jaunes?)",
    "waerme": r"chaude?s?|froide?s?|rougeatres?|jaunatres?|temperature (?:de|des) couleurs?",
    "zeitplan": r"toute la journee|pendant la journee|toujours|tout de suite|immediatement|(?:coucher|lever) du soleil|horaires?|programme[er]|24 heures sur 24",
    "abends": r"le soir|la nuit|coucher du soleil|automatique\w*",
    "bildlaufleiste": r"barres? de defilement|scroll ?bars?|ascenseurs?",
    "ausgehen": r"s etei\w*|eteind\w*|eteign\w*|eteint|etein\w*|mise? en veille|ecran noir",
    "schwarz_werden": r"(?:devien\w*|passe\w*) (?:\w+ )?(?:noir|sombre)|reste\w* (?:\w+ )?allum\w*|(?:gard\w*|laiss\w*) (?:\w+ ){0,3}allum\w*|allum[ee]",
    "anbleiben": r"(?:jamais|ne|n) (?:\w+ ){0,5}(?:eteind\w*|eteign\w*|eteint|etein\w*|noir|veille)|toujours (?:\w+ )?(?:allum\w*|activ\w*)|(?:gard\w*|laiss\w*|rest\w*) (?:\w+ ){0,5}allum\w*",
    "abdunkeln": r"assombr\w*|attenu\w*|s obscurc\w*|(?:devien\w*) (?:\w+ )?plus sombre|baisse (?:tout seul|toute seule|automatiquement)",
    "helligkeit": r"luminosite|lumineu\w*",
    "umgebungslicht": r"(?:lumiere|luminosite) (?:ambiante|de la piece|de l environnement)|capteur de lumiere|environnement",
    "fensterknoepfe": r"boutons? (?:de|des|pour|dans)(?: la| les| mes| l)? ?(?:fenetres?|fermer|fermeture|reduire|reduction|agrandir)(?: et (?:de )?(?:fermer|reduire|agrandir|reduction|fermeture))?|(?:fermer|reduire) et (?:reduire|agrandir|fermer)|boutons de la barre de titre",
    "knopf": r"boutons?",
    "minimieren": r"minimis\w*|redui\w*|reduction|range\w* la fenetre",
    "maximieren": r"maximis\w*|agrandi\w*|plein ecran|tout l ecran|agrandissement",
    "titelleiste": r"barres? de titre|titre de (?:la|l|une) fenetre|haut de la fenetre|en tete",
    "einrasten": r"ancr(?:er|ent|age|e) (?:\w+ ){0,3}(?:au|aux|sur le|sur les) bords?|magnetis\w*|aimant\w*|s accroch\w*|accroch\w*|(?:se )?coll\w* (?:\w+ ){0,2}(?:au|aux|sur le) (?:bords?|cotes?|coins?)|mosaique|cote a cote|moitie (?:de l )?ecran|snap\w*",
    "vorschlag": r"suggest\w*|suggere\w*|propos\w*|autre moitie",
    "abstand": r"espace(?:ment)? entre|ecarts?|marges?|distance",
    "fokus": r"focus|sans cliquer|suit la souris",
    "aktiv": r"activ[ee]s?|selectionnee?s?",
    "nach_vorn": r"(?:au|en|vers le) (?:premier plan|devant|avant)|devant|premier plan",
    "ueberfahren": r"survol\w*|(?:souris|curseur|pointeur) (?:\w+ ){0,3}(?:dessus|sur)|pass\w* (?:\w+ ){0,3}(?:sur|dessus)|au dessus",
    "super": r"(?:touche )?super|touche windows|win",
    "tab_taste": r"alt ?(?:et|\+|plus)? ?tab\w*|touche tab\w*|en changeant|selecteur de fenetres",
    # Maus, Touchpad, Tastatur
    "maus": r"souris",
    "touchpad": r"touch ?pads?|track ?pads?|paves? tactiles?|pad",
    "mausrad": r"molette(?: de la souris)?|roulette|roue",
    "maustasten_tauschen": r"(?:invers\w*|echang\w*|permut\w*|interverti\w*) (?:\w+ ){0,3}boutons(?: de la souris)?|boutons (?:de la souris )?(?:inverses|echanges)",
    "linkshaender": r"gaucher\w*|gaucheres?|main gauche|avec l autre main",
    "rechtshaender": r"droitier\w*|main droite",
    "tempo": r"vitesse|rapid\w*|lente?s?|lentement|sensib\w*|vite",
    "schnell": r"rapid\w*|vite|tot",
    "langsam": r"lente?s?|lentement|plus de temps|doucement",
    "zu_schnell": r"je suis (?:\w+ )?trop lent\w*|(?:trop|si|aussi) (?:rapid\w*|vite|tot)",
    "zu_langsam": r"trop (?:lente?s?|lentement|tard|longtemps)",
    "spaeter": r"plus tard|attendre plus",
    "scrollen": r"defil\w*|scroll\w*",
    "richtung": r"sens|direction|invers\w*|a l envers|contraire",
    "verkehrt": r"a l envers|invers\w*|mauvais sens|contraire|naturel\w*",
    "gewohnt": r"normal\w*|habituel\w*|comme (?:avant|d habitude)|classique|traditionnel\w*",
    "beschleunigung": r"acceler\w*",
    "doppelklick": r"double ?(?:clics?|cliqu\w*|click)|double clic\w*",
    "einfachklick": r"(?:un|d un|en un|avec un)? ?(?:seul|simple|unique) (?:clic|click)|simple clic|cliqu\w* une (?:seule )?fois",
    "mittelklick": r"(?:clic|bouton|click) (?:\w+ )?(?:du milieu|central|milieu)|(?:clic|appui) (?:sur |avec )?la molette",
    "einfuegen": r"coll(?:er|e|ent|age)|inser\w*",
    "beide": r"les deux|en meme temps|ensemble|gauche et droit\w*|simultanement",
    "finden": r"(?:re)?trouv\w*|perd\w*|localis\w*|ou est|mettre en evidence|reper\w*|voir",
    "angeschlossen": r"branche\w*|connecte\w*|(?:quand|si|lorsque?|tant que) (?:\w+ ){0,3}souris",
    "tippen": r"tap\w*(?: (?:sur )?(?:le )?pave tactile)?|touch(?:er|ant|e)|toucher|effleur\w*",
    "schreiben": r"ecri\w*|frapp\w*|saisi\w*|(?:pendant|en) (?:que je )?tap(?!ot)\w*|paume",
    "rechtsklick": r"(?:clic|click|bouton) (?:\w+ )?droit|clic secondaire|menu contextuel",
    "zwei_finger": r"(?:deux|2) doigts",
    "ecke": r"coins?",
    "rand": r"bords?|cotes?",
    "ziehen": r"gliss\w*|deplac\w*|faire glisser",
    "tastatur": r"claviers?",
    "tastaturbelegung": r"(?:disposition|langue|configuration) (?:de|du)(?: la| mon)? ?clavier|disposition\w*|a et q|q et a|z et w",
    "taste": r"touches?|frappes?|lettres?",
    "wiederholen": r"repet\w*|(?:mainten\w*|gard\w*|laiss\w*|rest\w*) (?:\w+ ){0,3}(?:enfonc\w*|appuy\w*)|maintiens",
    "schreibmarke": r"curseur(?: de texte)?|barre de saisie",
    "blinken": r"clignot\w*",
    "feststelltaste": r"verr(?:ouillage)?(?: des)? maj\w*|caps ?lock|touche (?:de )?majuscules?|maj|verrouillage majuscule|majuscules",
    "strg": r"ctrl|controle",
    "esc": r"esc|echap\w*",
    "compose": r"(?:touche )?compose|touche (?:de )?composition|touche pour (?:les )?caracteres speciaux",
    "menuetaste": r"touche (?:de )?menu",
    "alt_taste": r"alt ?(?:gr)?(?: (?:de )?droite?)?",
    "ziffernblock": r"pave numerique|verr(?:ouillage)? num\w*|num ?lock",
    "taste_e": r"\be\b",
    "nummer": r"\d+x?|numeros?|nombre|chiffre|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|douze",
    # Ton, Energie, Meldungen
    "ton": r"son|audio|musique",
    "klang": r"sons?|bruits?|bips?",
    "systemklang": r"sons? (?:du systeme|systeme|(?:de|des|d) ?(?:notifications?|alertes?|evenements?))|(?:sons?|bruits?|bips?|bipe\w*|sonn\w*) (?:\w+ ){0,4}(?:notifications?|alertes?|evenements?|messages?|erreurs?)|bips?|bipe",
    "mikrofon": r"micro(?:phone)?s?",
    "stumm": r"muet\w*|silence\w*|mute\w*|coup(?:e|er|ez) (?:le |mon )?(?=micro)",
    "lautstaerke": r"volume|fort|entend\w*|bas|faible",
    "ueber_100": r"(?:au dela|au dessus|plus|superieur) (?:de|a|que) (?:100|cent) ?(?:%|pour ?cent)?|suramplif\w*|amplifier",
    "ausgang": r"sorties?(?: audio| son)?",
    "lautsprecher": r"haut ?parleurs?|enceintes?|hauts parleurs",
    "kopfhoerer": r"casques?|ecouteurs?",
    "ueber": r"(?:par|dans|sur|via|depuis|du) (?:les |le |mes |mon |l )?(?=casque|ecouteur|haut|enceinte|tele|moniteur)|sort\w* (?:par|du|des)",
    "verbinden": r"connect\w*|appair\w*|associ\w*",
    "ein_aus_taste": r"(?:bouton|touche) (?:d alimentation|marche arret|d allumage|power|on off|de mise en marche|pour (?:allumer|eteindre))|bouton (?:de )?demarrage",
    "fragen": r"demand\w*",
    "bereitschaft": r"veille|dormir|dorme|suspen\w*|hibern\w*",
    "meldung": r"notifications?|alertes?|messages?|avis",
    "sperrbildschirm": r"ecran (?:de )?verrouillage|ecran verrouille|(?:quand|lorsque|si) (?:\w+ ){0,3}verrouille\w*",
    "spende": r"dons?|donations?",
    "pause": r"pauses?|repos",
    "augen": r"yeux|vue",
    "bewegen": r"boug\w*|mouvement|me lever|m etirer|etir\w*",
    "erinnern": r"rappel\w*|previen\w*",
    "bildschirmzeit": r"temps (?:d |passe devant l |devant l )?ecran|temps que je passe",
    "grenze": r"limit\w*|maximum|au plus|pas plus de",
    # Privatsphäre, Dateien
    "zuletzt_benutzt": r"(?:fichiers?|documents?) (?:\w+ ){0,3}(?:recents?|recemment (?:ouverts?|utilises?)|ouverts? (?:recemment|en dernier))|(?:derniers|recents) (?:fichiers|documents)|historique (?:de|des) (?:mes )?(?:fichiers|documents)|(?:fichiers|documents) que j ai (?:\w+ ){0,2}(?:ouverts?|utilises?)",
    "merken": r"memoris\w*|souven\w*|retenir|retien\w*|enregistr\w*|garde\w*|conserv\w*|suivre",
    "oft": r"souvent|le plus|frequemment|utilisation|utilise",
    "tage": r"jours?|semaines?|mois",
    "woche": r"(?:une )?semaine",
    "monat": r"(?:un )?mois",
    "standort": r"localisation|position|gps|ou (?:je suis|j habite)|dans quelle ville|geolocalisation|emplacement",
    "kamera": r"cameras?|web ?cams?",
    "erlauben": r"autoris\w*|permet\w*|acces|acced\w*|puissent?|peuvent",
    "versteckte_dateien": r"(?:fichiers|dossiers|elements) (?:\w+ )?(?:caches|masques|invisibles)",
    "dateien": r"fichiers?|gestionnaire de fichiers|explorateur(?: de fichiers)?|nautilus",
    "ordner": r"dossiers?|repertoires?",
    "ordner_neu": r"(?:cree\w*|creer|fai[st]\w*|faire|ajout\w*|nouveau)(?: \w+){0,5} (?:dossier|repertoire)",
    "zuerst": r"d abord|en premier|avant|en haut|au debut",
    "ordner_vor": r"dossiers (?:[\w.]+ ){0,6}(?:haut|d abord|avant|premiers?|dessus|au debut) (?:[\w.]+ ){0,6}fichiers",
    "gemischt": r"melang\w*|ensemble|entre",
    "ansicht_liste": r"(?:en |sous forme de |vue (?:en )?)?listes?|tableau",
    "ansicht_symbole": r"(?:en|comme|sous forme d|vue (?:en)?) ?(?:icones|grille|mosaique|vignettes)|grille",
    "sortieren": r"tri(?:er|e|ez|es|ees?)?|class\w*|ordre|par (?:nom|date|taille|type)",
    "ordnen": r"range\w*|aligne\w*|en ordre|ordonne\w*|desordre|organise\w*|grille",
    "frei": r"libre\w*|ou je veux|a ma guise",
    "stapel": r"empil\w*|regroup\w*|group\w*|piles?",
    "neueste": r"(?:les )?plus recents?|plus nouveaux|recents? (?:d abord|en premier)|nouveaux (?:fichiers )?(?:d abord|en premier)",
    "art": r"type|genre|extension",
    "aufklappen": r"depli\w*|developp\w*|arbre|arborescence|deroul\w*",
    "pfad": r"chemins?|adresse",
    "adresszeile": r"barre (?:d adresse|de chemin|d emplacement)|champ (?:d adresse|de chemin)",
    "eintippen": r"tap(?:er|e)|saisi\w*|en texte|ecrire",
    "vorschaubild": r"vignettes?|miniatures?|apercus? (?:de|des|d) ?(?:\w+ )?(?:images|photos|fichiers|documents|videos)",
    "anzahl": r"nombre de|combien|compt\w*",
    "suche": r"recherch\w*|cherch\w*",
    "unterordner": r"sous ?(?:dossiers?|repertoires?)|plus profond",
    "genau": r"exact\w*|detaill\w*|precis\w*|complet\w*|avec l heure",
    "einfach": r"simple\w*|courte?s?|breve?s?",
    "verknuepfung": r"liens?(?: symboliques?)?|raccourcis?(?! clavier)",
    "packen": r"compress\w*|archiv\w*|zipper|zip\w*",
    "zip": r"zip", "tar": r"tar\w*|xz", "siebenzip": r"7 ?z(?:ip)?",
    "downloads": r"telechargements?|telecharges?", "dokumente": r"documents?", "bilder": r"images?|photos?", "musik": r"musiques?|chansons?", "videos": r"videos?|films?",
    "oeffnen": r"ouvr\w*|montre moi|montrer|va (?:dans|a)|aller (?:dans|a)|emmene moi",
    "auswerfen": r"eject\w*|(?:retir\w*|enlev\w*|debranch\w*|deconnect\w*) (?:\w+ ){0,4}(?:en (?:toute )?securite|proprement)|demont\w*|(?:retir|enlev|debranch|deconnect)\w* (?:\w+ ){0,3}(?:cle|usb|disque|carte)",
    "einstecken": r"branch\w*|inser\w*|connect\w*",
    "eingehaengt": r"mont(?:er|e|es|ee|ees|ent)|(?:non|pas|sans) (?:montes?|montees?|monter)|tous les (?:lecteurs|disques)",
    # Netz, Drucker
    "wlan": r"wi ?fi|wlan|reseau sans fil",
    "passwort": r"mot de passe|cle(?! usb)",
    "angaben": r"donnees|details",
    "flugmodus": r"mode avion|dans (?:l|un) avion",
    "vpn": r"vpn",
    "trennen": r"deconnect\w*|desactiv\w*|coup\w*|ferm\w*",
    "einrichten": r"configur\w*|ajout\w*|creer|nouveau",
    "drucker": r"imprimantes?",
    "druckauftrag": r"(?:travaux|taches?|file(?: d attente)?) d impression|file (?:d attente )?de l imprimante|impressions?|ce qui s imprime|(?:documents?|pages?) (?:\w+ ){0,3}(?:imprimer|bloque\w*)",
    "abbrechen": r"annul\w*|arret\w*|stopp\w*|interromp\w*|supprim\w*|effac\w*|vid\w*",
    # Barrierefreiheit
    "barrierefrei": r"accessibilite|acces universel",
    "vorlesen": r"lecteur d ecran|(?:lis|lire|lise\w*) (?:\w+ ){0,5}(?:a (?:voix )?haute(?: voix)?|a voix haute|ecran)|a (?:voix haute|haute voix)|synthese vocale|orca|aveugle|voix",
    "lupe": r"loupe|agrandisseur|zoom\w*|grossi\w*",
    "bildschirmtastatur": r"clavier (?:a l ecran|virtuel|visuel|tactile)|clavier\b.{0,40}\b(?:a|sur) l ecran|ecrire avec la souris",
    "schalter_wort": r"interrupteurs?|(?:pour )?marche et arret",
    "zeichen": r"symboles?|signes?|formes?|reperes?",
    "einrastfunktion": r"touches remanentes|sticky ?keys|une touche (?:apres|a la fois)(?: l autre)?|(?:pas|impossible) (?:\w+ ){0,5}en meme temps|(?:d |avec )?une (?:seule )?main",
    "traege": r"touches lentes|(?:appui|appuyer|maintenir) (?:\w+ ){0,3}(?:plus longtemps|prolonge)|frappes (?:accidentelles|involontaires)|apres (?:\w+ ){0,3}(?:appui|moment)",
    "doppelt": r"doubles?|deux fois|rebonds?|trembl\w*|repetees?",
    "steuern": r"control\w*|dirig\w*|command\w*|deplacer",
    "aufblitzen": r"(?:clignot\w*|flash\w*) (?:\w+ ){0,3}ecran|ecran (?:\w+ ){0,3}(?:clignot\w*|flash\w*)|flash\w*|alertes? visuelles?|sourde?|malentendant\w*|entends mal",
    "stehenbleiben": r"clic (?:\w+ )?(?:automatique\w*|au survol)|cliqu\w* automatiquement|automatiquement (?:\w+ )?cliqu\w*|(?:s )?arrete\w*|immobile|ne bouge plus|sans appuyer",
    "halten": r"appui (?:long|prolonge)|mainten\w*(?: (?:enfonce|appuye)\w*)?|long appui|appuyer longtemps",
    "klick": r"clics?|cliqu\w*|click\w*",
    # Programme
    "anheften": r"(?:des)?epingl\w*|favoris?|ajout\w*|(?:a|dans|au) (?:la barre|le dock)|au dock|(?:mets|mettre|gard\w*|laiss\w*) (?:\w+ ){0,4}(?:dans|au|a)",
    "angeheftet": r"epingl\w*|favoris",
    "abloesen": r"desepingl\w*|enlev\w*|retir\w*|supprim\w*|ote\w*|sort\w*|ne|n|pas|de la barre|du dock|vire\w*",
    "starten": r"demarr\w*|lanc\w*|ouvr\w*|execut\w*|demarrage",
    "anmelden": r"(?:a|au|d) ?(?:l )?ouverture de (?:la )?session|connexion|au demarrage|a l allumage|quand j allume|(?:quand|chaque fois que|lorsque) (?:j |l ordinateur |le pc )?(?:allum\w*|demarr\w*|ouvr\w*)|avec (?:l ordinateur|le systeme)|ouvrant (?:la )?session",
    "zeigen_was": r"que\w*|quels?|quelles?|liste|montre",
    "standard_programm": r"par defaut|toujours (?:avec|dans)|standard|(?:liens?|pages?(?: web)?|mails?|e ?mails?|courriels?|pdfs?|photos|images|videos|musique|chansons|films|fichiers texte) (?:\w+ ){0,4}(?:avec|dans)",
    "offen": r"ouvertes?|ouverts?|en cours|lances?",
    "welche": r"quels?|quelles?|combien|liste|montre",
    # Auskunft
    "rechner_welcher": r"quel(?:le)? (?:(?:est|type d|type de|modele d|modele de|genre d|genre de|mon|cet|ce|l) ?)*(?:ordinateur|ordi|pc|portable|machine|materiel|modele)|materiel|caracteristiques|(?:infos?|informations|donnees|nom|modele) (?:sur |de |du )?(?:mon |cet |l |ce |le )?(?:ordinateur|ordi|pc|portable|machine|systeme)|comment s appelle (?:mon|cet|ce|l) ?(?:ordinateur|ordi|pc|portable)",
    "ubuntu_fassung": r"quelle version (?:d |de |du )?(?:ubuntu|linux|systeme(?: d exploitation)?|noyau)?|quel (?:ubuntu|linux|systeme d exploitation)|version (?:d |de |du )(?:ubuntu|linux|noyau|systeme)",
    "prozessor": r"quel (?:\w+ )?(?:processeur|cpu)",
    "grafikkarte": r"quelle (?:\w+ )?(?:carte graphique|carte video|gpu)",
    "arbeitsspeicher_wieviel": r"combien de (?:memoire(?: vive)?|ram)|quelle quantite de (?:memoire|ram)",
    "ip_adresse": r"(?:adresse )?ip|adresse reseau",
    "internet_pruefen": r"(?:verifi\w*|test\w*) (?:\w+ ){0,2}(?:internet|reseau|connexion|wi ?fi)|(?:internet|reseau|connexion|wi ?fi) (?:\w+ ){0,3}(?:marche|fonctionne|en panne|lente?|ok|va)|(?:suis je|je suis|sommes nous|on est) (?:\w+ )?(?:connecte\w*|en ligne)|(?:ai je|j ai) (?:\w+ )?(?:internet|connexion)|pas (?:d |de )?(?:internet|connexion)|plus (?:d |de )(?:internet|connexion)",
    "wlan_welches": r"(?:a )?quel (?:wi ?fi|reseau)|nom du (?:wi ?fi|reseau)|(?:signal|reception) (?:du )?wi ?fi|comment est (?:le )?(?:wi ?fi|signal)",
    "zustand": r"etat|sante|usee?|usure|duree de vie|comment va",
    "stand": r"niveau|charge|combien de temps (?:\w+ ){0,4}(?:tien\w*|reste\w*|dure\w*)|chargee?|autonomie|restante?",
    "wieviel": r"combien",
    "auslastung": r"(?:utilisation|charge) (?:du |de la |de l )?(?:cpu|processeur|memoire|ram|systeme)|(?:qu est ce qui|qui|quoi|quel\w*) (?:\w+ ){0,7}(?:lente?|ralenti\w*|consomm\w*|utilise|prend|occup\w*)|pourquoi (?:\w+ ){0,6}(?:lente?|ralenti\w*|rame\w*|bruyant|plante\w*|bloque\w*)|(?:ordinateur|ordi|pc|portable|systeme|machine) (?:\w+ ){0,4}(?:lente?|rame\w*|ralenti\w*|plante\w*|bloque\w*)|processus|gestionnaire des taches|moniteur systeme|top|htop",
    "temperatur": r"temperature|(?:trop|tres|si) chaud|surchauff\w*|(?:ordinateur|ordi|pc|portable|processeur|cpu) (?:\w+ ){0,3}(?:chaud|chauffe|brulant)",
    "laufzeit": r"(?:depuis quand|depuis combien de temps) (?:\w+ ){0,5}(?:allume\w*|marche|tourne|demarre)|quand (?:\w+ ){0,5}(?:redemarre|demarre|allume)|dernier (?:re)?demarrage|uptime",
    "startdauer": r"(?:temps|duree) (?:de|du) demarrage|(?:demarr\w*|allum\w*) (?:\w+ ){0,5}(?:long\w*|lente?\w*|eternite|temps)|(?:long\w*|lente?\w*|temps) (?:\w+ ){0,6}(?:demarr\w*|allum\w*)",
    "wie_spaet": r"quelle heure|quel jour|quelle (?:date|semaine)|heure actuelle|date (?:du jour|d aujourd hui|actuelle)|(?:on est|sommes nous) (?:le combien|quel jour)",
    # Sitzung
    "rechner_aus": r"(?:etein\w*|eteind\w*|eteign\w*|arret\w*) (?:\w+ ){0,2}(?:ordinateur|ordi|pc|portable|machine|systeme)",
    "rechner_neu": r"redemarr\w*|relanc\w* (?:\w+ ){0,2}(?:ordinateur|ordi|pc|portable|systeme)",
    "abmelden": r"ferm\w* (?:la |ma )?session|deconnect\w* moi|me deconnecter|se deconnecter|changer d utilisateur|deconnexion",
    # Orte, Mengen, Werte
    "ort": r"position|place\w*|deplac\w*|mets|mettre|boug\w*|pass\w* (?:la|le)",
    "ort_links": r"gauche", "ort_rechts": r"droite?", "ort_unten": r"(?:en |vers le |du |tout en )?bas|inferieur\w*|dessous", "ort_oben": r"(?:en |vers le |du |tout en )?haut|superieur\w*",
    "anfang": r"debut|(?:en )?haut|premier|d abord", "ende": r"fin|(?:en )?bas|dernier",
    "mitte": r"centr\w*|milieu",
    "groesse": r"tailles?|grande?s?|gros(?:se)?s?|petite?s?|minuscules?|enormes?|agrandi\w*|redui\w*|rapetiss\w*|larges?|epaiss?e?s?|fine?s?|etroite?s?|grossi\w*",
    "gross": r"grande?s?|gros(?:se)?s?", "groesser": r"plus (?:grande?|gros(?:se)?)s?|agrandi\w*|grossi\w*|trop petite?s?|augment\w*", "klein": r"petite?s?", "winzig": r"minuscules?|tres petite?s?|mini\w*",
    "riesig": r"enormes?|tres grande?s?|geante?s?|extra ?grande?s?", "am_groessten": r"le plus (?:grand|gros)(?: possible)?|maximum", "auch": r"aussi|egalement|y compris",
    "mittel": r"moyenne?s?|un peu plus grande?s?",
    "mehr": r"plus(?= (?:de |d |fort|intense|forte|chaud|haut))|davantage", "weniger": r"moins|redui\w*|baiss\w*",
    "stark": r"forte?s?|intense\w*", "schwach": r"faibles?|legere?s?|leger|douce?s?|subtil\w*",
    "durchsichtig": r"transparen\w*|translucide\w*|opaques?", "deckkraft": r"opacite",
    "verstecken": r"(?:se )?(?:cach\w*|masqu\w*|dispar\w*)(?: (?:toute? seule?|automatiquement))?|auto ?hide",
    "immer_sichtbar": r"toujours (?:\w+ )?(?:visible\w*|affich\w*|voir|la|presente?)|en permanence|permanente?s?|(?:affich\w*|montr\w*|voir) toujours|rest\w* visible",
    "ganzer_rand": r"(?:toute?|entiere?|complete?) (?:la |le |l )?(?:\w+ )?(?:hauteur|largeur|longueur|bord|cote|ecran)|de (?:haut|bord|gauche) (?:en|a) (?:bas|bord|droite)|(?:hauteur|largeur) (?:entiere|complete|totale)|pleine (?:hauteur|largeur)",
    "nur_noetig": r"(?:juste |seulement )?(?:ce qu il faut|aussi (?:longue|large) que necessaire)|plus courte|flottante?",
    "alle": r"tou(?:s|te|tes|t)|chaque|partout", "nur": r"seulement|uniquement|que(?= (?:les|des|la|le|l|sur))|juste", "immer": r"toujours|toute la journee|tout le temps|en permanence|sans limite|illimite\w*", "sofort": r"tout de suite|immediatement|maintenant",
    "nie": r"je ne veux pas(?= *$| *\.)|jamais|(?:il |elle |ca )?ne (?:doit|devrait) pas|je ne veux pas (?:ca|de ca)|(?:que )?(?:ca |cela )?(?:arrete|cesse)",
    "nichts": r"rien|desactiv\w*|aucun\w*|sans|pas",
    "standard": r"normal\w*|par defaut|comme (?:avant|d habitude)|habituel\w*|d origine|standard",
    "automatisch": r"automatique\w*|toute? seule?|adapt\w*|ajust\w*",
    "von_hand": r"manuel\w*|a la main|moi meme", "nach_bedarf": r"selon (?:le |les )?besoins?|dynamique\w*|a la demande", "feste_zahl": r"nombre fixe|fixes?|statique\w*", "fest": r"fix\w*|attach\w*",
    "wechseln": r"chang\w*|bascul\w*|altern\w*|parcour\w*|pass\w* (?:d|entre|de)", "vorschau": r"apercus?|previsualis\w*", "punkte": r"points?", "striche": r"tirets?|traits?|lignes?", "balken": r"une barre|plein",
    "zeigen": r"affich\w*|montr\w*|voir|visible\w*|activ\w*|allum\w*|connect\w*", "ausschalten": r"etein\w*|eteind\w*|desactiv\w*|coup\w*",
    "dunkel": r"sombres?|foncee?s?|noire?s?", "hell": r"claire?s?|blanc(?:he)?s?",
    "montag": r"lundis?", "sonntag": r"dimanches?",
    "format_24": r"24 ?(?:heures?|h)|vingt quatre heures", "format_12": r"12 ?(?:heures?|h)|douze heures|a ?m (?:et|ou)? ?p ?m",
    "hintergrund": r"fonds?(?: d ecran)?|papier peint|wallpaper|arriere plan",
    "f_orange": r"oranges?", "f_blau": r"bleue?s?|marine", "f_tuerkis": r"turquoises?|cyan", "f_gruen": r"verte?s?", "f_gelb": r"jaunes?", "f_rot": r"rouges?", "f_pink": r"roses?|magenta|fuchsia", "f_lila": r"violet(?:te)?s?|mauves?|pourpres?",
    "f_grau": r"grise?s?(?: vert\w*)?|sauge", "f_braun": r"marrons?|brune?s?",
    "s_deutsch": r"allemande?|qwertz", "s_schweiz": r"suisse", "s_oesterreich": r"autrichienn?e?", "s_englisch": r"anglaise?|qwerty", "s_usa": r"americaine?|etats unis|us|usa", "s_britisch": r"britannique|royaume uni",
    "s_spanisch": r"espagnole?", "s_lateinamerika": r"amerique latine|latino\w*", "s_franzoesisch": r"francaise?|azerty|a et q|q et a|z et w", "s_italienisch": r"italienn?e?", "s_portugiesisch": r"portugaise?",
    "s_niederlaendisch": r"neerlandaise?|hollandaise?", "s_polnisch": r"polonaise?", "s_tuerkisch": r"turque?", "s_russisch": r"russe|cyrillique", "s_ukrainisch": r"ukrainienn?e?", "s_arabisch": r"arabe",
}
WEG = (r"enlev\w*|retir\w*|cach(?!es)\w*|masqu(?!es)\w*|supprim\w*|effac\w*|ote(?:r|z)?|vir(?:e|er|ez)|dispar\w*|desactiv\w*|etein\w*|eteind\w*|eteign\w*|coup(?:e|er|ez)|arret\w*|stopp\w*|cess\w*|bloqu\w*|interdi\w*|empech\w*|evit\w*|sors|sortir"
       r"|(?:(?:ne|n) (?:\w+ ){0,2})?(?:pas|plus) besoin|debarrass\w*|fini|en trop|annul\w*")
STOERT = r"gen(?:e|ent|ant|ants|antes?)|derang\w*|agac\w*|enerv\w*|embet\w*|distra\w*|moches?|laids?|laides?|inutiles?|superflu\w*|marre|deteste|insupportable\w*|par (?:erreur|accident|megarde)|sans (?:le )?(?:faire expres|vouloir)|rend\w* (?:fou|folle)|nerveux"
NICHT = (r"ne|n|pas|sans|jamais|aucun\w*|personne|rien|ni|non"
         r"|plus(?! (?:de (?:volume|contraste|place)|grand|petit|gros|rapide|vite|lent|haut|bas|fort|faible|large|long|court|clair|sombre|transparen|opaque|tard|tot|chaud|recent|ancien|utilis|souvent|sensible|epais|fin|nouveau|loin|possible|lumineu)\w*)(?<!le plus)(?<!les plus)(?<!de plus)(?<!en plus)")
DOCH = r"affich\w*|montr\w*|voir|visible\w*|appar\w*|activ\w*|allum\w*|autoris\w*|permet\w*|ajout\w*|mets|mettre|veux|voudrais|aimerais|souhaite\w*|besoin|utilis\w*|laiss\w*|manqu\w*|cree\w*|propos\w*|prefere\w*|remet\w*|remets|reactiv\w*|reaffich\w*"
WIEDER = r"a nouveau|de nouveau|encore|de retour|revenir|reviens?|retour"
MEHR = (r"plus (?:grand\w*|gros\w*|haut\w*|rapid\w*|vite|fort\w*|large\w*|long\w*|epais\w*|sensible\w*|opaque\w*)|augment\w*|mont(?:e|er|ez)|agrandi\w*|grossi\w*|acceler\w*|(?:trop|tres|si|vraiment|tellement) (?:petit\w*|lent\w*|bas\w*|faible\w*|court\w*|etroit\w*|fin\w*|doucement)|minuscule\w*"
        r"|(?:ne|n|peine|mal|pas) (?:\w+ ){0,4}(?:lire|lis|voir|vois|entend\w*|comprend\w*)|illisible|m entend\w* (?:mal|a peine)|opaque\w*|va (?:\w+ )?lentement|plus de(?= (?:volume|vitesse|taille))|grande?s?|lente?s?$")
WENIGER = (r"plus (?:petit\w*|bas\w*|lent\w*|faible\w*|etroit\w*|court\w*|transparen\w*|fin\w*|doucement)|moins|baiss\w*|redui\w*|rapetiss\w*|diminu\w*|ralenti\w*|(?:trop|tres|si|vraiment|tellement) (?:grand\w*|gros\w*|rapid\w*|vite|haut\w*|fort\w*|sensible\w*|long\w*|large\w*|enorme\w*)|enormes?|transparen\w*|petite?s?")
FEHLT = (r"(?:ne|n) (?:\w+ )?(?:vois|trouve|entends) (?:\w+ )?(?:pas|plus)(?! bien)|(?:ne|n) (?:s )?(?:affiche|affichent|apparait|apparaissent|est|sont) (?:pas|plus)(?: (?:la|visible\w*|affiche\w*))|(?:a|ont) disparu|manqu\w*|(?:n ont|n a|n y a|il n y a|n ai) (?:pas|plus|aucun)(?! besoin)")
KANN_NICHT = r" parce que je ne peux pas\b"
NEBENSATZ = (r"ne (?:peux|sais) (?:\w+ ){0,2}que|pren\w* (?:\w+ ){0,4}place|(?:quand|lorsque|si|tant que) (?:je |on |j )?(?:ne |n )(?:l |la |le |les |en )?(?:\w+ )?(?:ai pas besoin|utilise pas|sers pas)|(?:quand|lorsque|si) (?:je |on |personne )?ne (?:fais|fait|touche) (?:rien|pas)?")
ZU = ("trop ", "tres ", "plus ")
ARTIKEL = r"le|la|les|l|un|une|si|aussi|plus|au|aux|a|en|du|des"
ORDNERNAME = (r"\b(?:nomm[ée]|appel[ée]|du nom de|avec le nom|qui s['’]appelle|nom ?:?)\s+(\S.*?)(?:\s+(?:sur|dans)\s+(?:le|la|les|mes|mon|ma)\s.*)?$",
              r"\b(?:dossier|répertoire)\s+(?:pour\s+(?:la\s+|le\s+|les\s+|mes\s+|mon\s+|ma\s+)?)?(?!sur |dans |nomm|appel|avec |qui |du )(\S.*?)(?:\s+(?:sur|dans)\s+(?:le|la|les|mes|mon|ma)\s.*)?$")
WIE = r"^(?:comment|ou)\b(?! (?:va|vas|est|sont))"       # „Wie richte ich … ein?“: Dann hilft die Ubuntu-Anleitung mehr als eine offene Einstellungsseite
BEFEHL = r"\b(?:commandes?|terminal|console)\b"       # „Mit welchem Befehl sehe ich …?“ will eine Antwort und keinen Knopf
NICHT_MIT = r"(?:et |mais )?(?:pas|plus) (?:avec|dans)|au lieu de(?: l| la| le)?|et non"
HALBE = {r"(?:une )?demi heure": "30 minutes", r"(?:un )?quart d heure": "15 minutes"}
ZEITWORT = r"minute|jour|semaine"
BEKANNTES = r"(?!)"         # hier steht das Eigenschaftswort hinter dem Ding
DASS = r"que|qu"
WISSEN = (r"^(?:qu est ce qu (?:un|une)|qu est ce que (?:c est|le |la |l |les )|c est quoi|qui (?:est|a )|expliqu\w*|comment (?:fonctionne|marche)|combien (?:coute|mesure|pese)|tradui\w*|quelle est la difference|a quoi sert|definis)")
SO = r"(?:si|aussi|plus|trop)"
SONDERN = r"mais|plutot|veux|voudrais|prefere|devrait|doit|aimerais|a|au|en"
STATT = r"au lieu (?:de|d|du|des)|plutot que|pas|ne|depuis|est|sont|etait|actuellement|maintenant"
STANDARDARTEN = {"browser": r"liens?|pages?(?: web)?|internet|web|navigateur\w*", "mail": r"mails?|e ?mails?|courriels?|courriers?|messagerie", "musik": r"musiques?|chansons?|mp3s?|audio", "video": r"videos?|films?|mp4s?",
                 "bilder": r"photos?|images?|jpgs?|pngs?", "pdf": r"pdfs?", "text": r"textes?|fichiers texte|txt"}
FUELLWORTE_KATALOG = """il elle ils elles on nous vous leur leurs lui y si tres trop bien bon merci bonjour salut wichtel ok oui non fais faire fait font mets mettre mis change changer changement reglage reglages parametre parametres option fonction
ubuntu ordinateur pc ordi portable systeme voudrais aimerais souhaite prefere veux veut doit doivent devrait devraient peut pouvoir etre soit soient suis es sommes avoir as avons ont aie va vais vont aller venir vient plus moins aussi seulement
toujours jamais quand lorsque tant pendant jusque parce car donc alors comme ainsi quelque peu assez vraiment meme propre usage utiliser utilise utilisent passe passer arrive arriver ne n pas rien aucun aucune ni mais choses chaque fois
automatiquement directement actuellement normalement encore deja entre vers depuis"""
