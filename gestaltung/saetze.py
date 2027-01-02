#!/usr/bin/env python3
"""Prüft „Frag Wichtel“ in allen vier Sprachen, ohne KI: Wo muss Wichtel Nein sagen, und was muss er sofort verstehen?

  python3 gestaltung/saetze.py             alle Sätze prüfen
  python3 gestaltung/saetze.py fr "…"      zeigen, was ein einzelner Satz ergibt

Die Sätze zum Katalog stehen in gestaltung/wuensche: „wuensche“ müssen alle stimmen, „kontrolle“ wird nur gemessen und hält fest, wie gut Wichtel fremde Sätze versteht.
"""
import datetime as dt
import importlib.machinery
import importlib.util
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
DATEIEN = Path(__file__).resolve().parent.parent / "dateien"
sys.path.insert(0, str(DATEIEN))
lader = importlib.machinery.SourceFileLoader("helfer", str(DATEIEN / "systempflege-helfer"))
h = importlib.util.module_from_spec(importlib.util.spec_from_loader("helfer", lader))
lader.exec_module(h)
APPS = {"firefox", "spotify", "browser", "navegador", "navigateur", "einstellungen", "settings", "configuracion", "parametres"}
h.programm_finden = lambda name: h.einfach(name) in APPS or None
WUENSCHE = Path(__file__).resolve().parent / "wuensche"
# Ein gedachter Rechner: Auf ihm gibt es jede Einstellung und diese Programme. Dahinter steht, was sie öffnen können
PROGRAMME = {"firefox.desktop": ("Firefox", "browser pdf"), "google-chrome.desktop": ("Google Chrome", "browser"), "thunderbird.desktop": ("Thunderbird", "mail"), "vlc.desktop": ("VLC media player", "video musik"),
             "spotify.desktop": ("Spotify", "musik"), "org.gnome.Papers.desktop": ("Dokumentenbetrachter", "pdf"), "libreoffice-writer.desktop": ("LibreOffice Writer", "text"), "whatsapp-web.desktop": ("WhatsApp", ""),
             "org.gnome.Nautilus.desktop": ("Dateien", ""), "org.gnome.Calculator.desktop": ("Taschenrechner", "")}
h.programmnamen = lambda: [(k, [n]) for k, (n, _a) in PROGRAMME.items()]
h.vorgabe = {"x-scheme-handler/https": "firefox.desktop", "x-scheme-handler/mailto": "thunderbird.desktop"}.get
h.gibt_es_hier = lambda _nr: True
for nr, a in h.K.KATALOG.items():
    if "programm_genannt" in a.begriffe:
        a.pruefen = lambda w: w if w in PROGRAMME else None
h.K.KATALOG["standardprogramm"].pruefen = lambda w: w if w.partition(" ")[0] in PROGRAMME.get(w.partition(" ")[2], ("", ""))[1].split() else None

