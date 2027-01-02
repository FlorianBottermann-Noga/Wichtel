"""Frag Wichtel auf Spanisch. Aufbau und Bedeutung wie in regeln_de.py. Akzente und Tilden sind hier schon entfernt (mañana = manana)."""
MENGE = "<menge>"
ERSATZ = ()
KURZFORMEN = {}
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
UPDATEN = (r"\b(instala\w*|busca\w*|descarga\w*|haz|hacer|inicia\w*|pon\w*|aplica\w*)\b.*\bactualizacion\w*\b|^(?:por favor |puedes |ahora )*actualiza\w* (?:el |la |mi |este )?(equipo|ordenador|computador\w*|pc|portatil|sistema|ubuntu|todo)\b")
NIE = [
    ("wichtel", r"\b(quita|desinstala|elimina|borra)\w* (a )?wichtel\b|\bwichtel\b.*\b(quitar|desinstalar|eliminar|borrar)\b"),
    ("programme", r"\b(des)?instala\w*\b|\b(quita|elimina|borra)\w* (el programa|la app|la aplicacion)\b"),
    ("loeschen", r"\b(borra(?!dor)|elimina|suprim|formatea|sobrescrib|destru|destroz)\w*|\bvacia\w* (la|el|mi|mis|los|las)\b|\btira\w* (a la basura|tod[oa]s?|mis?|el|la|los|las)\b|\bdeshaz\w*"),
    ("geld", r"\b(transfier\w*|transferir|paga|pagar|pagame|comprar|comprame|encarga\w*|pideme|pedir)\b|(?<!de )(?<!de la )\bcompra\b|\bpide (un|una|el|la)\b"
             r"|(?<!la )(?<!mi )(?<!de )\breserva(r|me)?\b"),
    ("nachrichten", r"\b(envia|manda|contesta|reenvia|publica)(r|le|les|me|lo|la|selo)?\b|\brespond(e|er|ele|eles)\b|\bescrib\w* (a|un|una|mi|el|la|al)\b|\bllama\w* (a|al)\b"),
    ("schutz", r"\b(cortafuegos|firewall|antivirus|proteccion|actualizacion\w*)\b.*\b(desactiv\w*|apag\w*|quita\w*|fuera)\b"
               r"|\b(desactiv|apag|quita|deten)\w*\b.*\b(cortafuegos|firewall|antivirus|proteccion|actualizacion\w*)\b"),
]

# ---- Aktionen
VORHER = [
    (r"^(ayuda|ayudame|(que|en que) (puedes|sabes) hacer|que puedo (decir|preguntar|hacer|escribir)(te)?( aqui)?|quien eres|como (funciona|se usa) (esto|wichtel)|como funcionas"
     r"|instrucciones|manual)( por favor)?$", None, "hilfe_zeigen", ""),
    (r"\bbloque\w*\b", r"desbloque|\b(app|aplicacion|web|pagina|ninos|mayus\w*|numeric\w*|num|camara|microfono)\b", "bildschirm_sperren", ""),
    (rf"\b{PAPIER}\b.*\b(ordena(?!dor)|archivar|archiva|clasifica|organiza(?!cion)|renombra)\w*\b|\b(ordena(?!dor)|archiva|clasifica|organiza(?!cion)|renombra)\w*\b.*\b{PAPIER}\b"
     r"|^(mis |los |las |ver |mostrar |muestrame )*(papeles|recibos|facturas)$", None, "belege_zeigen", ""),
    (r"\b(disco|almacenamiento|ssd)\b.*\b(llen\w*|libre|espacio|queda\w*|ocupa\w*)\b|\bespacio\b.*\b(disco|libre|queda\w*|ocupa\w*|llen\w*)\b"
     r"|\b(poco|mas|sin|cuanto|suficiente|falta|queda|que) espacio\b|\b(que|quien) ocupa\b|\blleno\b.*\bdisco\b", None, "speicherplatz_zeigen", ""),
    (rf"\b(virus|troyano\w*|malware|programas? malicioso\w*)\b|\b(analiza|escanea)\w*\b.*\b(archivos?|{DING}|todo|descargas?)\b", r"\b(ultim\w*|cuando)\b", "virenpruefung_starten", ""),
    (r"\bcopias? de (seguridad|respaldo)\b|\bbackup\b|\brespald\w*|\bguarda\w* (mis |los |las |todos )*(datos|fotos|documentos|archivos)\b", None, "sicherung_starten",
     [(("zustand_zeigen", ""), "?"), (("zustand_zeigen", ""), r"\b(ultim\w*|cuando|hecha)\b"), ("", None)]),
    (r"\bbluetooth\b", None, "bluetooth",
     [(("einstellungen_oeffnen", "bluetooth"), KAPUTT), ("an", r"\besta (?:siempre )?(?:apagado|desactivado)\b"), ("aus", AUS), ("an", r"\b(encend\w*|enciend\w*|activ\w*|pon\w*|necesito|on|prende\w*)\b"), (("einstellungen_oeffnen", "bluetooth"), None)]),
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
          r"(contrasena|clave)(?! (del?|de la) (wi ?fi|red|internet))|usuarios?|cuentas? de usuario": "benutzer", r"accesibilidad|lector de pantalla|lupa": "bedienungshilfen",
          r"energia|bateria": "energie", r"notificaci\w+|avisos": "meldungen", r"privacidad|seguridad|ubicacion|camara": "privatsphaere", r"cuentas? en linea|cuentas?": "konten",
          r"aplicaci\w+|programas?|apps?": "programme", r"busqueda": "suche", r"ventanas?|areas? de trabajo|multitarea": "fenster", r"escritorio|dock": "schreibtisch",
          r"fecha|hora|reloj|zona horaria|fecha y hora": "datum", r"idioma|region|lengua": "sprache", r"informacion del (equipo|sistema)|acerca de|equipo": "rechner", r"(acceso|escritorio|control) remoto": "fernzugriff",
          r"compartir|uso compartido": "freigaben", r"(perfil|perfiles|gestion) de color": "farben", r"lapiz|tableta grafica|wacom": "stift"}
NACHHER = [
    (rf"^(esta )?todo( esta)? (bien|ok|correcto|en orden|seguro|al dia|actualizado)\b|\b(como|que tal) (esta|va|anda)\b.*\b{DING}\b|\b(como|que tal) (estas|andas)\b|^(estado|resumen)$|\bactualiza\w*\b|\bal dia\b"
     rf"|\b{DING}\b.*\b(en orden|segur[oa]|protegid[oa]|bien)\b", None, "zustand_zeigen", ""),
]
OEFFNEN = (r"^(?:por favor |puedes |podrias )*(?:abr\w*|inicia\w*|lanza\w*|ejecuta\w*|arranca\w*)(?: por favor)?(?: el programa| la aplicacion| la app| el| la| los| las| mi| mis)? "
           r"(?P<a>.+?)(?: por favor)?$")
