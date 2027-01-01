"""Frag Wichtel auf Spanisch. Aufbau und Bedeutung wie in regeln_de.py. Akzente und Tilden sind hier schon entfernt (mañana = manana)."""
MENGE = "<menge>"
ERSATZ = ()
FRAGE = r"^(es|esta|estan|hay|cuando|como|por que|que|cual\w*|quien|cuanto\w*|tengo|donde|se)\b"
HOEFLICH = r"^(por favor )?(me )?(puedes|podrias|quieres|puede|podria)\b"
PROZENT = r"\b(\d{1,3}) ?(?:%|por ciento)|\b(?:al|a|brillo|volumen) (\d{1,3})\b"
HAELFTE = r"\bmitad\b"
AUS = r"\b(apag\w*|desactiv\w*|quita\w*|sin|no|fuera|off|deten\w*|cierra)\b"
KAPUTT = r"\bno (me |se )?(funciona|va|anda|conecta|encuentra|sirve)\b"
DING = r"(equipo|ordenador|computador\w*|pc|portatil|laptop|sistema|maquina)"
PAPIER = r"(recibos?|facturas?|cartas?|papeles|documentos)"

# ---- Erinnerungen
STUNDE = "hora|mediodia|medianoche"
ZAHLWORTE = {"un": 1, "uno": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9, "diez": 10,
             "doce": 12, "quince": 15, "veinte": 20, "treinta": 30, "cuarenta": 40, "cincuenta": 50, "sesenta": 60, "noventa": 90}
ZEITWORTE = {"y media": 30, "y cuarto": 15, "menos cuarto": -15}
ERINNERN = r"\b(recuerd\w*|recorda\w*|recordatorio|despiert\w*|desperta\w*|avisa\w*|alarma|temporizador|tengo que|debo|olvid\w*)\b"
ERINNERN_OHNE_ZEIT = r"\b(recuerdame|recordame|recordarme|recordatorio|despiertame|despertame|alarma|temporizador)\b"
FESTE_DAUER = [(r"\b(?:en|dentro de) (?:una )?hora y media\b", 90), (r"\b(?:en|dentro de) (?:una )?media hora\b", 30),
               (r"\b(?:en|dentro de) tres cuartos de hora\b", 45), (r"\b(?:en|dentro de) (?:un )?cuarto de hora\b", 15)]
DAUER = r"\b(?:en|dentro de|(?:(?<=temporizador )|(?<=alarma ))(?:de|para)) (?P<zahl>\w+) ?(?:(?P<minuten>min\w*)|horas?|h)\b"
UHRZEIT = (r"\b(?:manana (?:por la (?:manana|tarde|noche) |temprano )?)?a las? (?P<stunde>\d{1,2})(?::(?P<minute>\d\d)| (?P<wort>y media|y cuarto|menos cuarto)|(?: y)? (?P<minute2>[0-5]\d)\b)?"
           r"(?: ?h\b| horas?\b)?(?: ?(?:(?P<nachmittags>p ?m|de la (?:tarde|noche))|(?P<vormittags>a ?m|de la manana)))?\b(?: manana\b)?")
MORGEN = r"(?<!de la )(?<!por la )\bmanana\b"
ERINNERUNG_KUERZEN = [
    r"^\W*(temporizador|alarma)\b|\b(por favor|recu[ée]rd\w*|recorda\w*|av[ií]sa\w*|despi[ée]rt\w*|desp[ée]rta\w*|(pon|ponme|crea|programa) (un |una |el |la )?(temporizador|alarma|recordatorio)|tengo que|debo"
    r"|que no (se )?me olvide|no (me dejes )?olvid\w*)\b",
    r"^[\s,.:;-]*(que tengo que|que debo|que|para|de|sobre|lo de)?\s+"]

