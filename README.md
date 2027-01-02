<p align="center"><img src="bilder/en/wichtel.png" width="960" alt="Two windows of Wichtel: the apps sorted by topic, and next to them the overview in a narrow window in the dark style"></p>

<p align="center"><b>English</b> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a></p>

# Wichtel

**The good spirit for your Ubuntu computer.** He installs updates, protects, makes backups and helps when you need something. You set him up once and then forget about him. A Wichtel (say “VIKH-tel”) is a small, helpful house gnome in German tales.

- **Up to date:** Ubuntu and your apps in their latest version, without a click
- **Protected:** firewall, virus scan, eight daily checks and a guard that tells you when something secretly settles in
- **Backed up:** your folders on an external disk or encrypted in Google Drive, with older versions
- **Helpful:** press Super + W and write in plain words what you want
- **Tidy:** a workshop that sorts and names your files, by suggestion and at the push of a button

No account, no statistics, no terminal skills needed. Open source and free for everyone. Speaks English, German, Spanish and French.

## Install

You need Ubuntu 24.04 or newer. Open a terminal (Ctrl + Alt + T), paste this line and press Enter:

```bash
bash <(wget -qO- https://raw.githubusercontent.com/FlorianBottermann-Noga/Wichtel/main/installieren.sh)
```

The terminal asks for your password once. Then a window opens. There you read the [terms of use](hilfe/bedingungen.en.md) and the [license](hilfe/lizenz.md), agree to them and choose what Wichtel should do. Without your consent it goes no further. Nothing is changed until you click “Save and start”. The same window shows what is happening. Keep the terminal open until it is done. The first time can take more than an hour, because Ubuntu also downloads and installs its own updates. You can keep working and leave the window in the background.

