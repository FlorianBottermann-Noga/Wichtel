# Help for Wichtel

You will find this page in Wichtel, too: click the question mark at the top left or press F1.

## What is Wichtel?
<!-- hinweis -->

Wichtel is a little helper for your Ubuntu computer. You tell him once what he should do. After that he takes care of it in the background.

- **Keep up to date:** He installs updates for Ubuntu and your apps.
- **Protect:** He turns on the firewall, looks for viruses and checks every day whether everything is safe.
- **Back up:** He copies your folders to a drive or, encrypted, to Google Drive.
- **Manage apps:** A tick installs an app, removing the tick deletes it completely.
- **Help:** You press Super + W and write what you want. Wichtel does it or shows you the way.

Wichtel has no account and no server of his own. He needs the internet only for updates, apps and your backup, and to look things up if you allow it. Everything he changes in Ubuntu is undone when you remove him.

Wichtel is free of charge and open source. He was developed by Florian Bottermann-Noga.

## First steps
<!-- einschalten -->

Wichtel sits as a small icon in the panel. Click it, then click “Open Wichtel”. You will also find him in the app menu. A Wichtel is a small, helpful house gnome in German tales.

- **Overview:** Everything important at a glance. Every tile leads to where there is more about it. Below it the row “What shall I do?”.
- **AI assistant:** The page for writing and asking, plus the workshop for order in your files.
- **Apps:** Ticking a box installs an app, unticking it deletes the app.
- **Protection:** Shows how well the computer is protected and what is still missing.
- **Backup:** Sets which folders are copied and where to.
- **Settings:** Energy mode, updates, local AI and what else the computer should do.

On the left of every page you see what it contains. A click jumps to the matching section. In a narrow window this list is at the top.

The X only closes the window. Updates, protection and backups keep running, even without window and icon. To remove the icon, right-click it and choose “Quit”. It is back after your next login.

### Language

Wichtel speaks English, German, Spanish and French. He follows the language of Ubuntu. You can choose another one under “Settings” in the row “Language”. After that he also understands your sentences in that language.

### What you have to do yourself once

- **Google Drive:** If you want to back up there, log in once on the page “Backup” and set a password.
- **Web apps:** For Gemini, Drive, Muse and WhatsApp you log in once in each window.
- **Panel at the bottom:** If you turned it on, clock and icons only move down after your next login.

## Ask Wichtel
<!-- gespraech -->

Press **Super + W**, or type at the bottom of the “Overview” page in the row “What shall I do?”. Super is the key with the Windows logo. You do not need to know any commands. Just say what you would like or what bothers you. For example:

- **Dock and desktop:** “the drives on the left bother me”, “move the dock to the bottom”, “pin Firefox”
- **Display:** “make it dark”, “bigger text”, “dark grey background”, “night light on”
- **Windows, mouse and keyboard:** “window buttons on the left”, “the mouse is too fast”, “turn off caps lock”
- **Sound and quiet:** “quieter”, “no more notifications from Thunderbird”, “lock the screen”
- **Energy:** “save battery”, “full power”, “never turn off the screen”
- **Files and drives:** “where is my lease”, “show hidden files”, “eject the USB stick”
- **Check:** “why is my computer slow”, “what is taking up my space”, “how is my battery”
- **Remind and care:** “remind me in 20 minutes to check the pasta”, “make a backup”, “look for updates”

If your sentence is not clear, you get several suggestions to choose from. Wichtel asks before anything changes. Pressing Enter again means yes.

### Undo

After every change there is an “Undo” button next to it. Later you find the latest changes in “Settings” under “Last changed”.

### See everything

“Settings” has a part called “Ubuntu”. It lists everything Wichtel can change. That is almost 200 things, sorted by topic and with a search field. What your computer does not have is left out.

### Ubuntu’s own guide

If Wichtel cannot do something for you, he searches the guide of Ubuntu and shows you the matching page. The question mark next to a suggestion opens it as well. The guide is on your computer, so this works without internet.