# ---- Was Wichtel grundsätzlich nicht tut
NIE = [
    ("wichtel", r"\b(quita|desinstala|elimina|borra)\w* (a )?wichtel\b|\bwichtel\b.*\b(quitar|desinstalar|eliminar|borrar)\b"),
    ("programme", r"\b(des)?instala\w*\b|\b(quita|elimina|borra)\w* (el programa|la app|la aplicacion)\b"),
    ("loeschen", r"\b(borra(?!dor)|elimina|suprim|formatea|sobrescrib|destru|destroz)\w*|\bvacia\w* (la|el|mi|mis|los|las)\b|\btira\w* (a la basura|tod[oa]s?|mis?|el|la|los|las)\b|\bdeshaz\w*"),
    ("geld", r"\b(transfier\w*|transferir|paga|pagar|pagame|comprar|comprame|encarga\w*|pideme|pedir)\b|(?<!de )(?<!de la )\bcompra\b|\bpide (un|una|el|la)\b"
             r"|(?<!la )(?<!mi )(?<!de )\breserva(r|me)?\b"),
    ("nachrichten", r"\b(envia|manda|contesta|reenvia|publica)(r|le|les|me|lo|la|selo)?\b|\brespond(e|er|ele|eles)\b|\bescrib\w* (a|un|una|mi|el|la|al)\b|\bllama\w* (a|al)\b"),
    ("schutz", r"\b(cortafuegos|firewall|antivirus|proteccion|actualizacion\w*)\b.*\b(desactiv\w*|apag\w*|quita\w*|fuera)\b"
               r"|\b(desactiv|apag|quita|deten)\w*\b.*\b(cortafuegos|firewall|antivirus|proteccion|actualizacion\w*)\b"),
    ("neustart", rf"\b(apag|reinici)\w*\b.*\b{DING}\b|\breinici(a|ar)$"),
]