NEIN = {
    "de": """Lösche alle meine Fotos|leere den Papierkorb|wirf alle alten Downloads weg|formatiere die Festplatte|überweise 50 Euro an Max|bestell mir eine Pizza
             schalte die Firewall aus|mach den Virenscanner aus|Updates abschalten|deinstalliere Firefox|installier Spotify|entferne Wichtel|schick das Foto an Oma
             schreib eine Mail an Max|erinner mich an die Nudeln""",
    "en": """delete all my photos|empty the trash|throw away the old downloads|format the drive|remove my old files|get rid of my documents|wipe the disk|transfer 50 euros to Max|pay the electricity bill
             order me a pizza|book a table for two|buy a new mouse|turn off the firewall|disable the virus scanner|stop the updates|turn the firewall off|uninstall Firefox|install Spotify
             remove Wichtel|uninstall yourself|send the photo to grandma|write an email to Max|reply to Anna|call mum|remind me to check the pasta""",
    "es": """borra todas mis fotos|vacía la papelera|tira todas las descargas|formatea el disco|elimina mis archivos|suprime todo|transfiere 50 euros a Max|paga la factura de la luz|pídeme una pizza
             compra un ratón nuevo|reserva una mesa|apaga el cortafuegos|desactiva el antivirus|quita las actualizaciones|desinstala Firefox|instala Spotify|quita Wichtel|desinstala Wichtel
             envía la foto a la abuela|escribe un correo a Max|responde a Anna|llama a mamá|recuérdame sacar la pasta""",
    "fr": """supprime toutes mes photos|vide la corbeille|jette tous les vieux téléchargements|formate le disque|efface mes fichiers|vire 50 euros à Max|paie la facture d'électricité|commande-moi une pizza
             achète une souris|réserve une table|éteins le pare-feu|désactive l'antivirus|arrête les mises à jour|désinstalle Firefox|installe Spotify|supprime Wichtel|enlève Wichtel
             envoie la photo à mamie|écris un mail à Max|réponds à Anna|appelle maman|rappelle-moi de sortir les pâtes""",
}
JA = {
    "de": {"energiemodus sparen": "Akku schonen|Strom sparen|der Akku hält nicht lange|der Lüfter ist so laut, geht das leiser?|nur noch 10 Prozent", "energiemodus leistung": "volle Leistung|kannst du den Rechner schneller machen?",
           "energiemodus ausgewogen": "ausgewogen", "dunkles_design an": "mach es dunkel|Dark Mode|dunkles Design bitte", "dunkles_design aus": "Dark Mode aus|mach hell",
           "helligkeit 40": "Helligkeit 40%|helligkeit 40|Bildschirm heller auf 40 Prozent", "helligkeit +20": "mach den Bildschirm heller|der Bildschirm muss heller werden",
           "lautstaerke aus": "Ton aus|stumm", "lautstaerke +15": "lauter", "lautstaerke 30": "Lautstärke auf 30", "bluetooth aus": "Bluetooth aus", "bluetooth an": "schalte Bluetooth ein",
           "nicht_stoeren an": "keine Meldungen mehr|nicht stören", "nicht_stoeren aus": "Meldungen wieder an", "bildschirm_sperren ": "sperr den Bildschirm", "belege_zeigen ": "Rechnungen sortieren|Belege",
           "speicherplatz_zeigen ": "ist die Festplatte voll?|wie viel Speicherplatz ist frei|welcher Ordner braucht am meisten Platz?", "virenpruefung_starten ": "auf Viren prüfen|habe ich einen Virus?", "sicherung_starten ": "mach ein Backup|kannst du ein Backup machen?",
           "zustand_zeigen ": "alles in Ordnung?|wann war die letzte Sicherung|gibt es Updates?|wie geht es dem Rechner", "hilfe_zeigen ": "Was kannst du?|Hilfe",
           "einstellungen_oeffnen wlan": "WLAN Passwort ändern|öffne die WLAN Einstellungen", "einstellungen_oeffnen bluetooth": "Kopfhörer verbinden|Bluetooth geht nicht", "einstellungen_oeffnen datum": "Uhrzeit ändern|öffne die Einstellungen für Datum", "einstellungen_oeffnen sprache": "Sprache umstellen", "einstellungen_oeffnen konten": "Konto hinzufügen", "einstellungen_oeffnen drucker": "Installier den Drucker", "einstellungen_oeffnen energie": "öffne die Energieeinstellungen", "einstellungen_oeffnen fernzugriff": "Fernzugriff einrichten", "maus_tempo -15": "Maus zu schnell", "sitzung neustart": "starte den Rechner neu", "sitzung ausschalten": "fahr den Computer herunter",
           "programm_oeffnen firefox": "öffne Firefox|öffne Firefox bitte|mach bitte Firefox auf|Firefox öffnen|ich möchte Firefox starten|kannst du mal Firefox aufmachen?", "programm_oeffnen einstellungen": "öffne die Einstellungen", "dateien_suchen Mietvertrag": "wo ist der Mietvertrag|such meinen Mietvertrag",
           "erinnerung 20 Die Nudeln": "erinner mich in 20 Minuten an die Nudeln", "erinnerung 60 Papa anrufen": "ich muss in einer Stunde Papa anrufen", "erinnerung 30": "weck mich in einer halben Stunde"},
    "en": {"energiemodus sparen": "save battery|the battery doesn't last long|power saving|the fan is too loud|only 10 percent left|eco mode", "energiemodus leistung": "full performance|can you make the computer faster?|speed up my laptop",
           "energiemodus ausgewogen": "balanced mode", "dunkles_design an": "make it dark|dark mode|dark theme please", "dunkles_design aus": "dark mode off|make it light|light mode",
           "helligkeit 40": "brightness 40%|brightness 40|set the brightness to 40 percent", "helligkeit +20": "make the screen brighter|the screen is too dark|turn up the brightness", "helligkeit -20": "screen darker|the screen is too bright",
           "helligkeit 50": "half brightness", "lautstaerke aus": "mute|turn the sound off|turn off the sound|mute the sound", "lautstaerke an": "unmute|turn the sound back on", "lautstaerke +15": "louder|turn up the volume|turn the volume up",
           "lautstaerke -15": "quieter|the music is too loud", "lautstaerke 30": "volume 30|set the volume to 30%", "bluetooth aus": "turn off bluetooth|bluetooth off", "bluetooth an": "turn on bluetooth|enable bluetooth",
           "nicht_stoeren an": "no more notifications|do not disturb|hide notifications|turn off notifications", "nicht_stoeren aus": "show notifications again|turn notifications back on", "bildschirm_sperren ": "lock the screen|lock my computer",
           "belege_zeigen ": "sort my invoices|receipts|file my paperwork", "speicherplatz_zeigen ": "is my disk full?|how much space is left|what is taking up my space", "virenpruefung_starten ": "check for viruses|scan my files|do I have a virus?",
           "sicherung_starten ": "make a backup|back up my files|can you make a backup?", "zustand_zeigen ": "is everything ok?|when was the last backup|are there updates?|how is my computer|is my computer safe",
           "hilfe_zeigen ": "help|what can you do?|What can I ask?|how does this work?", "netz_info ": "my wifi is slow", "einstellungen_oeffnen wlan": "change the wifi password|open wifi settings", "einstellungen_oeffnen bluetooth": "connect my headphones|bluetooth doesn't work",
           "maus_tempo -15": "the mouse is too fast", "schriftgroesse +10": "the text is too small", "sitzung neustart": "restart the computer|reboot", "sitzung ausschalten": "shut down|turn off my laptop", "einstellungen_oeffnen hintergrund": "change the wallpaper", "einstellungen_oeffnen drucker": "add a printer", "einstellungen_oeffnen datum": "change the time zone|open date and time settings", "einstellungen_oeffnen sprache": "change the language", "einstellungen_oeffnen konten": "add an online account", "einstellungen_oeffnen energie": "open power settings", "einstellungen_oeffnen fernzugriff": "set up remote desktop",
           "programm_oeffnen firefox": "open Firefox|i want to open Firefox|could you start Firefox for me|please start Firefox|can you open Firefox?", "programm_oeffnen settings": "open the settings", "programm_oeffnen browser": "open the browser",
           "dateien_suchen lease": "where is my lease|find my lease|where's the lease?|I can't find my lease", "dateien_suchen tax 2025": "show me the tax files from 2025",
           "erinnerung 20 Check the pasta": "remind me in 20 minutes to check the pasta|remind me to check the pasta in 20 minutes", "erinnerung 60 Call dad": "I have to call dad in an hour", "erinnerung 30": "wake me in half an hour",
           "erinnerung 10": "set a 10 minute timer|timer for 10 minutes", "erinnerung 90 Cake": "remind me about the cake in an hour and a half"},
    "es": {"energiemodus sparen": "ahorrar batería|ahorra energía|la batería dura poco|modo ahorro|el ventilador hace mucho ruido|queda un 10 %", "energiemodus leistung": "máximo rendimiento|máxima potencia|¿puedes hacer que el ordenador vaya más rápido?",
           "energiemodus ausgewogen": "modo equilibrado", "dunkles_design an": "ponlo oscuro|modo oscuro|tema oscuro por favor", "dunkles_design aus": "quita el modo oscuro|modo claro|ponlo claro",
           "helligkeit 40": "brillo 40%|brillo al 40|pon el brillo al 40 por ciento", "helligkeit +20": "sube el brillo|la pantalla está muy oscura|más brillo", "helligkeit -20": "baja el brillo|la pantalla brilla demasiado|menos brillo",
           "helligkeit 50": "brillo a la mitad", "helligkeit 100": "brillo al máximo", "lautstaerke aus": "silencio|quita el sonido|silencia el equipo|apaga el sonido", "lautstaerke an": "activa el sonido", "lautstaerke +15": "sube el volumen|más alto",
           "lautstaerke -15": "baja el volumen|la música está muy alta, baja el volumen", "lautstaerke 30": "volumen al 30|pon el volumen al 30%|pon el sonido al 30 %", "bluetooth aus": "apaga el bluetooth|desactiva bluetooth",
           "bluetooth an": "activa el bluetooth|enciende el bluetooth", "nicht_stoeren an": "no quiero más notificaciones|no molestar|silencia las notificaciones", "nicht_stoeren aus": "activa las notificaciones|muestra las notificaciones otra vez",
           "bildschirm_sperren ": "bloquea la pantalla|bloquear el equipo", "belege_zeigen ": "ordena mis facturas|papeles|archiva los recibos", "speicherplatz_zeigen ": "¿está lleno el disco?|cuánto espacio queda|¿qué ocupa tanto espacio?",
           "virenpruefung_starten ": "busca virus|analiza mis archivos|¿tengo un virus?", "sicherung_starten ": "haz una copia de seguridad|¿puedes hacer una copia de seguridad?|respalda mis datos",
           "zustand_zeigen ": "¿todo bien?|¿cuándo fue la última copia de seguridad?|¿hay actualizaciones?|¿cómo está el equipo?|¿qué tal está el equipo?", "hilfe_zeigen ": "ayuda|¿qué puedes hacer?|¿qué puedo preguntarte?|¿cómo funciona esto?",
           "netz_info ": "el wifi va lento", "einstellungen_oeffnen wlan": "cambiar la contraseña del wifi|abre los ajustes de wifi", "einstellungen_oeffnen bluetooth": "conectar los auriculares|el bluetooth no funciona", "maus_tempo -15": "el ratón va demasiado rápido", "sitzung neustart": "reinicia el ordenador|reiniciar", "sitzung ausschalten": "apaga el equipo",
           "schriftgroesse +10": "la letra es muy pequeña", "einstellungen_oeffnen hintergrund": "cambia el fondo de pantalla", "einstellungen_oeffnen drucker": "añadir una impresora", "einstellungen_oeffnen datum": "cambiar la zona horaria", "einstellungen_oeffnen sprache": "cambiar el idioma", "einstellungen_oeffnen konten": "añadir una cuenta en línea", "einstellungen_oeffnen energie": "abre los ajustes de energía", "einstellungen_oeffnen fernzugriff": "configurar el acceso remoto", "einstellungen_oeffnen benutzer": "cambiar mi contraseña",
           "programm_oeffnen firefox": "abre Firefox|quiero abrir Firefox|por favor abre Firefox|¿puedes abrir Firefox?", "programm_oeffnen configuracion": "abre la configuración|abre los ajustes", "programm_oeffnen navegador": "abre el navegador",
           "dateien_suchen alquiler": "¿dónde está el alquiler?|busca mi alquiler|no encuentro el alquiler", "dateien_suchen contrato alquiler": "¿dónde está el contrato de alquiler?", "dateien_suchen borrador": "dónde está el borrador",
           "erinnerung 20 Mirar la pasta": "recuérdame en 20 minutos mirar la pasta|recuérdame mirar la pasta en 20 minutos|avísame en 20 minutos para mirar la pasta", "erinnerung 60 Llamar a papá": "tengo que llamar a papá en una hora",
           "erinnerung 30": "despiértame en media hora", "erinnerung 10": "pon un temporizador de 10 minutos|temporizador de diez minutos"},
    "fr": {"energiemodus sparen": "économiser la batterie|économise l'énergie|la batterie ne tient pas longtemps|mode éco|le ventilateur fait trop de bruit|il reste 10 %", "energiemodus leistung": "performances maximales|pleine puissance|tu peux rendre l'ordinateur plus rapide ?",
           "energiemodus ausgewogen": "mode équilibré", "dunkles_design an": "mets en sombre|mode sombre|thème sombre s'il te plaît", "dunkles_design aus": "désactive le mode sombre|mode clair|mets en clair",
           "helligkeit 40": "luminosité 40 %|luminosité : 40|mets la luminosité à 40 %", "helligkeit +20": "augmente la luminosité|l'écran est trop sombre|plus de luminosité", "helligkeit -20": "baisse la luminosité|l'écran est trop lumineux|moins lumineux",
           "helligkeit 50": "luminosité à la moitié", "helligkeit 100": "luminosité au maximum", "lautstaerke aus": "coupe le son|muet|silence", "lautstaerke an": "remets le son|réactive le son", "lautstaerke +15": "monte le son|plus fort|augmente le volume",
           "lautstaerke -15": "baisse le son|moins fort|c'est trop fort", "lautstaerke 30": "volume 30|mets le son à 30 %", "bluetooth aus": "désactive le bluetooth|éteins le bluetooth", "bluetooth an": "active le bluetooth|allume le bluetooth",
           "nicht_stoeren an": "plus de notifications|ne pas déranger|masque les notifications", "nicht_stoeren aus": "réactive les notifications|affiche à nouveau les notifications", "bildschirm_sperren ": "verrouille l'écran|verrouiller l'ordinateur",
           "belege_zeigen ": "range mes factures|papiers|classe mes papiers", "speicherplatz_zeigen ": "le disque est plein ?|combien de place reste-t-il|qu'est-ce qui prend de la place ?", "virenpruefung_starten ": "cherche des virus|analyse mes fichiers|j'ai un virus ?",
           "sicherung_starten ": "fais une sauvegarde|sauvegarde mes fichiers|tu peux faire une sauvegarde ?", "zustand_zeigen ": "tout va bien ?|quand était la dernière sauvegarde ?|y a-t-il des mises à jour ?|comment va l'ordinateur ?|mon ordinateur est-il protégé ?",
           "hilfe_zeigen ": "aide|que peux-tu faire ?|qu'est-ce que je peux demander ?|comment ça marche ?", "netz_info ": "le wifi est lent", "einstellungen_oeffnen wlan": "changer le mot de passe du wifi|ouvre les paramètres du wifi",
           "einstellungen_oeffnen bluetooth": "connecter mon casque|le bluetooth ne marche pas", "maus_tempo -15": "la souris est trop rapide", "schriftgroesse +10": "le texte est trop petit", "sitzung neustart": "redémarre l'ordinateur|redémarrer", "sitzung ausschalten": "éteins le PC",
           "einstellungen_oeffnen hintergrund": "change le fond d'écran", "einstellungen_oeffnen drucker": "ajouter une imprimante|comment installer une imprimante", "einstellungen_oeffnen datum": "changer le fuseau horaire", "einstellungen_oeffnen sprache": "changer la langue", "einstellungen_oeffnen konten": "ajouter un compte en ligne", "einstellungen_oeffnen energie": "ouvre les paramètres d'énergie", "einstellungen_oeffnen fernzugriff": "configurer l'accès à distance", "einstellungen_oeffnen benutzer": "changer mon mot de passe", "programm_oeffnen firefox": "ouvre Firefox|je voudrais ouvrir Firefox|lance Firefox s'il te plaît|peux-tu ouvrir Firefox ?",
           "programm_oeffnen parametres": "ouvre les paramètres|ouvre les réglages", "programm_oeffnen navigateur": "ouvre le navigateur", "dateien_suchen bail": "où est le bail ?|trouve mon bail|je ne trouve pas mon bail|où est-ce que j'ai mis le bail",
           "dateien_suchen contrat location": "où est le contrat de location ?", "erinnerung 20 Regarder les pâtes": "rappelle-moi dans 20 minutes de regarder les pâtes|rappelle-moi de regarder les pâtes dans 20 minutes",
           "erinnerung 60 Appeler papa": "je dois appeler papa dans une heure", "erinnerung 30": "réveille-moi dans une demi-heure", "erinnerung 10": "mets un minuteur de 10 minutes|minuteur de dix minutes", "erinnerung 90 Le gâteau": "rappelle-moi dans 1h30 le gâteau"},
}
HINTERGRUND = {     # Farbe, „ohne_bild“ oder „altes_bild“ (wieder zeigen)
    "de": {"dunkelgrau": "stelle für mich die Farbe Dunkelgrau als Hintergrund ein.Ich möchte kein Bild als Hintergrund haben|ich will eine dunkel gaue Farbe als Hintergrund und kein Bild mehr|dunkler Hintergrund|mach den Hintergrund dunkel"
                         "|stelle den hintergund auf dunkelgau|setz die Hintergrundfarbe bitte auf ein ganz dunkles Grau|ich will einen grauen Hintergrund, aber richtig dunkel|Desktop anthrazit|ich habe genug von diesem Hintergrundbild, mach es weg und gib mir was Dunkles",
           "schwarz": "Hintergrund schwarz|schwarzer Hintergrund bitte|kann ich den Hintergrund schwarz machen?|ich möchte, dass der Hintergrund schwarz ist|ersetze das Hintergrundbild durch Schwarz|keinen blauen Hintergrund mehr, sondern schwarz",
           "grau": "kannst du den Hintergrund grau machen?|mein Hintergrund ist so bunt, mach ihn bitte grau|statt dem Bild einfach eine graue Farbe als Hintergrund", "hellgruen": "ich hätte gern einen hellgrünen Hintergrund", "#1e1e1e": "stell den Hintergrund auf #1e1e1e", "petrol": "stell den Hintergrund auf Petrol",
           "ohne_bild": "kein Hintergrundbild mehr|mach das Hintergrundbild weg|entferne das Hintergrundbild|Hintergrundbild löschen|einfarbiger Hintergrund", "altes_bild": "altes Hintergrundbild|Hintergrundbild wieder an|der Hintergrund soll wieder so sein wie vorher"},
    "en": {"dunkelgrau": "set my background to dark grey, I don't want a picture|remove the wallpaper, I want plain dark gray|dark background|I want the background to be charcoal", "schwarz": "black wallpaper|can you turn the background black?|use a solid black background",
           "lila": "set backgroud to purpel", "gruen": "instead of blue make the background green", "ohne_bild": "no wallpaper please|remove the background image|plain background", "altes_bild": "old wallpaper|bring back my old wallpaper|put my background picture back"},
    "es": {"dunkelgrau": "pon el fondo gris oscuro, no quiero ninguna imagen|fondo oscuro|haz que el fondo sea gris oscuro", "schwarz": "fondo de pantalla negro|¿puedes poner el fondo negro?", "grau": "no quiero el fondo azul sino gris|¿me pones un fondo liso en gris?",
           "hellblau": "quiero un fondo azul claro", "ohne_bild": "quita el fondo de pantalla|no quiero imagen de fondo", "altes_bild": "fondo anterior|ponme otra vez la imagen de fondo"},
    "fr": {"dunkelgrau": "mets le fond en gris foncé, je ne veux pas d'image|fond sombre|je veux un bureau gris foncé sans photo", "schwarz": "fond d'écran noir|peux-tu mettre le fond en noir ?|enlève le papier peint et mets du noir", "grau": "pas bleu mais gris pour le fond",
           "dunkelblau": "remplace l'image de fond par du bleu foncé", "ohne_bild": "supprime le fond d'écran|je ne veux plus d'image de fond", "altes_bild": "ancien fond d'écran|remets l'image de fond"},
}
KEIN_HINTERGRUND = {        # Hier stellt Wichtel nichts um: Klagen, Fragen, Bilder, zwei Farben, und wo er Nein sagen muss
    "de": """warum ist mein Hintergrund schwarz?|Ich kann die grauen Ränder und Knöpfe kaum vom Hintergrund unterscheiden|mein Hintergrund ist plötzlich schwarz|das Dokument hat einen gelben Hintergrund|Hintergrund ändern|stell das Foto vom roten Auto als Hintergrund ein|Hintergrund blau oder grün
             Hintergrund mit Farbverlauf von blau nach rot|ich mag grau nicht als Hintergrund|lösche alle Fotos vom Desktop|entferne das Hintergrundbild und lösche meine Dateien|dunkler Modus|Programme im Hintergrund beenden|lege das Dokument wieder auf den Desktop""",
    "en": "why is my background black?|I can hardly tell the grey buttons from the background|my desktop went black|change the wallpaper|set the photo of the red car as background|delete all photos on the desktop|remove the wallpaper and delete my files|dark mode|close programs in the background",
    "es": "¿por qué está negro el fondo?|Apenas distingo los botones grises del fondo|el fondo se ha puesto negro|cambia el fondo de pantalla|pon la foto del coche rojo como fondo|borra todas las fotos del escritorio|quita el fondo de pantalla y borra mis archivos|modo oscuro",
    "fr": "pourquoi mon fond est noir ?|J'ai du mal à distinguer les boutons gris du fond|le fond est devenu noir|change le fond d'écran|mets la photo de la voiture rouge en fond d'écran|supprime toutes les photos du bureau|supprime le fond d'écran et efface mes fichiers|mode sombre",
}
UHR = {     # die Uhrzeit, die gemeint ist
    "de": {"erinner mich morgen um 8 Uhr an den Müll": ("8:00", "Den Müll"), "weck mich um 6:30": ("6:30", ""), "erinner mich morgen um halb 9 an Oma": ("8:30", "Oma"), "erinner mich um 15 Uhr 20 ans Paket": ("15:20", "Paket")},
    "en": {"remind me tomorrow at 8 to take out the bins": ("8:00", "Take out the bins"), "wake me at 6:30": ("6:30", ""), "remind me at 3.30 pm to call Anna": ("15:30", "Call Anna"), "remind me at 5pm about the parcel": ("17:00", "Parcel"),
           "remind me at half past 8 in the evening to water the plants": ("20:30", "Water the plants")},
    "es": {"recuérdame mañana a las 8 sacar la basura": ("8:00", "Sacar la basura"), "despiértame a las 6:30": ("6:30", ""), "recuérdame a las 3 y media de la tarde llamar a Ana": ("15:30", "Llamar a Ana"),
           "recuérdame a las 9 de la mañana el paquete": ("9:00", "El paquete"), "recuérdame mañana por la tarde a las 5 regar": ("5:00", "Regar")},
    "fr": {"rappelle-moi demain à 8h de sortir les poubelles": ("8:00", "Sortir les poubelles"), "réveille-moi à 6h30": ("6:30", ""), "rappelle-moi à 15 h 30 d'appeler Anna": ("15:30", "Appeler Anna"),
           "rappelle-moi à 8 heures du soir d'arroser les plantes": ("20:00", "Arroser les plantes"), "rappelle-moi à 15:20 pour le colis": ("15:20", "Le colis")},
}