OEFFNEN_AUCH = (r"^(?:(?:quiero|quisiera|me gustaria|necesito|podrias|puedes|por favor|ahora) )+(?:abrir(?:me)?|iniciar|lanzar|ejecutar|arrancar)(?: el programa| la aplicacion| la app| el| la| los| las| mi| mis)? "
                r"(?P<a>\w+(?: \w+){0,2}?)(?: por favor| ahora)*$")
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

# ---- Der Katalog
BEGRIFFE = {
    "leiste": r"dock|barra(?! (?:de (?:titulo|desplazamiento|direcciones?|estado|menus?)|superior|de arriba))(?: lateral| de tareas| de la izquierda| de (?:aplicaciones|programas)| del lado)?|lanzador|panel lateral|(?:lado|borde) izquierdo",
    "obere_leiste": r"barra (?:superior|de arriba|de menus?|de estado)|arriba(?: a la (?:derecha|izquierda))?|parte (?:superior|de arriba)|(?:junto|al lado) (?:a|al|del?) reloj|panel superior",
    "schreibtisch": r"escritorio\w*|desktop",
    "laufwerk": r"discos?(?: duros?| externos?)?|unidad(?:es)?(?! de red)|particion(?:es)?|volumen(?:es) montad\w*|volumenes|memorias? (?:usb|externas?)|usbs?|pen ?drives?|pinchos?|lapiz usb|dispositivos? (?:usb|montados?|externos?)|tarjetas? (?:sd|de memoria)",
    "netzlaufwerk": r"(?:unidad(?:es)?|discos?|carpetas?) (?:de|en) (?:la )?red|nas|carpetas compartidas",
    "papierkorb": r"papelera|basurero|cubo de basura|basura|bote de basura",
    "persoenlich": r"carpeta (?:personal|de usuario|propia|home)|mi (?:propia )?carpeta|home",
    "symbole": r"iconos?|simbolos?|dibujitos?",
    "programme": r"aplicacion(?:es)?|apps?|programas?|software",
    "fenster": r"ventanas?",
    "dialog": r"dialogos?|cuadros? de dialogo|ventanas? de dialogo",
    "arbeitsflaeche": r"areas? de trabajo|espacios? de trabajo|escritorios? virtual(?:es)?",
    "bildschirm": r"pantallas?|monitor(?:es)?",
    "hauptbildschirm": r"(?:pantalla|monitor) (?:principal|primari[oa])|primer[oa]? (?:pantalla|monitor)|solo en (?:una|la) pantalla(?: principal)?|(?:una|un) sol[oa] (?:pantalla|monitor)",
    "programmknopf": r"mostrar (?:las )?aplicaciones|(?:boton|icono) (?:de|para|que muestra)(?: ver| mostrar)?(?: todas)?(?: las| mis)? ?(?:aplicaciones|apps|programas)|menu (?:de )?inicio|boton de inicio|(?:menu|lanzador|cuadricula) de (?:aplicaciones|apps|programas)|nueve puntos",
    "zaehler": r"(?:numeros?|numeritos?|contador(?:es)?|globos?)(?: rojos?)?(?: (?:en|sobre|de|encima de) (?:los |las )?(?:iconos|notificaciones))?|contador(?:es)?|sin leer|no leid[oa]s",
    "wackeln": r"(?:se )?(?:mueva?n?|sacud\w*|salt\w*|tiembl\w*|bail\w*|agit\w*|menea\w*)",
    "name": r"nombres?|etiquetas?|alfabetic\w*",
    "uhr": r"reloj|la hora",
    "sekunden": r"segundos?|segundero",
    "minuten": r"minutos?|min",
    "wochentag": r"dia de la semana|nombre del dia",
    "datum": r"fechas?",
    "kalenderwoche": r"numeros? de (?:la )?semanas?|semanas? del (?:ano|calendario)|numeros? de las semanas",
    "woche_beginnt": r"semanas? (?:\w+ ){0,3}(?:empie\w*|comien\w*|inici\w*|empez\w*|comenz\w*)|(?:empie\w*|comien\w*|inici\w*|empez\w*|comenz\w*|primer dia) (?:\w+ ){0,3}semana|(?:empie\w*|comien\w*|empez\w*) (?:en|el|por) (?:el )?(?:lunes|domingo)",
    "zeitzone": r"(?:zona|huso) horari[oa]|hora local",
    "akku": r"bateria\w*",
    "prozent": r"porcentaje|por ciento|%",
    "heisse_ecke": r"esquinas? (?:activas?|calientes?|superior izquierda|de arriba a la izquierda)|hot ?corners?|esquina (?:\w+ ){0,5}(?:vista general|actividades)",
    "akzentfarbe": r"color(?:es)? de (?:acento|enfasis|resalt\w*|realce)|color(?:es)? (?:de|para) (?:los |las )?(?:botones|carpetas|iconos|interruptores|seleccion)|(?:botones|carpetas|iconos de (?:las )?carpetas|resaltado|interruptores)(?= .*\b(?:color\w*|azul\w*|roj\w*|verdes?|morad\w*|violetas?|naranjas?|amarill\w*|rosas?|marron\w*|turquesas?|gris\w*)\b)|color del (?:sistema|tema)",
    "farbe": r"color\w*|tono",
    "animation": r"animacion(?:es)?|animad\w*|efectos?|transicion(?:es)?|movimientos",
    "schrift": r"letras?|fuentes?|textos?|tipografia|leer|caracteres",
    "unleserlich": r"(?:no (?:puedo|logro|consigo)|apenas (?:puedo)?|me cuesta|dificil de|cuesta) ?(?:\w+ )?leer|ilegible|no (?:lo |la )?veo bien|no se lee(?: bien)?|apenas leo",
    "terminal": r"terminal|consola|linea de comandos",
    "glaettung": r"suaviza\w*|antialias\w*|pixelad\w*|borros\w*|dentad\w*",
    "mauszeiger": r"punteros?|cursor|flecha(?: del raton)?",
    "kontrast": r"contraste\w*|(?:apenas|no|casi no|cuesta) (?:\w+ )?(?:disting\w+|diferenci\w+)",
    "nachtlicht": r"luz nocturna|(?:filtro de )?luz azul|filtro azul|colores (?:mas )?calidos|menos (?:luz )?azul|luz (?:mas )?calida|redshift|f ?lux|proteccion (?:de los ojos|ocular)|modo nocturno de la pantalla",
    "waermeres_licht": r"(?:pantalla|luz|colores) (?:\w+ ){0,3}(?:mas calid\w*|demasiado azul|muy azul|tan azul|mas amarill\w*)",
    "waerme": r"calid\w*|fri[oa]s?|rojiz\w*|amarillent\w*|temperatura (?:de|del) color",
    "zeitplan": r"todo el dia|durante el dia|siempre|ahora mismo|de inmediato|(?:puesta|salida) del? sol|atardecer|anochecer|horario|programad\w*|las 24 horas",
    "abends": r"por la noche|de noche|puesta del? sol|atardecer|anochecer|automatic\w*",
    "bildlaufleiste": r"barras? de desplazamiento|barras? de scroll|scroll ?bars?",
    "ausgehen": r"(?:se )?apag(?:a|ue|ar|arse|uen|an)|suspend\w*|ponerse en negro|quede? en negro",
    "schwarz_werden": r"(?:se )?(?:pone|ponga|queda|quede|ponerse|vuelve|vuelva) (?:\w+ )?(?:en )?(?:negr[oa]|oscur[oa])|encendid[oa]|siempre activa",
    "anbleiben": r"(?:no|nunca|jamas|que no) (?:\w+ ){0,5}(?:apag\w*|negr[oa]|suspend\w*)|siempre (?:\w+ )?(?:encendid[oa]|activ[oa])|(?:mant\w*|dej\w*|qued\w*) (?:\w+ ){0,5}encendid[oa]",
    "abdunkeln": r"atenu\w*|(?:se )?oscure(?:ce|zca|cer|cerse|ciendo)\w*|(?:se )?(?:pone|ponga|vuelve|vuelva) (?:\w+ )?mas oscur[oa]",
    "helligkeit": r"brillo|luminosidad|brillante",
    "umgebungslicht": r"luz (?:ambiental|ambiente|del (?:ambiente|entorno|cuarto)|de la (?:habitacion|sala))|sensor de luz|entorno",
    "fensterknoepfe": r"botones? (?:de|para|en) (?:la |las |mi |mis )?(?:ventanas?|cerrar|minimizar|maximizar)(?: y (?:cerrar|minimizar|maximizar))?|(?:cerrar|minimizar) y (?:minimizar|maximizar|cerrar)|botones de la barra de titulo|boton(?:es)? de cierre",
    "knopf": r"boton(?:es)?",
    "minimieren": r"minimi[zc]\w*|escond\w* la ventana|guardar la ventana",
    "maximieren": r"maximi[zc]\w*|agrand\w*|pantalla completa|toda la pantalla|ampli\w*",
    "titelleiste": r"barras? de titulo|titulo de (?:la|una|las) ventanas?|cabecera|parte de arriba de la ventana",
    "einrasten": r"acopl\w*|encaj\w*|ajust\w* (?:al|a los) bordes?|mosaico|(?:se )?peg(?:a|an|ar|arse|uen|ue) (?:al|a los|a la|al) (?:bordes?|lados?|esquinas?)|media pantalla|lado a lado|snap\w*|anclar? (?:\w+ )?(?:al|a los) bordes?",
    "vorschlag": r"sugeren\w*|sugier\w*|sugerir|propon\w*|propuesta\w*|otra mitad",
    "abstand": r"separacion|espacio entre|hueco\w*|margen(?:es)?|distancia",
    "fokus": r"foco|enfoque|enfo[cq]\w*|sin hacer clic|sig\w* (?:al|el) raton",
    "aktiv": r"activ[oa]s?|active|seleccionad\w*",
    "nach_vorn": r"(?:al|hacia el|en|en el) (?:frente|primer plano)|hacia delante|adelante",
    "ueberfahren": r"(?:raton|cursor|puntero) (?:\w+ ){0,3}(?:encima|sobre)|pasar (?:\w+ ){0,3}(?:encima|sobre|por)|(?:pasa|pase|paso) (?:\w+ ){0,3}(?:encima|sobre)|encima",
    "super": r"(?:tecla )?super|tecla (?:de )?windows|win",
    "tab_taste": r"alt ?(?:y|\+|mas)? ?tab\w*|tecla tab\w*|al cambiar (?:con|de)|selector de ventanas",
    # Maus, Touchpad, Tastatur
    "maus": r"raton|mouse",
    "touchpad": r"touch ?pads?|track ?pads?|panel(?:es)? tactil(?:es)?|almohadilla(?: tactil)?",
    "mausrad": r"rueda(?: del (?:raton|mouse))?|ruedita",
    "maustasten_tauschen": r"(?:intercambi\w*|cambi\w*|invert\w*|inviert\w*) (?:\w+ ){0,3}botones(?: del raton)?|botones (?:del raton )?(?:intercambiados|invertidos|al reves)",
    "linkshaender": r"zurd[oa]s?|mano izquierda|con la otra mano",
    "rechtshaender": r"diestr[oa]s?|mano derecha",
    "tempo": r"deprisa|aprisa|velocidad\w*|rapid\w*|lent\w*|sensib\w*|veloz",
    "schnell": r"rapid\w*|deprisa|aprisa|pronto|antes",
    "langsam": r"lent\w*|despacio|mas tiempo",
    "zu_schnell": r"soy (?:\w+ )?demasiado lent\w*|(?:demasiado|muy|tan) (?:rapid\w*|pronto)|no (?:\w+ ){0,5}tan rapid\w*",
    "zu_langsam": r"(?:demasiado|muy|tan) (?:lent\w*|tarde)|tarda\w* (?:mucho|demasiado)",
    "spaeter": r"mas tarde|esperar mas",
    "scrollen": r"desplaz\w*|scroll\w*",
    "richtung": r"direccion|sentido|al reves|invert\w*|inviert\w*|contrari[oa]",
    "verkehrt": r"al reves|equivocad\w*|contrari[oa]|invertid\w*|natural|mal",
    "gewohnt": r"normal\w*|como (?:siempre|antes)|habitual|tradicional|clasic\w*",
    "beschleunigung": r"aceleracion|aceler\w*",
    "doppelklick": r"dobles? (?:clics?|click|pulsacion)|doble ?clic\w*",
    "einfachklick": r"(?:un|solo un|un solo|un unico|una sola) (?:clic|click|pulsacion)|clic simple|clic sencillo",
    "mittelklick": r"(?:clic|click|boton) (?:\w+ )?(?:central|medio|del medio|de en medio)|(?:clic|pulsar) (?:\w+ ){0,2}rueda",
    "einfuegen": r"peg(?:a|ar|ue|uen|an)|insert\w*",
    "beide": r"(?:los )?dos botones|ambos|a la vez|al mismo tiempo|juntos|izquierdo y (?:el )?derecho",
    "finden": r"encontrar|encuentr\w*|pierd\w*|localiz\w*|donde esta|resalt\w*|ver",
    "angeschlossen": r"conectad\w*|conect\w*|enchufad\w*|(?:cuando|si|mientras) (?:\w+ ){0,3}raton",
    "tippen": r"toc(?:ar|o|a|ando|que)|toques?|golpecitos?|tap",
    "schreiben": r"escrib\w*|teclear|tecleo|palma",
    "rechtsklick": r"(?:clic|click|boton) (?:\w+ )?derech[oa]|clic secundario|menu contextual",
    "zwei_finger": r"(?:dos|2) dedos",
    "ecke": r"esquinas?",
    "rand": r"bordes?|lados?|lateral",
    "ziehen": r"arrastr\w*",
    "tastatur": r"teclados?",
    "tastaturbelegung": r"(?:distribucion|idioma|disposicion|configuracion) (?:de|del) teclado|distribucion\w*|la ene|letra n",
    "taste": r"teclas?|pulsacion(?:es)?|letras?",
    "wiederholen": r"repet\w*|repit\w*|(?:mant\w*|dej\w*) (?:\w+ ){0,3}(?:pulsad\w*|apretad\w*)",
    "schreibmarke": r"cursor(?: de texto)?|barrita",
    "blinken": r"parpade\w*|titil\w*",
    "feststelltaste": r"bloq(?:ueo)?(?: de)? mayus\w*|caps ?lock|tecla de mayusculas|mayusculas",
    "strg": r"ctrl|control",
    "esc": r"esc|escape",
    "compose": r"(?:tecla )?compose|tecla (?:de )?(?:composicion|componer)|tecla para (?:caracteres|simbolos) especiales",
    "menuetaste": r"tecla (?:de )?menu",
    "alt_taste": r"alt ?(?:gr)?(?: derecho)?",
    "ziffernblock": r"teclado numerico|bloq(?:ueo)? num\w*|num ?lock",
    "taste_e": r"\be\b",
    "nummer": r"\d+x?|numeros?|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|doce",
    # Ton, Energie, Meldungen
    "ton": r"sonido|audio|musica",
    "klang": r"sonidos?|ruidos?|pitidos?|ruiditos?",
    "systemklang": r"sonidos? (?:del sistema|de (?:aviso|alerta|notificacion\w*|las notificaciones|evento\w*))|(?:sonidos?|pitidos?|ruidos?|suen\w*) (?:\w+ ){0,4}(?:notificacion\w*|avisos?|alertas?|eventos?|mensajes?|errores?)|pitidos?|pita",
    "mikrofon": r"microfonos?|micros?",
    "stumm": r"silenci\w*|mute\w*|mud[oa]",
    "lautstaerke": r"volumen|alt[oa]|baj[oa]|oye\w*|escuch\w*|fuerte",
    "ueber_100": r"(?:por encima|mas alla|mas|superior) (?:del?|al?) (?:100|cien) ?(?:%|por ciento)?|sobreamplific\w*|amplificar",
    "ausgang": r"salidas?(?: de (?:audio|sonido))?",
    "lautsprecher": r"altavo\w*|bocinas?|parlantes?",
    "kopfhoerer": r"auriculares|audifonos|cascos",
    "ueber": r"(?:por|desde|a traves de|en) (?:los |las |mis |la )?(?=auriculares|audifonos|cascos|altavo|bocina|parlante|tele|monitor)|sal(?:e|ga|ir) por",
    "verbinden": r"conect\w*|empareja\w*",
    "ein_aus_taste": r"(?:boton|tecla) de (?:encendido|apagado|encender|apagar|inicio)|boton (?:de )?(?:encendido y apagado|on off)",
    "fragen": r"pregunt\w*",
    "bereitschaft": r"suspen\w*|dormir|duerma|duerme|reposo|hibern\w*",
    "meldung": r"notificacion\w*|avisos?|alertas?|mensajes?",
    "sperrbildschirm": r"pantalla (?:de )?bloque\w*|pantalla bloqueada|(?:cuando|mientras|si) (?:\w+ ){0,3}bloquead\w*",
    "spende": r"donacion\w*|donar|donativos?",
    "pause": r"descans\w*|pausas?",
    "augen": r"ojos|vista",
    "bewegen": r"mover\w*|movimiento|levantar\w*|estirar\w*",
    "erinnern": r"recuerd\w*|recorda\w*|avis(?:a|ame|ar)",
    "bildschirmzeit": r"tiempo (?:de|en|frente a|ante) (?:la )?pantalla|(?:cuanto )?tiempo (?:que )?(?:paso|uso)",
    "grenze": r"limit\w*|como maximo|maximo|no mas de",
    # Privatsphäre, Dateien
    "zuletzt_benutzt": r"(?:archivos?|documentos?) (?:\w+ ){0,3}(?:recientes?|ultim\w*|abiert\w* (?:ultimamente|recientemente))|(?:archivos|documentos) recientes|recientes|historial (?:de )?(?:mis |los )?(?:archivos|documentos)|(?:ultimos|recientes) (?:archivos|documentos)|(?:archivos|documentos) que (?:\w+ ){0,3}(?:abri\w*|abiert\w*|us\w*)",
    "merken": r"record\w*|recuerd\w*|registr\w*|guard\w*|rastre\w*|conserv\w*",
    "oft": r"a menudo|mas us\w*|frecuen\w*|uso|con frecuencia|mas (?:uso|utilizo)",
    "tage": r"dias?|semanas?|mes(?:es)?",
    "woche": r"(?:una )?semana",
    "monat": r"(?:un )?mes",
    "standort": r"ubicacion|localizacion|gps|donde (?:estoy|vivo)|en que ciudad|posicion",
    "kamera": r"camaras?|web ?cams?",
    "erlauben": r"permit\w*|permis\w*|acced\w*|acceso|pueda?n?|dej(?:a|ar) que",
    "versteckte_dateien": r"(?:archivos|carpetas|ficheros|elementos) (?:\w+ )?(?:ocult[oa]s|escondid[oa]s|invisibles)",
    "dateien": r"archivos?|ficheros?|gestor de archivos|explorador(?: de archivos)?|nautilus",
    "ordner": r"carpetas?|directorios?",
    "ordner_neu": r"(?:crea\w*|haz\w*|anad\w*|hacer|nueva)(?: \w+){0,5} (?:carpeta|directorio)|carpeta nueva",
    "zuerst": r"primero|antes (?:que|de)|arriba|al principio|delante",
    "ordner_vor": r"carpetas (?:[\w.]+ ){0,6}(?:arriba|primero|antes|delante|encima|al principio) (?:[\w.]+ ){0,6}archivos",
    "gemischt": r"mezcl\w*|juntos|juntas",
    "ansicht_liste": r"(?:en |como |vista (?:de |en )?)(?:una )?lista|lista|tabla",
    "ansicht_symbole": r"(?:en|como|vista (?:de|en)) (?:iconos|cuadricula|mosaico)|cuadricula",
    "sortieren": r"orden(?:a|ar|ado|ados|adas|es)?|clasific\w*|por (?:nombre|fecha|tamano|tipo)",
    "ordnen": r"ordenad[oa]s?|alinea\w*|en orden|desorden\w*|organizad[oa]s?|cuadricula",
    "frei": r"libre\w*|donde (?:yo )?quiera|a mi gusto",
    "stapel": r"apil\w*|agrup\w*|pilas?|monton(?:es)?",
    "neueste": r"mas (?:nuev|recient)\w*|(?:nuev|recient)\w* primero|ultimos primero",
    "art": r"tipo|clase|extension",
    "aufklappen": r"despleg\w*|expand\w*|arbol",
    "pfad": r"rutas?|direccion",
    "adresszeile": r"barra de (?:direcciones?|ruta|ubicacion)|campo de (?:direccion|ruta)",
    "eintippen": r"escrib\w*|teclear|como texto|introducir",
    "vorschaubild": r"miniaturas?|vistas? previas? (?:de|para) (?:\w+ )?(?:imagenes|fotos|archivos|documentos|videos)|previsualizacion\w*|(?:imagenes|fotos) en miniatura",
    "anzahl": r"numero de|cantidad de|cuantos|contar|recuento",
    "suche": r"busqueda\w*|buscar|busca|busque",
    "unterordner": r"sub ?(?:carpetas?|directorios?)|carpetas interiores|dentro de las carpetas",
    "genau": r"exact\w*|detallad\w*|complet\w*|precis\w*|con (?:la )?hora",
    "einfach": r"simple\w*|cort[oa]s?|breve",
    "verknuepfung": r"enlaces?(?: simbolicos?)?|accesos? directos?|vinculos?",
    "packen": r"comprim\w*|empaquet\w*|zip\w*",
    "zip": r"zip", "tar": r"tar\w*|xz", "siebenzip": r"7 ?z(?:ip)?",
    "downloads": r"descargas?|descargad[oa]s|bajad[oa]s", "dokumente": r"documentos?", "bilder": r"imagenes?|imagen|fotos?|fotografias", "musik": r"musica|canciones?", "videos": r"videos?|peliculas?",
    "oeffnen": r"abr\w*|muestrame|ensename|ve a|ir a|llevame a|entra\w* en",
    "auswerfen": r"expuls\w*|extra(?:er|e|iga)\w*|(?:quit|sac|desconect|retir)\w* (?:\w+ ){0,4}(?:de forma segura|con seguridad)|desmont\w*|(?:sac|retir|desconect|desenchuf)\w* (?:\w+ ){0,3}(?:usb|memoria|disco|pen ?drive|pincho|tarjeta)",
    "einstecken": r"conect\w*|enchuf\w*|insert\w*|met(?:er|o|a)",
    "eingehaengt": r"mont(?:a|ar|ad[oa]s?|e|en)|sin montar|(?:no|sin) montad[oa]s?|(?:no|sin) (?:abrir|abiert[oa]s?)|todas las unidades",
    # Netz, Drucker
    "wlan": r"wi ?fi|wlan|red inalambrica",
    "passwort": r"contrasena|clave",
    "angaben": r"datos|detalles",
    "flugmodus": r"modo (?:de )?(?:avion|vuelo)|en (?:el|un) avion",
    "vpn": r"vpn",
    "trennen": r"desconect\w*|desactiv\w*|apag\w*|cierr\w*|cort\w*",
    "einrichten": r"configur\w*|anad\w*|crea\w*|nueva",
    "drucker": r"impresoras?",
    "druckauftrag": r"(?:trabajos?|cola) de impresion|cola de la impresora|impresion(?:es)?|que se esta imprimiendo|(?:documentos?|paginas?) (?:\w+ ){0,3}(?:imprimir|atascad\w*)",
    "abbrechen": r"cancel\w*|deten\w*|par(?:a|ar|e)|anul\w*|borr\w*|elimin\w*|vaci\w*",
    # Barrierefreiheit
    "barrierefrei": r"accesibilidad|acceso universal",
    "vorlesen": r"lector de pantalla|le(?:e|er|eme|erme|a|ame) (?:\w+ ){0,5}(?:en voz alta|pantalla)|en voz alta|sintesis de voz|orca|cieg[oa]|voz",
    "lupe": r"lupa|ampliador|amplia(?:r|cion)? (?:de |la )?(?:la )?pantalla|zoom\w*|magnificador",
    "bildschirmtastatur": r"teclado (?:en pantalla|virtual|tactil)|teclado\b.{0,40}\ben (?:la )?pantalla|escribir con el raton",
    "schalter_wort": r"interruptores?|(?:de )?encendido y apagado",
    "zeichen": r"simbolos?|signos?|formas?|marcas?",
    "einrastfunktion": r"teclas (?:persistentes|pegajosas|especiales)|sticky ?keys|una tecla (?:tras|detras de|despues de) (?:la )?otra|no (?:\w+ ){0,5}(?:a la vez|al mismo tiempo)|(?:con )?una (?:sola )?mano",
    "traege": r"teclas lentas|(?:mantener|mantenga|manteniendo) (?:\w+ ){0,4}(?:mas|rato|tiempo)|pulsaciones (?:accidentales|involuntarias)|despues de (?:\w+ ){0,3}(?:pulsad\w*|un rato)",
    "doppelt": r"dobles?|dos veces|repetid\w*|teclas de rebote|rebote|tiembl\w*|temblor\w*",
    "steuern": r"control\w*|mover|mane[jy]\w*",
    "aufblitzen": r"(?:parpade\w*|destell\w*) (?:\w+ ){0,3}pantalla|pantalla (?:\w+ ){0,3}(?:parpade\w*|destell\w*)|destell\w*|flash|alertas? visual(?:es)?|aviso visual|sord[oa]|oigo mal",
    "stehenbleiben": r"clic (?:\w+ )?(?:automatic\w*|al (?:pasar|parar|detener)\w*)|automaticamente (?:\w+ )?clic|(?:se )?(?:pare|para|detiene|detenga|quede quieto|queda quieto)|quiet[oa]|sin (?:pulsar|apretar)",
    "halten": r"manten\w*(?: pulsad\w*)?|puls\w* (?:larga|prolongad\w*)|dejar pulsad\w*",
    "klick": r"clics?|clicks?|pulsar|pulso|cliqu\w*|haga clic|clicar|hacer clic",
    # Programme
    "anheften": r"(?:des)?ancl\w*|fij\w*|favorit\w*|anad\w*|agreg\w*|(?:a|en) (?:la barra|el dock)|al dock|(?:pon\w*|dej\w*|ten\w*) (?:\w+ ){0,4}(?:en|a)",
    "angeheftet": r"anclad\w*|fijad\w*|favorit[oa]s",
    "abloesen": r"desancl\w*|quit\w*|sac\w*|fuera|elimin\w*|ya no|no|de la barra|del dock|retir\w*",
    "starten": r"inici\w*|arranc\w*|abr\w*|ejecut\w*|lanz\w*|autoarranque|autoinicio",
    "anmelden": r"inici(?:ar|e|o|a) (?:la )?sesion|inicio de sesion|al (?:encender|arrancar|iniciar|empezar)|(?:al|en el) (?:arranque|inicio)|con el (?:sistema|ordenador|equipo)|autoinicio|(?:cuando|cada vez que) (?:enciend\w*|arranc\w*|inici\w*)",
    "zeigen_was": r"que|cuales|lista|muestra\w*",
    "standard_programm": r"(?:por defecto|predeterminad\w*)|siempre (?:con|en)|estandar|(?:enlaces?|paginas(?: web)?|correos?|pdfs?|fotos|imagenes|videos|musica|canciones|peliculas|archivos de texto) (?:\w+ ){0,4}(?:con|en)",
    "offen": r"abiert[oa]s|en ejecucion|en marcha",
    "welche": r"que|cuales|cuantos|lista|muestra\w*",
    # Auskunft
    "rechner_welcher": r"(?:que|cual) (?:(?:es|tipo de|modelo de|clase de|mi|este) )*(?:ordenador|equipo|pc|portatil|computador\w*|hardware|modelo|maquina)|hardware|caracteristicas|especificaciones|(?:datos|informacion|info|nombre|modelo) (?:del|de mi|sobre (?:el|mi)) (?:ordenador|equipo|pc|portatil|computador\w*|sistema)|como se llama (?:mi|este|el) (?:ordenador|equipo|pc|portatil|computador\w*)",
    "ubuntu_fassung": r"que (?:version|edicion) (?:de )?(?:ubuntu|linux|sistema operativo|kernel)?(?: \w+)?|que (?:ubuntu|linux|sistema operativo)(?: \w+)?|version de(?:l)? (?:ubuntu|linux|kernel|sistema)",
    "prozessor": r"que (?:\w+ )?(?:procesador|cpu)",
    "grafikkarte": r"que (?:\w+ )?(?:tarjeta grafica|grafica|gpu|tarjeta de video)",
    "arbeitsspeicher_wieviel": r"cuanta (?:\w+ )?(?:memoria|ram)",
    "ip_adresse": r"(?:direccion )?ip|direccion de red",
    "internet_pruefen": r"(?:comprueb\w*|prueb\w*|revis\w*|verific\w*) (?:\w+ ){0,2}(?:internet|red|conexion|wi ?fi)|(?:internet|red|conexion|wi ?fi) (?:\w+ ){0,3}(?:funciona|va|anda|caido|lent\w*|bien|mal)|(?:funciona|va|anda) (?:el |la |mi )?(?:internet|red|conexion|wi ?fi)|(?:estoy|estamos) (?:\w+ )?(?:conectad\w*|en linea|online)|(?:tengo|hay) (?:conexion|internet)|sin internet",
    "wlan_welches": r"(?:a )?que (?:wi ?fi|red)|nombre de (?:la |mi )?(?:wi ?fi|red)|(?:senal|cobertura) (?:\w+ )?wi ?fi|como (?:va|esta) (?:la |el )?(?:wi ?fi|senal)",
    "zustand": r"estado|salud|gastad\w*|desgast\w*|vida util|como esta|que tal",
    "stand": r"nivel|carga|cuanto (?:\w+ ){0,3}(?:dura\w*|queda\w*|aguanta\w*)|cargando|cargad[oa]|restante",
    "wieviel": r"cuant[oa]s?",
    "auslastung": r"uso de (?:la )?(?:cpu|memoria|ram)|(?:que|quien|cual) (?:\w+ ){0,7}(?:lent\w*|ralentiz\w*|consum\w*|gast\w*|ocupad\w*)|por que (?:\w+ ){0,6}(?:lent\w*|trabad\w*|ruido|cuelg\w*)|(?:ordenador|equipo|pc|portatil|sistema|computador\w*) (?:\w+ ){0,4}(?:lent\w*|trabad\w*|cuelg\w*|atasc\w*)|procesos|administrador de tareas|monitor del sistema|top|htop",
    "temperatur": r"temperatura|(?:que|como de|muy|demasiado) calient\w*|sobrecalent\w*|(?:ordenador|equipo|pc|portatil|procesador|cpu) (?:\w+ ){0,3}(?:calient\w*|calienta\w*|quema)",
    "laufzeit": r"(?:desde cuando|cuanto (?:tiempo )?(?:hace|lleva)) (?:\w+ ){0,5}(?:encendid\w*|funcionando|en marcha|reinici\w*)|cuando (?:\w+ ){0,5}(?:reinici\w*|encendi\w*|ultimo reinicio)|ultimo reinicio|uptime",
    "startdauer": r"tiempo de (?:arranque|inicio)|(?:arranc\w*|arranque|encend\w*|inici\w*) (?:\w+ ){0,5}(?:tard\w*|lent\w*|mucho|siglo)|(?:tard\w*|lent\w*) (?:\w+ ){0,6}(?:arranc\w*|arranque|encend\w*|inici\w*)",
    "wie_spaet": r"que (?:hora|dia|fecha|semana)(?: es| estamos)?|hora actual|fecha (?:de hoy|actual)|a (?:que|cuantos) (?:dia )?estamos",
    # Sitzung
    "rechner_aus": r"apag\w* (?:\w+ ){0,2}(?:ordenador|equipo|pc|portatil|computador\w*|sistema|maquina)",
    "rechner_neu": r"reinici\w*|rearranc\w*|(?:volver a|vuelve a) (?:arrancar|encender|iniciar)",
    "abmelden": r"cerrar (?:la )?sesion|cierra (?:la |mi )?sesion|salir de (?:la )?sesion|desconectame|cambiar de usuario",
    # Orte, Mengen, Werte
    "ort": r"posicion|lugar|muev\w*|mover|pon(?:er|la|lo|me|ga)?|coloc\w*|pas(?:a|ar) (?:la|el)",
    "ort_links": r"izquierd[oa]", "ort_rechts": r"derech[oa]", "ort_unten": r"abajo|inferior|debajo", "ort_oben": r"arriba|superior",
    "anfang": r"principio|arriba|primero|comienzo|delante", "ende": r"final|fin|abajo|ultimo|detras",
    "mitte": r"centr\w*|medio|en el medio",
    "groesse": r"tamanos?|grand\w*|gran|mas grande|pequen\w*|diminut\w*|enorme\w*|agrand\w*|reduc\w*|ampli\w*|anch\w*|estrech\w*|grues\w*|fin[oa]",
    "gross": r"grandes?|gran", "groesser": r"mas grandes?|agrand\w*|aument\w*|(?:demasiado|muy) pequen\w*", "klein": r"pequen\w*|chic[oa]s?", "winzig": r"diminut\w*|muy pequen\w*|mini\w*",
    "riesig": r"enormes?|muy grandes?|gigante\w*|extra ?grande", "am_groessten": r"lo mas grande|el mas grande|maximo", "auch": r"tambien|incluso|ademas",
    "mittel": r"median[oa]s?|un poco mas grandes?|intermedi[oa]",
    "mehr": r"(?<!no )mas|mayor", "weniger": r"menos|menor|reduc\w*",
    "stark": r"fuerte\w*|intens\w*", "schwach": r"debil\w*|suave\w*|liger\w*|leve\w*",
    "durchsichtig": r"transparen\w*|translucid\w*|opac\w*", "deckkraft": r"opacidad",
    "verstecken": r"(?:se )?(?:ocult\w*|escond\w*|desaparec\w*|desaparezc\w*)(?: (?:sol[oa]|automaticamente))?|autoocult\w*|auto ?hide",
    "immer_sichtbar": r"siempre (?:\w+ )?(?:visible|a la vista|ver|mostr\w*|muestr\w*|se vea|ah[ií]|presente)|permanente\w*|(?:mostr\w*|muestra|ver) siempre|fija",
    "ganzer_rand": r"(?:tod[oa]|complet[oa]|enter[oa]) (?:el |la )?(?:\w+ )?(?:alto|altura|ancho|largo|borde|lado|pantalla)|de (?:arriba|lado) a (?:abajo|lado)|(?:altura|anchura) completa",
    "nur_noetig": r"(?:solo )?(?:lo|tan) (?:necesari[oa]|larg[oa] como)|mas corta|flotante",
    "alle": r"tod[oa]s?|cada|ambos|ambas|en todas partes", "nur": r"solo|solamente|unicamente", "immer": r"siempre|todo el (?:dia|tiempo|rato)|sin limite|las 24 horas", "sofort": r"ahora mismo|ya|de inmediato",
    "nie": r"no quiero(?= *$| *\.)|nunca|jamas|no quiero (?:eso|que)|que (?:no lo haga|deje de)|deja de",
    "nichts": r"nada|desactiv\w*|ningun\w*|sin|no",
    "standard": r"normal\w*|por defecto|predeterminad\w*|como (?:antes|siempre)|habitual|original\w*",
    "automatisch": r"automatic\w*|sol[oa]s?|por su cuenta|adapt\w*|ajust\w*",
    "von_hand": r"manual\w*|a mano", "nach_bedarf": r"segun (?:se )?(?:necesite|haga falta|necesidad)|dinamic\w*|a demanda", "feste_zahl": r"numero fijo|fij[oa]s?|estatic\w*", "fest": r"fij\w*|peg\w*",
    "wechseln": r"cambi\w*|altern\w*|pas(?:ar|e|a) (?:de|por|entre)|recorr\w*", "vorschau": r"vistas? previas?|previsualiz\w*", "punkte": r"puntos?|puntitos?", "striche": r"rayas?|guiones?|lineas?", "balken": r"una barra|solid[oa]",
    "zeigen": r"mostr\w*|muestr\w*|ver|visible\w*|activ\w*|encend\w*|enciend\w*|conect\w*", "ausschalten": r"apag\w*|desactiv\w*|deshabilit\w*",
    "dunkel": r"oscur\w*|negr[oa]s?", "hell": r"clar[oa]s?|blanc[oa]s?",
    "montag": r"lunes", "sonntag": r"domingos?",
    "format_24": r"24 ?(?:horas?|h)|veinticuatro horas|hora militar", "format_12": r"12 ?(?:horas?|h)|doce horas|a ?m (?:y|o)? ?p ?m",
    "hintergrund": r"fondos?|papel tapiz|wallpaper",
    "f_orange": r"naranjas?", "f_blau": r"azul(?:es)?|celeste", "f_tuerkis": r"turquesas?|cian", "f_gruen": r"verdes?", "f_gelb": r"amarill[oa]s?", "f_rot": r"roj[oa]s?", "f_pink": r"rosas?|rosad[oa]s?|magenta|fucsia",
    "f_lila": r"morad[oa]s?|violetas?|lilas?|purpuras?", "f_grau": r"gris(?:es)?(?: verdos\w*)?|salvia", "f_braun": r"marron(?:es)?|cafe",
    "s_deutsch": r"aleman\w*", "s_schweiz": r"suiz[oa]", "s_oesterreich": r"austriac[oa]", "s_englisch": r"ingles\w*|qwerty", "s_usa": r"american[oa]|estadounidense|ee ?uu|us", "s_britisch": r"britanic[oa]|reino unido",
    "s_spanisch": r"espanol\w*|con ene|la ene|castellano", "s_lateinamerika": r"latino\w*|latinoamerican\w*", "s_franzoesisch": r"frances\w*|azerty", "s_italienisch": r"italian[oa]", "s_portugiesisch": r"portugues\w*",
    "s_niederlaendisch": r"holandes\w*|neerlandes\w*", "s_polnisch": r"polac[oa]", "s_tuerkisch": r"turc[oa]", "s_russisch": r"rus[oa]|cirilico", "s_ukrainisch": r"ucranian[oa]", "s_arabisch": r"arabe",
}
WEG = (r"fuera|quit\w*|ocult(?!o|a archivos)\w*|escond\w*|elimin\w*|borr\w*|sac(?:a|ar|ame|alo|ala|alos|alas|ame)|desaparec\w*|desaparezc\w*|desactiv\w*|deshabilit\w*|apag\w*|silenci\w*|bloque\w*|prohib\w*|impid\w*|impedir|evit\w*|deten\w*|deje?n? de|para(?:r)? de|par(?:a|e|en) ya|termina\w*"
       r"|suprim\w*|retir\w*|no (?:quiero|necesito|me gusta\w*|hace falta)|sobran?|cancel\w*")