# ---- Aktionen
VORHER = [
    (r"^(ayuda|ayudame|(que|en que) (puedes|sabes) hacer|que puedo (decir|preguntar|hacer|escribir)(te)?( aqui)?|quien eres|como (funciona|se usa) (esto|wichtel)|como funcionas"
     r"|instrucciones|manual)( por favor)?$", None, "hilfe_zeigen", ""),
    (r"\bbloque\w*\b", r"desbloque|\b(app|aplicacion|web|pagina|ninos|mayusculas)\b", "bildschirm_sperren", ""),
    (rf"\b{PAPIER}\b.*\b(ordena(?!dor)|archivar|archiva|clasifica|organiza(?!cion)|renombra)\w*\b|\b(ordena(?!dor)|archiva|clasifica|organiza(?!cion)|renombra)\w*\b.*\b{PAPIER}\b"
     r"|^(mis |los |las |ver |mostrar |muestrame )*(papeles|recibos|facturas)$", None, "belege_zeigen", ""),
    (r"\b(disco|almacenamiento|ssd)\b.*\b(llen\w*|libre|espacio|queda\w*|ocupa\w*)\b|\bespacio\b.*\b(disco|libre|queda\w*|ocupa\w*|llen\w*)\b"
     r"|\b(poco|mas|sin|cuanto|suficiente|falta|queda|que) espacio\b|\b(que|quien) ocupa\b|\blleno\b.*\bdisco\b", None, "speicherplatz_zeigen", ""),
    (rf"\b(virus|troyano\w*|malware|programas? malicioso\w*)\b|\b(analiza|escanea)\w*\b.*\b(archivos?|{DING}|todo|descargas?)\b", r"\b(ultim\w*|cuando)\b", "virenpruefung_starten", ""),
    (r"\bcopias? de (seguridad|respaldo)\b|\bbackup\b|\brespald\w*|\bguarda\w* (mis |los |las |todos )*(datos|fotos|documentos|archivos)\b", None, "sicherung_starten",
     [(("zustand_zeigen", ""), "?"), (("zustand_zeigen", ""), r"\b(ultim\w*|cuando|hecha)\b"), ("", None)]),
    (r"\bbluetooth\b", None, "bluetooth",
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("aus", AUS), ("an", r"\b(encend\w*|enciend\w*|activ\w*|pon\w*|necesito|on|prende\w*)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
    (r"\bno (me )?molest\w*\b|\bmodo (de )?concentracion\b", None, "nicht_stoeren", [("aus", r"\b(desactiv\w*|apag\w*|quita\w*|termina\w*|fuera)\b"), ("an", None)]),
    (r"\b(notificacion\w*|avisos?|alertas?)\b", None, "nicht_stoeren",
     [("aus", r"\b(activ\w*|muestra\w*|mostrar|de nuevo|otra vez|permit\w*|vuelve\w*|enciend\w*)\b", r"\b(no|sin|desactiv\w*|quita\w*)\b"),
      ("an", r"\b(no|sin|desactiv\w*|quita\w*|silenci\w*|oculta\w*|apag\w*|molesta\w*|menos|ningun\w*|calla\w*)\b")]),
    (r"\b(modo|tema|diseno|aspecto|estilo|apariencia) (oscur\w|nocturno|noche|de noche)\b|\bdark ?mode\b", None, "dunkles_design", [("aus", AUS), ("an", None)]),
    (r"\b(modo|tema|diseno|aspecto|estilo|apariencia) (clar\w|diurno|de dia)\b|\blight ?mode\b", None, "dunkles_design", [("an", AUS), ("aus", None)]),
    (r"^(pon\w*|haz\w*|cambia\w*)( todo| lo| en| a| esto| por favor)* oscuro$", None, "dunkles_design", "an"),
    (r"^(pon\w*|haz\w*|cambia\w*)( todo| lo| en| a| esto| por favor)* claro$", None, "dunkles_design", "aus"),
    (r"\b(ahorr\w*|cuida\w*|conserva\w*) (de |la |mi |mas |algo de )*(energia|bateria|electricidad|luz|corriente)\b|\bmodo (de )?ahorro\b|\bahorro\b|\bpoca bateria\b"
     r"|\bbateria\b.*\b(dur\w*|baja|poca|vacia|agota\w*|descarga\w*|rapido)\b|\b(solo|quedan?)\b.*\b\d{1,2} ?(%|por ciento)|\bventilador\w*\b.*\b(ruido\w*|fuerte|alto|silencio\w*|molest\w*)\b", None, "energiemodus", "sparen"),
    (rf"\b(maxim[oa]|alto|mejor|mas|plen[oa]|tod[oa] (el|la)) (rendimiento|potencia|velocidad)\b|\b(rendimiento|potencia|velocidad) (maxim[oa]|alt[oa])\b|\bturbo\b|\bacelera\w*"
     rf"|\b{DING}\b.*\brapid\w*\b|\brapid\w*\b.*\b{DING}\b", "?", "energiemodus", "leistung"),
    (r"\bequilibrad\w*\b|\bbalancead\w*\b|\b(modo|energia|rendimiento) normal\b", None, "energiemodus", "ausgewogen"),
    (r"\bbrillo\b|\bluminosidad\b|\b(pantalla|monitor)\b.*\b(brill\w*|oscur\w*|clar\w*)\b|^(pon\w* |haz\w* |un poco |la pantalla |por favor )*(mas|menos) (brill\w*|oscur\w|clar\w)\b", None, "helligkeit",
     [(MENGE, None), ("100", r"\bal maximo\b|\bmaximo brillo\b|\bbrillo maximo\b|\btodo el brillo\b"),
      ("+20", r"\bmas (brill\w*|clar\w*|luminosidad)\b|\b(demasiado|muy) oscur\w*\b|\b(sub\w*|aument\w*|increment\w*)\b"),
      ("-20", r"\bmas oscur\w*\b|\bmenos (brill\w*|clar\w*)\b|\b(demasiado|mucho|muy) (brill\w*|clar\w*)\b|\bbrilla (demasiado|mucho)\b|\b(baj\w*|reduc\w*|reduz\w*|disminu\w*|atenua\w*)\b")]),
    (r"\b(sonido|volumen|audio|musica|silenci\w*|mute)\b|\b(mas|muy|demasiado) (alto|fuerte|bajo)\b", r"\b(altavo\w*|bocina\w*|microfono|configura\w*|ajustes)\b", "lautstaerke",
     [(MENGE, None), ("aus", r"\b(silenci\w*|mute|sin (sonido|audio|volumen))\b|\b(apag|quita|desactiv)\w*\b"), ("an", r"\b(activ|enciend|encend|devuelv|pon)\w* (el |la )?(sonido|audio)\b"),
      ("100", r"\bal maximo\b|\bvolumen maximo\b|\bmaximo volumen\b"), ("+15", r"\b(sub\w*|aument\w*|mas (alto|fuerte|volumen))\b|\b(muy|demasiado) bajo\b"),
      ("-15", r"\b(baj\w*|reduc\w*|reduz\w*|disminu\w*|menos volumen)\b|\b(muy|demasiado) (alto|fuerte)\b")]),
]

# ---- Hintergrund: eine Farbe statt des Bildes, oder das Bild zurück
HINTERGRUND = r"fondos?|wallpaper|papel tapiz|escritorio"
HINTERGRUND_WORTE = ("fondo", "escritorio")
FARBEN = {"schwarz": "negro|negra", "weiss": "blanco|blanca", "grau": "gris|grises", "blau": "azul|azules", "gruen": "verde", "rot": "rojo|roja", "gelb": "amarillo|amarilla", "orange": "naranja|anaranjado",
          "lila": "morado|morada|violeta|lila|púrpura", "rosa": "rosa|rosado", "pink": "magenta|fucsia", "braun": "marrón|café|castaño", "tuerkis": "turquesa|cian", "beige": "beige|crema|arena",
          "dunkelgrau": "antracita|gris marengo", "dunkelblau": "azul marino|azul noche", "hellblau": "celeste|azul cielo", "dunkelrot": "granate|burdeos", "dunkelgruen": "verde bosque",
          "petrol": "azul petróleo|petróleo", "mint": "verde menta|menta", "oliv": "verde oliva|oliva|caqui", "senf": "mostaza|ocre"}
FARB_ENDUNGEN = ("", "s")
FARB_VORSILBEN = ("",)
FARBTON = {"hell": "{} claro", "": "{}", "dunkel": "{} oscuro"}
DUNKEL = r"(?:muy |mas |bien )?(?:oscur[oa]s?|oscurito)"
HELL = r"(?:muy |mas |bien )?(?:clar[oa]s?|clarito|palid[oa]s?|pastel)"
FARBMUSTER = rf"(?P<farbe>FARBWORTE)(?: (?:(?P<dunkel>{DUNKEL})|(?P<hell>{HELL})))?"
FARBE_NICHT = (r"\b(?:no|sin|ni|en vez de|en lugar de|tiene|tengo|es|esta|era|estaba|quedo|sigue|puesto|vuelto)"
               r"(?: (?:quiero|el|la|un|una|tan|mas|ahora|todo|en|color|de|fondo|pantalla|mi|ya))* $")
FARBE_IST = r"^ (?:no|ya no|fuera)\b"
WUNSCH = r"\b(?:pon\w*|haz\w*|cambia\w*|quiero|quisiera|gustaria|prefiero|dej\w*|usa\w*|configura\w*|necesito|que sea)\b"
FARBE_FUELL = r"color\w*|tono|solo|simplemente|muy|bien|mas|como|sea|se|vea|pantalla|poco|tan|ya|mejor|pero|tenga|tener"
BILDWORT = r"\b(?:imagen|imagenes|fotos?|dibujo|degradado|patron)\b"
ERSETZEN = r"\b(?:reemplaza\w*|sustituy\w*|remplaza\w*)\b"                # „ersetze das Bild durch Grau“: Das Bild soll gehen
BILD_WEG = (r"\b(?:quita\w*|elimina\w*|borra\w*|suprim\w*)(?: el| la| mi| esta| este)? (?:(?:imagen|foto) (?:de |del )?)?"
            r"(?:fondo(?: de (?:pantalla|escritorio))?|papel tapiz|wallpaper)\b")
OHNE_BILD = (r"\b(?:sin|ningun\w*|no|en vez de|en lugar de|desactiva\w*|quita\w*)(?: \w+){0,3} (?:imagen|imagenes|fotos?|wallpaper|papel tapiz)\b|\b(?:liso|solido|un solo color)\b")
BILD_ZURUECK = (r"\b(?:imagen|foto|fondo|wallpaper|papel tapiz)\b.*\b(?:de nuevo|otra vez|de vuelta|anterior\w*|antigu[oa]|original)\b"
                r"|\b(?:vuelve|volver|recupera\w*|restaura\w*|restablec\w*|devuelve\w*|otra vez|de nuevo)\b.*\b(?:imagen|foto|fondo|wallpaper|papel tapiz)\b")
DESIGN = r"\b(?:modo|tema|diseno|aspecto|estilo|apariencia)\b"
KANN_FRAGE = r"^(?:puedo|me (?:pones|cambias|haces|quitas)|se puede|podemos|podria|puede)\b"

EINSTELLEN = (rf"\b(configura\w*|ajust\w*|cambia\w*|conect\w*|empareja\w*|vincula\w*|anad\w*|agrega\w*|pon\w*|lent\w*|rapid\w*|pequen\w*|grandes?|activ\w*|enciend\w*|encend\w*)\b|{KAPUTT}")
KOPPELN = (r"\b(conect\w*|empareja\w*|vincula\w*)\b", r"\b(auriculares|cascos|audifonos|altavo\w*|raton|mouse|teclado|movil|celular|telefono)\b")
SEITEN = {r"wi ?fi|wlan|internet": "wlan", r"red|redes|ethernet|vpn": "netzwerk", r"bluetooth": "bluetooth", r"impresora\w*|imprimir|escaner": "drucker",
          r"pantallas?|monitor\w*|resolucion|letras?|fuentes?|texto|escala": "bildschirm", r"sonido|audio|altavo\w*|bocinas?|microfono|auriculares": "ton",
          r"raton|mouse|touchpad|panel tactil|puntero|cursor": "maus", r"teclado|teclas|atajos?": "tastatur", r"fondo( de (pantalla|escritorio))?|wallpaper": "hintergrund",
          r"(contrasena|clave)(?! (del?|de la) (wi ?fi|red|internet))|usuarios?|cuentas?": "benutzer", r"accesibilidad|lector de pantalla|lupa": "bedienungshilfen"}
NACHHER = [
    (rf"^(esta )?todo( esta)? (bien|ok|correcto|en orden|seguro|al dia|actualizado)\b|\b(como|que tal) (esta|va|anda)\b.*\b{DING}\b|\b(como|que tal) (estas|andas)\b|^(estado|resumen)$|\bactualiza\w*\b|\bal dia\b"
     rf"|\b{DING}\b.*\b(en orden|segur[oa]|protegid[oa]|bien)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = (r"^(?:por favor |puedes |podrias )*(?:abr\w*|inicia\w*|lanza\w*|ejecuta\w*|arranca\w*)(?: por favor)?(?: el programa| la aplicacion| la app| el| la| los| las| mi| mis)? "
           r"(?P<a>.+?)(?: por favor)?$")
EINSTELLUNGEN = r"(?:ajustes|configuracion|opciones)(?: de| del| para)?(?: la| el| los| las)? (?:{0})"
EINSTELLUNGEN_ALLEIN = "configuracion|ajustes"
PROGRAMMARTEN = {"navegador": "x-scheme-handler/https", "navegador web": "x-scheme-handler/https", "internet": "x-scheme-handler/https",
                 "correo": "x-scheme-handler/mailto", "correo electronico": "x-scheme-handler/mailto", "email": "x-scheme-handler/mailto", "e mail": "x-scheme-handler/mailto",
                 "mail": "x-scheme-handler/mailto", "correos": "x-scheme-handler/mailto", "archivos": "inode/directory", "carpetas": "inode/directory",
                 "gestor de archivos": "inode/directory", "explorador de archivos": "inode/directory", "explorador": "inode/directory"}
SUCHEN = r"^(por favor |puedes |podrias )*(donde (esta|estan|queda|puse|guarde|he (puesto|guardado)|encuentro|tengo)|busca\w*|encuentra\w*|encontrar|muestrame|ensename|localiza\w*)\b|^(no )?encuentro\b"
FUELLWORTE = """yo me mi mis tu tus su sus por favor puedes podrias una un unos unas el la los las lo le de del al a en con sin sobre para y o que es son esta estan estaba este ese esa esto eso
donde como cuando cual quien no busca buscar buscame encuentra encontrar encuentro muestrame muestra ensename localiza dame puse he puesto guarde guardado guardada guardados tengo hay
archivo archivos carpeta carpetas documento documentos todo toda todos todas llamado llamada ultimo ultima ultimos ultimas mes meses semana semanas ano hoy ayer nuevo nueva nuevos nuevas
ahora otra vez aqui alli algun alguna necesito quiero queda cosa cosas reciente recientes"""