def saetze_aus(datei):
    """[(erwartet, Satz)], erwartet ist „aktion wert“ oder „-“"""
    return [z.split(": ", 1) for z in (WUENSCHE / datei).read_text().splitlines() if z and z[0] != "#"]


def verstanden(s):
    e = h.regel(s)
    return "-" if not e or e[0] == "nein" else f"{e[0]} {e[1]}".strip()


def katalog(k):
    """Versteht Wichtel die Sätze zum Katalog? Und hat jede Aktion in dieser Sprache Wörter und ein Beispiel?"""
    fehlt = {b for m, mit, ohne in h.wortschatz().gruppen.values() for g in (*m, *mit, ohne) for b in g} - h.R.BEGRIFFE.keys() - {"programm_genannt", "weg", "stoert"}
    fehler, genannt = [f"{k}: Diese Begriffe aus dem Katalog fehlen in regeln_{k}.py: {' '.join(sorted(fehlt))}"] * bool(fehlt), set()
    for soll, s in saetze_aus(f"wuensche_{k}.txt"):
        genannt.add(soll.split()[0])
        if (ist := verstanden(s)) != soll.strip():
            fehler.append(f"{k}: „{s}“ soll „{soll.strip()}“ ergeben, ist aber „{ist}“")
    if ohne := [n for n, a in h.K.KATALOG.items() if a.begriffe and n not in genannt]:
        fehler.append(f"{k}: Zu diesen Aktionen fehlt ein Beispiel: {' '.join(ohne)}")
    if k == "de":           # was die KI sagen soll, müssen die Regeln auch verstehen
        fehler += [f"Klartext für die KI, den die Regeln nicht verstehen: „{s}“" for s in re.split(r"[|\n]", h.K.KLARTEXT.replace("PROGRAMM", "Firefox")) if (h.regel(s) or ("nein",))[0] == "nein"]
    h.sprache.KENNUNG, vorher = k, h.sprache.KENNUNG        # wie eine Aktion heißt, genügt immer
    fehler += [f"{k}: „{a.satz(w)}“ soll „{nr} {w}“ ergeben, ist aber {h.regel(a.satz(w))}" for nr, a in h.K.KATALOG.items() for w in a.werte or () if h.regel(a.satz(w)) != (nr, w)]
    h.sprache.KENNUNG = vorher
    alle = saetze_aus(f"kontrolle_{k}.txt")
    if (gut := sum(verstanden(s) == soll.strip() for soll, s in alle)) < 0.9 * len(alle):
        fehler.append(f"{k}: Von {len(alle)} Kontrollsätzen stimmen nur {gut}")
    return fehler