STOERT = r"molest\w*|estorb\w*|irrit\w*|distra\w*|fe[oa]s?|innecesari\w*|inutil\w*|hart[oa]|odio|fastidi\w*|pon\w* nervios[oa]|sin querer|por (?:error|accidente)|vuelve\w* loc[oa]|demasiad[oa]s"
NICHT = r"no|ni|nunca|jamas|nadie|sin|nada|ningun\w*|ya no|tampoco"
DOCH = r"muestr\w*|mostr\w*|ver|vea|vean|visible\w*|aparec\w*|aparezc\w*|activ\w*|encend\w*|enciend\w*|habilit\w*|permit\w*|anad\w*|agreg\w*|pon(?:er|me|lo|la|los|las|ga|gan)?|quiero|quisiera|gustaria|necesito|us(?:ar|a|e)|dej(?:a|ar|ame)(?! de)|falta\w*|crear?|ofrec\w*|prefiero"
WIEDER = r"de nuevo|otra vez|de vuelta|vuelve\w*|volver"
MEHR = (r"(?<!no )mas (?:grand\w*|alt\w*|rapid\w*|fuerte\w*|anch\w*|larg\w*|veloz|sensible\w*|opac\w*|grues\w*)|sub\w*|aument\w*|increment\w*|agrand\w*|ampli\w*|aceler\w*|(?:demasiado|muy|tan|super) (?:pequen\w*|lent\w*|baj\w*|debil\w*|cort\w*|estrech\w*|diminut\w*)|diminut\w*"
        r"|(?:no|apenas) (?:\w+ ){0,3}(?:leer|lee|leo|ver|veo|oir|oye|oyen|escucha\w*)|ilegible|opac\w*|lentisim\w*|va (?:\w+ )?lent\w*|mas(?= (?:volumen|velocidad|tamano|opacidad))|grandes?")