You want to know beforehand what happens? Read [What Wichtel changes in Ubuntu](hilfe/en.md#what-wichtel-changes-in-ubuntu). All the code is open here.

**Update:** Wichtel tells you when there is a new version. One click is enough. The same command from above works, too.

**Remove:** Click “Remove Wichtel” at the very bottom of the help. After that the settings of Ubuntu apply again.

## Ask Wichtel

![Ask Wichtel: type, and he asks before every change](bilder/en/frag-wichtel.gif)

| You write | Wichtel does |
|---|---|
| “the drives on the left bother me” | hides them in the dock |
| “the mouse is too fast”, “move the dock to the bottom”, “bigger text” | sets it |
| “save battery” | switches to saving energy |
| “make it dark”, “brightness 40%”, “dark grey background” | makes it so |
| “why is my computer slow” | shows what keeps it busy |
| “where is my lease” | finds the file |
| “remind me in 20 minutes to check the pasta” | tells you in time |
| “make a backup”, “check for viruses” | gets going |
| “is everything ok?” | shows how the computer is doing |

He knows almost 200 settings and facts of Ubuntu. You do not have to know their names, just say what bothers you. If something is not clear, you get several suggestions. If he does not know, he shows you the matching page in the guide of Ubuntu.

He asks before anything changes, and afterwards one click on “Undo” takes it back. He cannot delete, install, pay, send messages or turn off the protection this way.

If you prefer to browse, everything is under “Settings”, sorted by topic and with a search field.

![Settings: the topics of Ubuntu on the left, the switches for the dock on the right](bilder/en/einstellungen.png)

## Local AI assistant, if you like

With one tick you add Gemma 4, a language model that runs entirely on your computer. You get an assistant that works the way you expect: your chats on the left, the conversation on the right. It writes texts, explains, translates and reads PDF, Word files and photos. It looks up facts on Wikipedia if you allow it, and names the source. Calculating and counting days Wichtel does himself. Your chats stay on the computer.

![The local AI assistant: the chats on the left, on the right a fact with its source, a question about days and a short letter](bilder/en/assistenz.png)

It tells you plainly what it can and cannot do: it is small, its knowledge ends at the beginning of 2025, and it never does anything by itself. If you ask it to change something on the computer, it suggests it, and only your click carries it out.

### The AI sits in a cage

A letter or a web page can try to trick an AI. That is why, with Wichtel, the program decides and not the AI.

- **Cage:** Ubuntu blocks the internet for the language model, and without a key it answers nobody. PDF, Word and photos are opened by a sealed-off program that sees only this one of your files.
- **Guard rails:** Hidden instructions are taken out before the AI reads them. Every answer, every link and every search term is checked. Your “Yes” counts once and for ten minutes.
- **See for yourself:** The window shows whether the cage is in place and what was stopped. With one click Wichtel attacks his own AI and shows you the result.

No filter catches everything. What works and what does not is in the [help](hilfe/en.md#how-the-ai-is-secured).

### Workshop

The workshop brings order to your files: sort paperwork, name files, tidy the inbox, file photos by year, find duplicates. `scan_0042.pdf` turns into the suggestion `2026-03-14 Sample City Power Invoice 84.81 EUR.pdf` in the right folder. Nothing is moved until you agree, nothing is ever deleted, and every step can be undone.

![Suggestions of the workshop, with ticks to confirm](bilder/en/werkstatt.png)

A second tick adds OpenCode, an open-source coding assistant with its own window. It only uses this model, so your code stays on the computer. That is good enough for small tasks.
## What else is in it

- **Apps with one tick**, to install and to delete without leftovers, sorted by topic and with a link to the official page:
  - AI: Claude, ChatGPT, Google Gemini, Meta Muse, [Alias](https://github.com/FlorianBottermann-Noga/Alias), local AI, OpenCode
  - Office and writing: LibreOffice, OpenOffice, [Publisher](https://github.com/FlorianBottermann-Noga/Publisher)
  - Internet and messages: Firefox, Google Chrome, Thunderbird, Signal, WhatsApp Web
  - File sharing: Google Drive, Nextcloud, LocalSend
  - Pictures, sound and video: GIMP, Inkscape, VLC
  - Coding: GitHub, Visual Studio Code
  - Security: KeePassXC, virus scanner
- **Three energy modes:** full power, balanced, save energy
- **Word files** open as PDF with a double-click
- **Battery care:** charges only up to 80% if the laptop can do it
- **Lean:** Wichtel only works when there is something to do. No virus guard that runs all the time and slows things down

Everything is explained in the [help](hilfe/en.md), briefly and in plain words.

## Can I trust him?

- **Open:** You can read every line. They are scripts in Bash and Python, nothing is prebuilt or hidden. The comments in the code are in German.
- **Only verified sources:** Programs come from Ubuntu or directly from the makers, with a verified key or a verified signature. Only Alias comes with a verified checksum from GitHub instead, and is therefore never updated by itself.
- **Few rights:** Everything important needs your password. The window may only start a single admin command, and that one only knows fixed words.
- **No data:** Wichtel has no server of his own. What he connects to is listed under [Your data](hilfe/en.md#your-data).
- **Reversible:** When you remove him, he takes back his changes.

Found a security hole? Please report it like this: [SECURITY.md](SECURITY.md)

## Good to know

- **Tested** with Ubuntu 24.04 and 26.04 on the normal GNOME desktop. The local AI and OpenCode have only been tested on 24.04 so far, ChatGPT, Alias and Signal only without logging in, the new apps of version 1.7 only on 24.04. Kubuntu and other flavours are planned for, but not checked yet.
- **Languages:** Commands and settings files keep their German names. The English, Spanish and French texts have not been checked by native speakers yet. Corrections are very welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).
- **Your own backup:** No program replaces a copy of your most important files in a second place.

## Contribute

[Bugs and ideas](https://github.com/FlorianBottermann-Noga/Wichtel/issues) are welcome, so is code. Prefer to write in private? The envelope at the top left in Wichtel opens the contact form. How it works is in [CONTRIBUTING.md](CONTRIBUTING.md). What has changed is in [CHANGELOG.md](CHANGELOG.md).

## License

Wichtel is **open source** under the [GNU General Public License, version 3](LICENSE). Anyone may use, change and share him for free, privately and at work. Whoever passes him on does so under the GPL 3 and with the source code. This also applies to all earlier versions in this repository. Explained in plain words in [hilfe/lizenz.md](hilfe/lizenz.md). Third-party software and trademarks are listed in [hilfe/dritte.en.md](hilfe/dritte.en.md).

Wichtel is an independent project and does not belong to Canonical, Anthropic, OpenAI, Google or Meta. He was made with the help of Claude (Anthropic).

## Private project

Wichtel is a purely private project by Florian Bottermann-Noga. It was created outside his working hours, using private resources only, and has nothing to do with his professional work in public administration.

## Disclaimer

Florian Bottermann-Noga has developed, tested and optimised Wichtel to the best of his knowledge and belief, also with the help of artificial intelligence. The code may still contain errors. **You use Wichtel at your own risk.** Back up your data regularly and check important results yourself.

Wichtel is provided free of charge and without warranty. Liability for damage arising from its use is excluded as far as the law allows, for example for damage caused by errors in the code, data loss, outages or wrong results.

Liability is not excluded for intent and gross negligence, for injury to life, body or health, for defects that were fraudulently concealed, or under the German Product Liability Act and other mandatory law. If the language versions differ, the German one applies.

## Contact

Florian Bottermann-Noga<br>
Im Hufschmied 8<br>
45894 Gelsenkirchen<br>
North Rhine-Westphalia, Germany

E-mail: [mail@bottermann-noga.com](mailto:mail@bottermann-noga.com)<br>
Website: [bottermann-noga.com](https://bottermann-noga.com)