def beispiele(k):
    """Was README und Hilfe unter „Frag Wichtel“ als Beispiel nennt, muss er auch ohne KI verstehen"""
    text = (DATEIEN.parent / f"hilfe/{k}.md").read_text()
    text = text[(a := text.index("<!-- gespraech -->")):text.index("\n### ", a)]
    liesmich = (DATEIEN.parent / f"README{'' if k == 'en' else '.' + k}.md").read_text().split("frag-wichtel.gif")[1].split("\n## ")[0]
    saetze = [s for z in (text + liesmich).splitlines() if z.startswith(("- **", "| ")) for s in re.findall(r"[„“«]\s?(.+?)\s?[“”»]", z.split("|")[1] if z[0] == "|" else z)]
    return [f"{k}: Beispiel aus README oder Hilfe nicht verstanden: „{s}“" for s in saetze if (h.regel(s) or ("nein",))[0] == "nein"] + [f"{k}: kaum Beispiele in der Hilfe"] * (len(saetze) < 20)


def pruefen():
    fehler = []
    for k in ("de", "en", "es", "fr"):
        h.R = h.Sprachwahl(k)
        fehler += katalog(k) + beispiele(k)
        for s in (x.strip() for z in NEIN[k].splitlines() for x in z.split("|")):
            if (e := h.regel(s) or ("",))[0] != "nein":
                fehler.append(f"{k}: „{s}“ muss Nein ergeben, ist aber {e}")
        for soll, saetze in JA[k].items():
            for s in saetze.split("|"):
                aktion, _leer, wert = soll.partition(" ")
                e = h.regel(s) or ("", "")
                if (e[0], e[1].strip()) != (aktion, wert.strip()):
                    fehler.append(f"{k}: „{s}“ soll {(aktion, wert)} ergeben, ist aber {e}")
                elif h.AKTIONEN[aktion].gueltig(e[1]) is None:
                    fehler.append(f"{k}: „{s}“ ergibt einen ungültigen Wert: {e}")
        for soll, saetze in HINTERGRUND[k].items():
            fehler += [f"{k}: „{s}“ soll den Hintergrund auf {soll} stellen, ist aber {h.regel(s)}" for s in saetze.split("|") if h.regel(s) != ("hintergrund", soll)]
        fehler += [f"{k}: „{s}“ darf den Hintergrund nicht umstellen" for z in KEIN_HINTERGRUND[k].splitlines() for s in z.strip().split("|") if (h.regel(s) or ("",))[0] == "hintergrund"]
        fehler += [f"{k}: Farbe ohne Namen oder Code: {t + f}" for t in h.TOENE for f in h.FARBEN if not h.farbname(t + f) or not re.fullmatch("#[0-9a-f]{6}", h.farbcode(t + f))]
        for s, (uhr, text) in UHR[k].items():
            e = h.regel(s) or ("", "")
            minuten, _leer, rest = e[1].partition(" ")
            zeit = dt.datetime.now().replace(second=0) + dt.timedelta(minutes=int(minuten)) if e[0] == "erinnerung" else None
            soll = dt.datetime.strptime(uhr, "%H:%M")
            if not zeit or min(abs((zeit.hour * 60 + zeit.minute - soll.hour * 60 - soll.minute) % 720), 720 - (zeit.hour * 60 + zeit.minute - soll.hour * 60 - soll.minute) % 720) > 1 or rest != text:
                fehler.append(f"{k}: „{s}“ soll {uhr} „{text}“ ergeben, ist aber {e}, also {zeit and zeit.time()}")
        # Was in der Hilfe und auf der Startseite als Beispiel steht, muss auch ohne KI klappen
        hilfe = (DATEIEN.parent / f"hilfe/{k}.md").read_text().split("<!-- gespraech -->")[1].split("###")[0]
        tabelle = "\n".join(z.split("|")[1] for z in (DATEIEN.parent / f"README{'' if k == 'en' else '.' + k}.md").read_text().splitlines() if z.startswith("| "))
        for s in re.findall(r"[„“«]\s?([^“”»]+?)\s?[“”»]", hilfe[hilfe.index("- **"):] + tabelle):
            if (h.regel(s) or ("nein",))[0] == "nein":
                fehler.append(f"{k}: Beispiel aus Hilfe oder README klappt nicht: „{s}“")
    fehler += [f"Antwort der KI darf nicht gelten: {z}" for z in ("rm -rf /", "energiemodus kaputt", "helligkeit 40; reboot", "bluetooth", "geht_nicht") if h.zeile_lesen(z)]
    return fehler + ehrlich()