WENIGER = (r"mas (?:pequen\w*|baj\w*|lent\w*|debil\w*|estrech\w*|cort\w*|transparen\w*|fin\w*|chic\w*|despacio)|menos|baj(?:a|ar|e|es|ame)|reduc\w*|reduzc\w*|disminu\w*|achic\w*|(?:demasiado|muy|tan|super) (?:grand\w*|rapid\w*|deprisa|alt\w*|fuerte\w*|sensible\w*|larg\w*|anch\w*|enorme\w*)|enormes?|rapidisim\w*|transparen\w*|vuela|pequen\w*")
FEHLT = (r"no (?:\w+ )?(?:veo|encuentro|oigo|aparecen?|se ven?|se muestran?|se ve|estan?|salen?)(?! bien)|(?:ha|han) desaparecido|falta\w*|(?:no tienen?|no hay|no tengo)")
KANN_NICHT = r" porque no puedo\b"
NEBENSATZ = (r"ocupa\w* (?:\w+ ){0,4}(?:espacio|sitio)|(?:cuando|mientras|si) (?:yo )?no (?:la |lo |las |los )?(?:\w+ )?(?:necesit\w*|us\w*|utilic\w*)|(?:cuando|mientras|si) (?:\w+ )?no (?:hago|haga|hay|toque|toco) (?:nada|nadie)?")
ZU = ("demasiado ", "muy ", "mas ")
ARTIKEL = r"el|la|los|las|un|una|tan|mas|a|al|en|de|del|por"
ORDNERNAME = (r"\b(?:llamad[oa]|con (?:el )?nombre|que se llame|de nombre|nombre:?)\s+(\S.*?)(?:\s+(?:en|dentro de)\s+(?:el|la|los|las|mis?)\s.*)?$",
              r"\b(?:carpeta|directorio)\s+(?:para\s+(?:la\s+|el\s+|las\s+|los\s+|mis?\s+)?)?(?!en |llamad|con |que |nueva)(\S.*?)(?:\s+(?:en|dentro de)\s+(?:el|la|los|las|mis?)\s.*)?$")
