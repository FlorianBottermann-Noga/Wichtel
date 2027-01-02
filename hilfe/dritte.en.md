# Third-party software and rights

Wichtel brings almost only his own code. He gets everything else on your computer directly from the makers or from the sources of Ubuntu. These programs do not belong to Wichtel and keep their own licenses. After installing, the exact texts are in `/usr/share/doc`.

## From the sources of Ubuntu

- **Python** (PSF License), **PyGObject, GTK and libadwaita** (LGPL 2.1 or later): draw the window
- **unattended-upgrades** (GPL 2 or later): installs updates
- **ufw** (GPL 3): firewall
- **ClamAV** (GPL 2): virus scanner
- **Déjà Dup** (GPL 3 or later), **PyDrive2** (Apache 2.0), **rclone** (MIT), **restic** (BSD 2) and **rsync** (GPL 3 or later): backup
- **LibreOffice** (MPL 2.0): converts documents to PDF, if you like also as the full app
- **Nextcloud** (GPL 2 or later) and **KeePassXC** (GPL 2 or 3), only if you choose them
- **Evince, Papers or Okular** (GPL 2 or later): show PDF files
- **Poppler** (GPL 2 or 3): reads text from PDF files
- **Pillow** (HPND): reads and shrinks photos for the local AI
- **Guide of GNOME and Ubuntu** (`gnome-user-docs`, CC BY-SA 3.0): “Ask Wichtel” searches it and shows you the page. Wichtel himself contains nothing from it
- **Liberation, Carlito and Caladea:** free fonts
- **power-profiles-daemon** (GPL 3), **fwupd** (LGPL 2.1 or later), **zram-generator** (MIT) and **curl** (curl License): energy, firmware, memory, downloads

## Directly from the makers, only if you choose it

- **Claude Desktop** by Anthropic, the terms of Anthropic apply
- **ChatGPT** by OpenAI, the terms of OpenAI apply. The public key that Ubuntu uses to verify the packages is included in Wichtel
- **Alias** and **Publisher** (both GPL 3) by the same developer, each with its own list of third-party parts
- **OpenOffice** by the Apache Software Foundation (Apache 2.0)
- **Signal** (AGPL 3), the terms of Signal apply
- **Firefox** and **Thunderbird** by Mozilla (both MPL 2.0) as snaps, usually already part of Ubuntu
- **GIMP** (GPL 3 or later), **Inkscape** (GPL 3), **VLC** (GPL 2 or later) and **LocalSend** (Apache 2.0) as snaps
- **Visual Studio Code** by Microsoft as a snap, the terms of Microsoft apply
- **Google Chrome** by Google, the terms of Google apply
- **Gemma 4** by Google (Apache 2.0) in the snap “gemma4” from Ubuntu
- **OpenCode** by Anomaly (MIT) in the snap “opencode” from Ubuntu
- **Meta Muse, Google Gemini, GitHub, Google Drive and WhatsApp Web:** Wichtel only opens the pages of the providers, their terms apply. He loads their icons from there during setup, they are not in this repository.
- **Wikipedia:** If you allow the local AI to look things up, it reads articles there. The texts are licensed under CC BY-SA 4.0, and the article is linked below every answer.

## In the repository, but under another license

- **Panel at the bottom** (`dateien/leiste-unten`): own code, as an extension of GNOME Shell under GPL 2 or later

The icons of Wichtel are drawn by hand. The tool **picosvg** (Apache 2.0) helps with drawing, it is not included.

## Names and trademarks

Wichtel is an independent project. It does not belong to Canonical, Anthropic, OpenAI, Google, Meta, Mozilla, Microsoft, GitHub, Apache or any other company named here and is not supported or reviewed by any of them. Ubuntu, Claude, ChatGPT, Firefox, Chrome, Gemini, Gemma, GitHub, Google Drive, OpenCode, Muse, WhatsApp, LibreOffice, OpenOffice, Thunderbird, Signal, Nextcloud, LocalSend, GIMP, Inkscape, VLC, Visual Studio Code, KeePassXC and all other names belong to their owners and are used here only to name the programs.

Wichtel was made with the help of Claude (Anthropic).