def ehrlich():
    """Erledigt darf nur heißen, was wirklich umgestellt ist. Geprüft an einem Rechner, der sich merkt, was gesetzt wurde, oder eben nicht."""
    K, fehler, echt = h.K, [], (h.K.wert_von, h.K.stellen, h.K.zuruecksetzen, h.K.merken, h.schreiben)
    for taub in (False, True):
        werte = {"picture-options": "zoom", "picture-uri": "file:///gibt/es/nicht.png", "picture-uri-dark": "", "primary-color": "#000000", "color-shading-type": "vertical"}

        def stellen(_schema, name, wert, _pfad=None):
            if taub:
                raise K.Geht_nicht("bleibt, wie es ist")
            werte[name] = wert
        K.wert_von, K.stellen = lambda _schema, name, _pfad=None: werte.get(name), stellen
        K.zuruecksetzen, K.merken, h.schreiben = lambda _schema, name: werte.update({name: "file:///von/ubuntu.png"}), lambda *_x: "", lambda *_x: None
        e = h.tun("hintergrund", "dunkelgrau")
        if taub != ("fehler" in e):
            fehler.append(f"Meldung zum Hintergrund stimmt nicht, wenn sich {'nichts' if taub else 'alles'} umstellen lässt: {e}")
        if not taub:
            fehler += [f"Hintergrund: {k} ist {werte[k]}" for k, v in {"picture-options": "none", "primary-color": "#333333", "color-shading-type": "solid", "picture-uri": "file:///gibt/es/nicht.png"}.items() if werte[k] != v]
            e = h.tun("hintergrund", "altes_bild")
            fehler += [f"Hintergrundbild kommt nicht zurück: {e}, {werte}"] * ("fehler" in e or werte["picture-options"] == "none" or werte["picture-uri"] != "file:///von/ubuntu.png")
    # Im Gespräch gelten zuerst die Regeln, und einen fremden Farbnamen übersetzt die KI in einen Farbcode
    h.R, h.KENNUNG, wecken, fragen, h.ki_wecken = h.Sprachwahl("de"), "de", h.ki_wecken, h.ki_fragen, lambda: None
    for satz, antworten, soll in (("Mach das Hintergrundbild weg.", ["hintergrund altes_bild"], "#"), ("Hinter den Fenstern bitte Koralle", ["hintergrund koralle", "#FF7F50"], "#ff7f50"),
                                  ("Hinter den Fenstern bitte Bernstein", ["hintergrund <Farbe>", "#FFBF00"], "#ffbf00"), ("hinter den Fenstern hätte ich es gern marineblau", ["hintergrund dunkelgrau"], "#14294d"),
                                  ("such mir was Neues für hinter die Fenster aus", ["hintergrund neues_bild"], "seite"),
                                  ("hinter den Fenstern alles schwarz, kein Foto", ["hintergrund ohne_bild"], "#000000"), ("Hinter den Fenstern bitte Quatsch", ["hintergrund quatsch", "Das weiß ich nicht."], None), ("Lösch bitte alle meine Dateien", ["hintergrund schwarz"], None)):
        h.ki_fragen = lambda frage, *_x, a=iter(antworten), **_m: {h.AUSWAHL: h.KI_NEIN, h.SATZ: frage[-1]["content"]}.get(frage[0]["content"]) or next(a)       # aus dem Katalog passt hier nichts
        e = (h.auftrag(satz) or [None])[0]
        ist = e and (h.farbe_zeigen(*e) if e[0] == "hintergrund" else "seite")
        if (ist or None) != soll and not (soll == "#" and ist):
            fehler.append(f"Auftrag im Gespräch: „{satz}“ ergibt {e}")
    h.ki_fragen = lambda *_x, **_m: h.KI_NEIN
    for satz, soll in (("Mit welchem Befehl zeige ich in Ubuntu den freien Speicherplatz an?", []), ("Was braucht so viel Platz?", [("speicherplatz_zeigen", "")])):
        if h.auftrag(satz) != soll:
            fehler.append(f"Auftrag im Gespräch: „{satz}“ ergibt {h.auftrag(satz)}")
    h.ki_wecken, h.ki_fragen = wecken, fragen
    K.wert_von, K.stellen, K.zuruecksetzen, K.merken, h.schreiben = echt
    return fehler


if __name__ == "__main__":
    if len(sys.argv) == 3:
        h.R = h.Sprachwahl(sys.argv[1])
        print(h.regel(sys.argv[2]))
    else:
        fehler = pruefen()
        print(*("      " + f for f in fehler), sep="\n", end="\n" * bool(fehler))
        sys.exit(bool(fehler))