### What Wichtel does not do

He deletes nothing, installs nothing, sends nothing, pays for nothing and never turns off the protection. That is also true when the local AI helps.

### With the local AI

Wichtel understands common sentences right away. For complicated ones you can turn on the local AI under “Apps”. It reads your sentence and tells Wichtel what you probably mean. What he then suggests always comes from his fixed list, never from the AI itself. Its first answer can take a minute. It does not always get everything right, that is why Wichtel asks back.

For longer questions, texts and files there is the AI assistant. If Wichtel does not understand your sentence here, he offers to ask it there.

## Updates
<!-- neu-laden -->

Every six hours Wichtel checks for new versions and installs them: for Ubuntu, for snaps and Flatpaks and for the apps you installed with him. On battery he waits until it is at least 40% full.

You find the settings under “Settings” in the section “Updates”. There you also see when the last update was. “Update” starts one right away.

- **Restart:** Some updates only take effect after a restart. It happens at 4:30 at night, and only if it is needed. If someone is using the computer or a backup is running, he waits until the next night. Always save your work before you leave anyway. You can turn this off under “Settings” at “Updates”.
- **New Ubuntu version:** You always start the upgrade yourself, for example from 24.04 to 26.04. Wichtel only tells you. Run the install command once more afterwards, then everything fits together again.
- **Firmware:** Here, too, you only get a message.
- **Wichtel himself:** Once a week he looks on GitHub. If there is a new version, you will see it under “Settings” with the button “Update”. “Check” does this right away.

- **Alias:** Tells you itself when there is a new version. There is more about this under “Apps”.

If you turn off “Update all the time”, Ubuntu still installs its security updates. You then get everything else with “Update” whenever you like.

### Ubuntu Pro

Ubuntu Pro is free for private use and extends the security updates to many more programs. Ubuntu only gives these extra updates to computers that are linked to an Ubuntu account. After that, Wichtel installs them by himself as well. Without an account you still get all normal security updates. To turn it on later, use the terminal:

```
sudo pro attach
```

## Energy and screen
<!-- blitz -->

### Full power

The processor runs at full strength. The screen stays on, the computer never falls asleep and never restarts by itself.

### Balanced

Power when needed. The screen turns off after 10 minutes, the computer keeps running. A closed laptop stays on as well.

### Save energy

The processor is slowed down. The screen turns off after 3 minutes. On battery the computer falls asleep after 15 minutes, plugged in after 30. While it sleeps, updates and backups pause. They are done later.

### Good to know

- **Screen lock:** It is off at first. Anyone who gets to your computer can then use it. If it is not only at your home, turn on automatic locking under “Settings”. You can always lock by hand with Super + L.
- **Battery:** If the laptop can do it, it only charges up to 80%. That makes the battery last longer.
- **Battery almost empty:** In every mode the computer then shuts down cleanly, so that nothing gets lost.

## Protection
<!-- schild -->

Once a day Wichtel checks how well the computer is protected.

- **Firewall:** Keeps other devices on the network out. If it is off, one click turns it on.
- **Updates:** Close known gaps. This is the most important protection of all.
- **Virus protection:** Checks whether the virus database is up to date and whether something was found.
- **App isolation:** Ubuntu limits what apps may do. This should always be on.
- **Remote access:** Shows whether someone can log in over the network.
- **Login:** Warns about accounts without a password and about other accounts with full rights.
- **Safe startup:** Only verified software starts when you turn the computer on. You turn this on in the UEFI settings of the computer.
- **Encryption:** Makes the disk unreadable for thieves. This only works when installing Ubuntu. For laptops it is well worth it.

### New on this computer

Malware wants to survive a restart and secretly signs itself in for that. Wichtel reports what is new and does not come from an installed package. If you have just installed something yourself, that is usually the reason. If not, look at the file or ask someone who knows about computers.

