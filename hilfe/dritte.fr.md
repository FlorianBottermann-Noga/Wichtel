# Logiciels tiers et droits

Wichtel n’apporte presque que son propre code. Tout le reste, il le télécharge sur ton ordinateur directement chez l’éditeur ou dans les sources d’Ubuntu. Ces programmes n’appartiennent pas à Wichtel et gardent leurs propres licences. Après l’installation, les textes exacts se trouvent sous `/usr/share/doc`.

## Des sources d’Ubuntu

- **Python** (PSF License), **PyGObject, GTK et libadwaita** (LGPL 2.1 ou ultérieure) : dessinent la fenêtre
- **unattended-upgrades** (GPL 2 ou ultérieure) : installe les mises à jour
- **ufw** (GPL 3) : pare-feu
- **ClamAV** (GPL 2) : antivirus
- **Déjà Dup** (GPL 3 ou ultérieure), **PyDrive2** (Apache 2.0), **rclone** (MIT), **restic** (BSD 2) et **rsync** (GPL 3 ou ultérieure) : sauvegarde
- **LibreOffice** (MPL 2.0) : convertit les documents en PDF, si tu veux aussi comme programme complet
- **Nextcloud** (GPL 2 ou ultérieure) et **KeePassXC** (GPL 2 ou 3), seulement si tu les choisis
- **Evince, Papers ou Okular** (GPL 2 ou ultérieure) : affichent les fichiers PDF
- **Poppler** (GPL 2 ou 3) : lit le texte des fichiers PDF
- **Pillow** (HPND) : lit et réduit les photos pour l’IA locale
- **Guide de GNOME et d’Ubuntu** (`gnome-user-docs`, CC BY-SA 3.0) : « Demande à Wichtel » y cherche et te montre la page. Wichtel lui-même n’en contient rien
- **Liberation, Carlito et Caladea :** polices libres
- **power-profiles-daemon** (GPL 3), **fwupd** (LGPL 2.1 ou ultérieure), **zram-generator** (MIT) et **curl** (curl License) : énergie, micrologiciel, mémoire, téléchargements

## Directement chez l’éditeur, seulement si tu le choisis

- **Claude Desktop** d’Anthropic, les conditions d’Anthropic s’appliquent
- **ChatGPT** d’OpenAI, les conditions d’OpenAI s’appliquent. La clé publique avec laquelle Ubuntu vérifie les paquets est fournie avec Wichtel
- **Alias** et **Publisher** (tous deux GPL 3) du même développeur, chacun avec sa propre liste de composants tiers
- **OpenOffice** de l’Apache Software Foundation (Apache 2.0)
- **Signal** (AGPL 3), les conditions de Signal s’appliquent
- **Firefox** et **Thunderbird** de Mozilla (tous deux MPL 2.0) en snap, en général déjà présents dans Ubuntu
- **GIMP** (GPL 3 ou ultérieure), **Inkscape** (GPL 3), **VLC** (GPL 2 ou ultérieure) et **LocalSend** (Apache 2.0) en snap
- **Visual Studio Code** de Microsoft en snap, les conditions de Microsoft s’appliquent
- **Google Chrome** de Google, les conditions de Google s’appliquent
- **Gemma 4** de Google (Apache 2.0) dans le snap « gemma4 » d’Ubuntu
- **OpenCode** d’Anomaly (MIT) dans le snap « opencode » d’Ubuntu
- **Meta Muse, Google Gemini, GitHub, Google Drive et WhatsApp Web :** Wichtel ouvre seulement les pages des fournisseurs, leurs conditions s’appliquent. Il télécharge leurs icônes de là à l’installation, elles ne sont pas dans ce dépôt.
- **Wikipédia :** Si tu autorises l’IA locale à chercher, elle y lit des articles. Les textes sont sous CC BY-SA 4.0 et l’article est indiqué par un lien sous chaque réponse.

## Dans le dépôt, mais sous une autre licence

- **Barre en bas** (`dateien/leiste-unten`) : code propre, comme extension de GNOME Shell sous GPL 2 ou ultérieure

Les icônes de Wichtel sont dessinées pour lui. L’outil **picosvg** (Apache 2.0) aide au dessin, il n’est pas fourni.

## Noms et marques

Wichtel est un projet indépendant. Il n’appartient pas à Canonical, Anthropic, OpenAI, Google, Meta, Mozilla, Microsoft, GitHub, Apache ou à une autre entreprise citée, et aucune d’elles ne le soutient ou ne l’a vérifié. Ubuntu, Claude, ChatGPT, Firefox, Chrome, Gemini, Gemma, GitHub, Google Drive, OpenCode, Muse, WhatsApp, LibreOffice, OpenOffice, Thunderbird, Signal, Nextcloud, LocalSend, GIMP, Inkscape, VLC, Visual Studio Code, KeePassXC et tous les autres noms appartiennent à leurs propriétaires et ne servent ici qu’à nommer les programmes.

Wichtel a été créé avec l’aide de Claude (Anthropic).