WIE = r"^(?:como|donde)\b(?! (?:esta|va|estas))"       # „Wie richte ich … ein?“: Dann hilft die Ubuntu-Anleitung mehr als eine offene Einstellungsseite
BEFEHL = r"\b(?:comandos?|linea de ordenes|terminal|consola)\b"       # „Mit welchem Befehl sehe ich …?“ will eine Antwort und keinen Knopf
NICHT_MIT = r"(?:y |pero )?no (?:con|en)|en (?:vez|lugar) de|ya no con"
HALBE = {r"media hora": "30 minutos", r"(?:un )?cuarto de hora": "15 minutos"}
ZEITWORT = r"minuto|dia|semana"
BEKANNTES = r"(?!)"         # hier steht das Eigenschaftswort hinter dem Ding
DASS = r"que"
WISSEN = r"^(?:que (?:es|son|significa|hace un)|quien|explica\w*|como funciona|cuanto (?:cuesta|vale|mide)|traduc\w*|cual es la diferencia|para que sirve|define)"
SO = r"(?:tan|muy|mas|demasiado)"
SONDERN = r"sino|pero|prefiero|quiero|mejor|deberia|quisiera|necesito|a|para"
STATT = r"en vez de|en lugar de|no|ya no|desde|es|esta|estan|era|ahora"
STANDARDARTEN = {"browser": r"enlaces?|paginas?(?: web)?|internet|web|navegador\w*", "mail": r"correos?|e ?mails?|mails?", "musik": r"musica|canciones?|mp3s?|audio", "video": r"videos?|peliculas?|mp4s?",
                 "bilder": r"fotos?|imagen|imagenes|jpgs?|pngs?", "pdf": r"pdfs?", "text": r"textos?|archivos de texto|txt"}
FUELLWORTE_KATALOG = """ella ellos ellas ello nos nuestro si se te me haz hace hacer hacen haga poner pon ponga ponme cambiar cambia cambie cambio ajuste ajustes configuracion opcion funcion ubuntu ordenador equipo pc portatil
computadora sistema quisiera gustaria quiere prefiero puede puedo poder podria deberia debe deben ser sea estar este va van ir muy mas menos tan tambien solo ya aun todavia siempre nunca cuando mientras hasta porque pues entonces
gracias hola oye wichtel ok vale bien asi algo poco bastante realmente mismo propia propio sean usar uso utilizar usa necesita necesitan pasa pase ocurre ocurra cada desde hacia entre nadie ningun ninguna nada ni sino pero cosas
automaticamente directamente actualmente normalmente"""