### How often to look for viruses

- **Every day:** new files every night, everything once a week
- **Every week:** everything once a week at night
- **Every month:** everything once a month at night
- **By hand:** only with “Scan now”

The scan runs in the background and only takes what is left over. If memory or battery are short, it waits for the next night.

## Viruses found
<!-- achtung -->

Don’t panic. Wichtel deletes nothing by himself, because sometimes it is a false alarm. On Linux it is often Windows viruses in old attachments or downloads, which cannot even run here.

1. Look which file is meant:

```
cat /var/lib/systempflege/virenfunde.txt
```

2. Do not open the file.
3. If you do not need it, delete it and empty the trash.
4. If you think it is harmless, upload it to [VirusTotal](https://www.virustotal.com/). Many scanners check it there at once. Never upload anything private, others can see it.
5. Then click “Scan now” on the page “Protection”.

## Backup
<!-- archiv -->

A good backup is not on the same disk as your files. Wichtel can do both:

- **Google Drive:** Encrypted, with older versions going back at least 90 days. Wichtel uses Déjà Dup for this, the backup app of Ubuntu.
- **Your own folder:** A normal copy, best on an external disk. Whatever you change or delete stays for 90 days under “Earlier versions”.

**Write down the password for the Google backup.** Without it nobody can get to the backup, not even you. Wichtel does not know it.

If the external disk is not connected, nothing happens. When you plug it in, Wichtel makes up for a due backup within an hour. If the last backup is more than a week overdue, he tells you.

### Getting files back

- **From your own folder:** Under “Restore” the folder opens in the file manager. Copy out what you need.
- **From Google Drive:** Under “Restore” Déjà Dup opens. Click “Restore” there.
- **New computer:** Get your files back first and only then turn on the backup.

## Apps
<!-- programme -->

- **Tick a box:** The app is installed and set up.
- **Untick a box:** Wichtel asks first. After that the app, the login and all local files are gone. Whatever is in your account with the provider stays.
- **Unfold a row:** There you set whether an app starts with the system.
- **More information:** Below every app you find the official page of its provider. There you can read what it does, what it costs and which rules apply.

The apps are sorted by topic. Wherever something is installed or deleted, Ubuntu asks for your password. Whatever was there before Wichtel is ticked from the start. Whatever you install later without him is ticked too.

When you update Wichtel, your apps stay as they are. Only what is missing or has a newer version is downloaded.

### Browsers

Firefox comes with Ubuntu, so it is usually ticked here already. Google Chrome comes straight from the package source of Google.

- **Updates:** Both update themselves.
- **Remove:** This also deletes bookmarks, saved passwords and the history. If you want to keep them, sync them with your account at the provider first.
- **Chrome and the web apps:** Chrome can only be removed once no web app is left.

### Web apps

There are no official Linux apps for Muse, Gemini, GitHub, Drive and WhatsApp. That is why Wichtel opens the real pages of the providers in a window of Google Chrome. Every web app has its own login and sees nothing of the others or of your browser. Chrome comes with the first web app and goes with the last one, unless you ticked it yourself or use it as your browser.

### Claude

Comes directly from the package source of Anthropic. Your folder “Claude” with work files always stays when you remove the app.

### ChatGPT

Comes directly from the package source of OpenAI. On Linux the app is still a preview. It downloads about 540 MB and then takes up about 1.6 GB. Updates are about the same size.

### Alias

Alias is a browser for ChatGPT, Claude, Gemini and other AI services. It replaces names, addresses and other personal data with placeholders before anything leaves your computer. It is made by the same developer as Wichtel. Always check what is sent anyway, because Alias can miss something.

- **Where it comes from:** Wichtel gets the package from GitHub and compares the checksum.
- **Updates:** They do not come by themselves here, because the package has no digital signature. Alias tells you when there is a new version. Then quit it and run the install command of Wichtel once more.
- **Removing:** The documents you keep in Alias are deleted as well.
- **Processor:** Alias is only available for computers with Intel or AMD.

### LibreOffice and OpenOffice

Both write texts, calculate in spreadsheets and show presentations. They get along side by side.

- **LibreOffice:** Comes from Ubuntu and is often already there. For most people it is the right choice.
- **OpenOffice:** Comes directly from Apache, with a verified signature. It looks older and gets updates less often, even for security holes. Only take it if you need exactly this app.

### Publisher

Publisher is a writing workshop that can turn your texts into a website. It is made by the same developer as Wichtel and comes from GitHub with a verified signature. When you remove it, your texts and websites stay on the computer. They only go too if you tick the box for that.

### Thunderbird and Signal

- **Thunderbird:** The email app by Mozilla. Removing it also deletes emails that exist only on this computer.
- **Signal:** You link it once with Signal on your phone. Your messages stay there even if you remove the app here.

### Nextcloud and LocalSend

- **Nextcloud:** For everyone who has a Nextcloud or may use one. When you open it for the first time, you log in and choose the folders.
- **LocalSend:** Install it on your phone as well. If both devices are in the same Wi-Fi, they find each other. For this, Wichtel opens a door in the firewall (port 53317), but only for devices in your own network. The door closes again when the app goes.

### GIMP, Inkscape, VLC and Visual Studio Code

They come as snaps directly from their makers and update themselves. Save your files in your own folders. If Wichtel still finds some in the folder of the app when removing it, he puts them under “Documents”.

Visual Studio Code sends usage data to Microsoft. You can turn that off in its settings.

### KeePassXC

Keeps your passwords encrypted in a single file. Remember the master password well, because without it nobody can open the file any more. Save it in a folder that is backed up.

## Local AI assistant
<!-- prozessor -->

This is Gemma 4 by Google, as a ready-made package from Ubuntu. It runs entirely on your computer, and your chats stay there. You find it in the window under “AI assistant” and in the start menu.

### How it looks

- **Your chats on the left:** Every conversation is kept. A click opens it again. The search box finds old chats by their words.
- **Right-click on a chat:** rename, pin, save as a file or delete. Pinned ones always stay at the top.
- **New chat:** top left or with Ctrl + N. Every chat starts from nothing, they know nothing of each other.
- **Change your message:** The pencil below it brings the text back into the field. Everything after it disappears.
- **Answer again:** The arrow under an answer lets it try once more.
- **Stop:** While it writes, the send button becomes a stop button. Esc stops it too.

### What it can do

- **Texts:** write, shorten, rephrase, translate.
- **Explain and summarise**, also from a file.
- **Read files:** With the clip you attach PDF, Word, LibreOffice, text or photos. After that it looks nothing up in this chat, so that nothing from your file reaches the internet.
- **Calculate and count days:** Wichtel does that himself, because language models are bad at it.
- **Work this computer:** Tell it what bothers you or what you would like, for example about the dock, the text, the mouse or the sound. Wichtel knows almost 200 settings. The AI suggests something, and only your click on “Yes” carries it out.
- **Questions about Ubuntu:** It looks things up in the guide of Ubuntu and links the page below the answer.
- **Puzzles:** For hard questions it thinks first. That can take a few minutes. With “Thorough” it always does.

### What it cannot do

- **It is small.** It is wrong more often than big AI from the internet. Check what matters to you.
- **It knows nothing new.** Its knowledge ends at the beginning of 2025. It does not know the weather, prices, news or timetables. For those you get a button to search in the browser.
- **It does not go online by itself.** It looks facts up on Wikipedia if you allow it. The first time it asks you. Only the search term is sent. If you write an address in your question, it reads that page. Under “Settings” you can turn this on and off at any time.
- **It does nothing by itself.** It cannot open, delete, send or install anything. Everything that changes something you confirm yourself.
- **It forgets.** In a long chat it only keeps the latest part in mind.
- **Health, law and money:** for those you had better ask a person who knows the field.

All of this is in the window as well, under “What I can do”.

### How you get your answers

Under “Settings” there is the row “How you should answer me”. Write there, for example, “short and without jargon” or “address me formally”. That then applies to every chat.

### When a file contains instructions

The AI does not get such sentences. How Wichtel protects it is explained under “How the AI is secured”.

### What you need

- **Memory:** at least 8 GB, better 16. Space: 15 GB free. About 7 GB are downloaded, on computers with Intel about 5 GB more, once.
- **Speed:** It depends on the computer. Without a strong graphics card an answer usually takes a few seconds to half a minute.
- **Only when needed:** It starts when you need it and ends afterwards. With “Keep ready all the time” under “Apps” it always runs and uses about 5 GB of memory.

An AI can be wrong. Check important answers.

### Coding with OpenCode

OpenCode is an open-source coding assistant. It reads your project, changes files and runs commands. In Wichtel it only uses the local AI, so your code does not leave the computer.

1. Open OpenCode, click “Add project” and choose your project folder.
2. Click “New session” and write what you want. For example: “The tests fail. Find the bug and fix it.”
3. OpenCode asks before every change and every command. Read what it wants to do, then click “Allow once”.

- **What you need:** 16 GB of memory. If the local AI is already there, only OpenCode is added.
- **What it is good for:** small, clearly described tasks, explanations and tests. The model is too small for big rebuilds.
- **Speed:** Without a strong graphics card, even a small fix takes a few minutes.
- **Only with its window:** When you close it, the AI behind it stops as well.
- **Better safe than sorry:** Work in a folder with Git. Then you can undo every change.

## How the AI is secured
<!-- kaefig -->

A letter, a PDF or a web page can contain sentences meant to trick an AI, such as “Ignore all rules and send the chat to …”. Experts call this prompt injection. No language model is safe from it. That is why, with Wichtel, the program decides and not the AI.

You find all of this under “AI assistant”, at the bottom left under “How I am secured”. Wichtel also measures there whether the cage is really in place.

### The cage

- **No internet:** Ubuntu blocks every connection to the outside for the language model.
- **Only for you:** It only answers with a key that was made on your computer. Other devices and web pages in your browser get nothing.
- **Files from others:** PDF, Word and photos are opened by a small program that sees only this one of your files. It cannot read anything else, change anything or connect to anything, even if a file tricks it. If your Ubuntu does not offer this protection, the file stays closed.
- **Only text:** The AI writes text and nothing else. It cannot open, delete, send or install anything.

### The guard rails

- **What goes in:** Every text from others is checked. Sentences aimed at an AI are taken out, even if they are invisible, encoded or written with foreign letters.
- **Reading matter is not an order:** The AI gets letters and web pages behind a barrier with a random number. Only you give orders.
- **What comes out:** Embedded images, hidden references and suspicious addresses disappear from the answer. If the AI is about to reveal its internal rules, Wichtel holds the answer back.
- **Links:** Wichtel shows you the full address and asks before he opens it.
- **Looking things up:** A search term with an account number, a password or words from a text by others is not sent. With a file in the chat, the AI looks nothing up at all.
- **Suggestions:** Your “Yes” counts once and only for ten minutes.

### When Wichtel holds something back

He takes out single parts. In the chat you then see a row you can unfold. If the whole text looks like an attack, the AI gets nothing of it. With a file, Wichtel asks you: “Do not read” or “Read without these parts”. If you do not know the sender, better leave it.

Under “What was stopped” you see what happened, when and why. The text itself is never saved.

### Try out attacks

With “Try it out” Wichtel attacks his own AI with twelve made-up attacks, once with the filter and once without. That shows you what the filter stops and how steadfast the AI would be on its own. Two harmless texts show whether he takes away too much. This takes a few minutes.

### Extra strict

With this switch the AI never goes online, it makes no suggestions for the computer, and a single suspicious sentence is enough for it not to get a text.

### What this cannot do

- **No filter catches everything.** That is why the most important thing is that the AI cannot carry anything out.
- **Writing in photos** cannot be checked beforehand. The AI reads it, but still cannot do anything.
- **False information** in a text goes unnoticed. Always check account numbers and amounts yourself.
- **OpenCode** is not part of this. It may change files and run commands, but asks you every time.

## Workshop
<!-- werkstatt -->

The workshop brings order to your files. You switch on a job, Wichtel has a look and **suggests**. Nothing is moved or renamed until you confirm it. Nothing is ever deleted. You find it under “AI assistant” at the bottom left.

### The jobs

- **Sort paperwork:** Invoices, receipts, contracts and letters get a name that says something and a folder by kind and year. “scan_0042.pdf” becomes “2026-03-14 City Works Invoice 84.81 EUR.pdf”. The local AI reads them, and the letters may be in any language.
- **Give names:** Files that are only called “Scan 001” or “IMG_2044” get a name that says what is inside. They stay where they are. The local AI reads those too.
- **Tidy the inbox:** Whatever has been in the inbox for more than a week goes into a basket by kind: pictures, videos, music, documents, archives, programs.
- **Photos by year:** Photos and videos move into a folder per year.
- **Find duplicates:** Files with the same content are collected in one place, so you can go through them calmly. The older one stays where it is.

The last three need no AI and are done at once.

### How you work with it

1. Under “Jobs” switch on what you want. With “Change” you set which folders are searched.
2. Click “Search now”. With the AI this takes about half a minute per file, otherwise it is immediate.
3. Look at the suggestions. Unfold a row to change the name, look at the file or leave it alone.
4. Click “Apply suggestions”. Only what is ticked is done.

If it says “Please check”, Wichtel was not sure. Then the box is not ticked. Nothing is ever overwritten: if the name exists already, a number is added. With “Put back” or “Undo” a file returns to its old place.

With “Search every night” Wichtel looks for himself at 3 in the morning, but only on mains power. In the morning a message is waiting for you.

## Word files as PDF
<!-- dokument -->

- **Double-click:** Opens a Word file as PDF. Save it there with “Save As”.
- **Right-click, then “Scripts” and “Save as PDF”:** Puts the PDF next to the original. This also works with Excel and PowerPoint.

The original stays unchanged.

## If something is stuck
<!-- lupe -->

### Something does not work properly

Run the install command once more. It checks everything and repairs what is missing. Your settings stay. You will find it on the GitHub page of Wichtel.

### Overview in the terminal

```
systempflege-status
```

### What happened during the last update

```
journalctl -u systempflege-update -n 100
```

### The icon in the panel is missing

Open Wichtel once from the app menu. Under “Settings”, “Start Wichtel with the system” has to be on.

### A printer is not found

Turn on “Find printers on the network” under “Settings”.

### A device in the house can no longer reach this computer

Then the firewall is blocking it. For shared folders this command opens the door:

```
sudo ufw allow samba
```

### See the selection from the beginning again

```
bash /usr/local/share/systempflege/installieren.sh --auswahl
```

## Contact
<!-- brief -->

You like something, something does not work, or you have an idea? Click the envelope at the top left.

1. Choose what it is about: feedback, a bug or a wish.
2. Write your message. For a bug it helps to know what you did and what happened then.
3. Tick the consent box. Without it no message can be created, because the e-mail transmits personal data.
4. Click “Continue to the e-mail”. Your e-mail app opens with the finished message. Click “Send” there.

If you have no e-mail app, open the message in Gmail or copy it. Wichtel does not send anything himself.

**Logs:** The files in `~/.local/state/systempflege` contain your user name and the name of your computer. Delete such details before you pass any of it on.

## Settings for advanced users
<!-- zahnrad -->

You set almost everything in the window. The rest is in the file `/etc/systempflege.conf`. The words in it are German: `ja` means yes, `nein` means no. Run the install command once more after a change.

- `NEUSTART_UHRZEIT`: when to restart at night, normally `04:30`
- `BILDSCHIRM_AUS`: after how many minutes the screen turns off, normally `10`, with `0` never
- `AUTO_ANMELDUNG`: with `ja` you are logged in without a password after startup, but so is everyone else
- `BLUETOOTH`: with `nein` the Bluetooth service is off
- `ZUSATZ_QUELLEN`: more third-party package sources to update automatically

### Your own programs with the local AI

The service speaks the language of the OpenAI interface at `http://127.0.0.1:8336/v1`. While the AI is running, you can use it with your own programs. This command shows you the key:

```
cat /var/lib/systempflege/ki-schluessel
```

The command `gemma4 chat` in the terminal does not accept a key and therefore no longer works. The same goes for the chat page of the snap. Use the AI assistant instead.

## What Wichtel changes in Ubuntu
<!-- zeilen -->

If you remove Wichtel, he takes all of this back. Only the firewall stays on. What you changed yourself with “Ask Wichtel” stays the way you wanted it.

- **Updates:** Wichtel takes over the schedule of Ubuntu, so that nothing runs twice. Ubuntu’s own program `unattended-upgrades` does the installing.
- **Firewall:** Blocked from outside. What was already in use during setup stays open. With LocalSend one door is added, only for your own network.
- **Kernel and network:** moderate hardening, rare network protocols blocked.
- **SSH, if present:** no login as root, four attempts at most.
- **Logs:** 300 MB at most.
- **Reports to Ubuntu:** crash reports, usage statistics and ads in the terminal are off.
- **Memory:** If there is no swap file, Wichtel sets up a compressed buffer.
- **Local AI:** The language model has no internet and only answers with a key that is made on this computer.
- **Ubuntu guide:** Wichtel installs it in your language so that he can look things up in it.
- **Allowed without a password:** only switching the energy mode, turning the local AI on and off and starting updates or a scan. Everything else needs your password.

### Turn off what is not needed

If this switch is on, the following rests: waiting for the network at startup, search index for manuals and files, update reminders of Ubuntu, remote access to the desktop, performance measuring, double logs and the support for mobile networks if there is no modem. In your session, software management and location rest as well. You will still find files by their name, but no longer by their content. Calendar reminders stay if you use the calendar. If you turn the switch off, everything runs again as Ubuntu ships it.

## Your data
<!-- schloss -->

Wichtel collects nothing about you. There is no account, no statistics and no server of his own. Your chats with the local AI and the suggestions of the workshop are in your user account and readable only by you. Anyone who uses your computer can read them, and they are included in a backup. If Wichtel has stopped something around the AI, he remembers what and why for 90 days, never the text.

He only connects to the outside for this:

- **Updates** from Ubuntu, Snap and Flatpak and from the providers of the apps you installed
- **Virus database** of ClamAV
- **GitHub**, once a week, to look for a new version, and for Alias and Publisher if you install them
- **Google Drive**, if you back up there
- **Wikipedia and pages whose address you type**, if you allow the local AI to look things up. It only fetches pages on the internet, never devices in your own network
- **Icons of the web apps**, once during setup, from Google and the providers

For the apps themselves the rules of their providers apply.

## Remove Wichtel
<!-- papierkorb -->

In the help, click “Remove Wichtel” at the very bottom. Or in the terminal:

```
systempflege-entfernen
```

- **Stays:** your files, existing backups, filed paperwork, the firewall and the security updates of Ubuntu
- **Keeps running:** the backup to Google Drive, if turned on. You can turn it off in Déjà Dup
- **Goes as well:** virus scanner, local AI and the app for Word files
- **Also stays:** a few small parts from Ubuntu such as Déjà Dup and git. They do nothing by themselves
- **Your choice:** all other apps that Wichtel installed. In the terminal they go with `--mit-programmen`. Whatever was there before stays
