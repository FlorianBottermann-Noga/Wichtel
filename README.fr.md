<p align="center"><img src="bilder/fr/wichtel.png" width="960" alt="Deux fenêtres de Wichtel : les programmes classés par thème et, à côté, l'aperçu dans une fenêtre étroite en style sombre"></p>

<p align="center"><a href="README.md">English</a> · <a href="README.de.md">Deutsch</a> · <a href="README.es.md">Español</a> · <b>Français</b></p>

# Wichtel

**Le bon lutin pour ton ordinateur Ubuntu.** Il installe les mises à jour, protège, sauvegarde et aide quand tu as besoin de quelque chose. Tu l’installes une fois, puis tu l’oublies. Dans les contes allemands, un Wichtel est un petit lutin qui aide à la maison.

- **À jour :** Ubuntu et tes programmes dans leur dernière version, sans un clic
- **Protégé :** pare-feu, antivirus, huit vérifications par jour et un gardien qui prévient si quelque chose s’installe en cachette
- **Sauvegardé :** tes dossiers sur un disque externe ou chiffrés dans Google Drive, avec les anciennes versions
- **Serviable :** appuie sur Super + W et écris avec des mots simples ce que tu veux
- **Ordonné :** un atelier qui trie et nomme tes fichiers, sur proposition et d’un clic

Pas de compte, pas de statistiques, aucune connaissance du terminal. Open source et gratuit pour tous. Parle français, anglais, allemand et espagnol.

## Installer

Il te faut Ubuntu 24.04 ou plus récent. Ouvre un terminal (Ctrl + Alt + T), colle cette ligne et appuie sur Entrée :

```bash
bash <(wget -qO- https://raw.githubusercontent.com/FlorianBottermann-Noga/Wichtel/main/installieren.sh)
```

Le terminal demande une fois ton mot de passe. Ensuite, une fenêtre s’ouvre. Tu y lis les [conditions d’utilisation](hilfe/bedingungen.fr.md) et la [licence](hilfe/lizenz.md), tu les acceptes et tu choisis ce que Wichtel doit faire. Sans ton accord, cela s’arrête là. Rien n’est modifié tant que tu n’as pas cliqué sur « Enregistrer et démarrer ». Dans la même fenêtre, tu vois ce qui se passe. Laisse le terminal ouvert pendant ce temps. La première fois, cela peut prendre plus d’une heure, car Ubuntu télécharge et installe aussi ses propres mises à jour. Tu peux continuer à travailler et laisser la fenêtre en arrière-plan.

Tu veux savoir avant ce qui se passe ? Lis [Ce que Wichtel change dans Ubuntu](hilfe/fr.md#ce-que-wichtel-change-dans-ubuntu). Tout le code est ouvert ici.

**Mettre à jour :** Wichtel te prévient quand il y a une nouvelle version. Un clic suffit. La même commande que ci-dessus marche aussi.

**Supprimer :** Clique sur « Supprimer Wichtel », tout en bas de l’aide. Ensuite, les réglages d’Ubuntu s’appliquent à nouveau.

## Demande à Wichtel

![Demande à Wichtel : écris, et il demande avant chaque changement](bilder/fr/frag-wichtel.gif)

| Tu écris | Wichtel fait |
|---|---|
| « les disques à gauche me gênent » | les masque dans le dock |
| « la souris est trop rapide », « mets le dock en bas », « texte plus grand » | le règle |
| « économiser la batterie » | passe en économie d’énergie |
| « mode sombre », « luminosité 40 % », « fond gris foncé » | le fait |
| « pourquoi l’ordinateur est lent » | montre ce qui l’occupe |
| « où est mon bail » | trouve le fichier |
| « rappelle-moi dans 20 minutes de regarder les pâtes » | te prévient à temps |
| « fais une sauvegarde », « cherche des virus » | s’y met |
| « tout va bien ? » | montre comment va l’ordinateur |

Il connaît presque 200 réglages et renseignements d’Ubuntu. Pas besoin de connaître leur nom, il suffit de dire ce qui te gêne. Si quelque chose n’est pas clair, tu choisis parmi plusieurs propositions. S’il ne sait pas, il te montre la bonne page du guide d’Ubuntu.

Avant de changer quelque chose, il demande, et ensuite un clic sur « Annuler » suffit. Par ce moyen, il ne peut pas supprimer, installer, payer, envoyer des messages ni désactiver la protection.

Si tu préfères parcourir, tout se trouve sous « Réglages », classé par thème et avec un champ de recherche.

![Réglages : à gauche les thèmes d’Ubuntu, à droite les interrupteurs du dock](bilder/fr/einstellungen.png)

## Assistance IA locale, si tu veux

Avec une coche, tu ajoutes Gemma 4, un modèle de langage qui tourne entièrement sur ton ordinateur. Tu obtiens une assistance comme tu en as l’habitude : à gauche tes discussions, à droite la conversation. Elle écrit des textes, explique, traduit et lit les PDF, les fichiers Word et les photos. Elle vérifie les faits sur Wikipédia si tu l’autorises et cite la source. Calculer et compter les jours, Wichtel s’en charge lui-même. Tes discussions restent sur l’ordinateur.

![L’assistance IA locale : à gauche les discussions, à droite un fait avec sa source, une question sur des jours et une courte lettre](bilder/fr/assistenz.png)

Elle te dit clairement ce qu’elle sait faire et ce qu’elle ne sait pas : elle est petite, ses connaissances s’arrêtent début 2025, et elle ne fait jamais rien d’elle-même. Si tu lui demandes de changer quelque chose sur l’ordinateur, elle le propose, et seul ton clic l’exécute.

### L’IA est dans une cage

Une lettre ou une page web peut essayer de piéger une IA. C’est pourquoi, chez Wichtel, le programme décide, et non l’IA.

- **Cage :** Ubuntu bloque internet au modèle de langage, et sans clé il ne répond à personne. Un programme isolé ouvre les PDF, les fichiers Word et les photos, et parmi tes fichiers, il ne voit que celui-là.
- **Garde-fous :** Les instructions cachées sont retirées avant que l’IA ne les lise. Chaque réponse, chaque lien et chaque terme de recherche est vérifié. Ton « Oui » vaut une fois et pendant dix minutes.
- **Pour vérifier :** La fenêtre montre si la cage est en place et ce qui a été arrêté. En un clic, Wichtel attaque sa propre IA et te montre le résultat.

Aucun filtre ne détecte tout. Ce qui marche et ce qui ne marche pas est expliqué dans l’[aide](hilfe/fr.md#comment-lia-est-sécurisée).

### Atelier

L’atelier met de l’ordre dans tes fichiers : classer les papiers, donner des noms, ranger la boîte d’entrée, classer les photos par année, trouver les doublons. `scan_0042.pdf` devient la proposition `2026-03-14 Eaux de Villemodèle Facture 84,81 EUR.pdf` dans le bon dossier. Rien n’est déplacé sans ton accord, rien n’est jamais supprimé, et chaque étape peut être annulée.

![Propositions de l’atelier, avec des coches pour confirmer](bilder/fr/werkstatt.png)

Une deuxième coche ajoute OpenCode, un assistant de programmation open source avec sa propre fenêtre. Il n’utilise que ce modèle, ton code reste donc sur l’ordinateur. Pour de petites tâches, cela suffit.
## Ce qu’il y a d’autre

- **Des programmes en une coche**, à installer et à supprimer sans restes, classés par thème et avec un lien vers la page officielle :
  - IA : Claude, ChatGPT, Google Gemini, Meta Muse, [Alias](https://github.com/FlorianBottermann-Noga/Alias), IA locale, OpenCode
  - Bureautique et écriture : LibreOffice, OpenOffice, [Publisher](https://github.com/FlorianBottermann-Noga/Publisher)
  - Internet et messages : Firefox, Google Chrome, Thunderbird, Signal, WhatsApp Web
  - Échange de fichiers : Google Drive, Nextcloud, LocalSend
  - Image, son et vidéo : GIMP, Inkscape, VLC
  - Programmation : GitHub, Visual Studio Code
  - Sécurité : KeePassXC, antivirus
- **Trois modes d’énergie :** performances maximales, équilibré, économie d’énergie
- **Les fichiers Word** s’ouvrent en PDF avec un double-clic
- **Batterie ménagée :** charge seulement jusqu’à 80 % si le portable le permet
- **Léger :** Wichtel ne travaille que s’il y a quelque chose à faire. Pas d’antivirus qui tourne en permanence et ralentit tout

Tout est expliqué dans l’[aide](hilfe/fr.md), brièvement et avec des mots simples.

## Puis-je lui faire confiance ?

- **Ouvert :** Tu peux lire chaque ligne. Ce sont des scripts en Bash et Python, rien n’est précompilé ou caché. Les commentaires dans le code sont en allemand.
- **Seulement des sources vérifiées :** Les programmes viennent d’Ubuntu ou directement de l’éditeur, avec une clé ou une signature vérifiée. Seul Alias vient de GitHub avec une somme de contrôle vérifiée, et n’est donc jamais mis à jour tout seul.
- **Peu de droits :** Tout ce qui est important demande ton mot de passe. La fenêtre ne peut lancer qu’une seule commande d’administration, et celle-ci ne connaît que des mots fixes.
- **Pas de données :** Wichtel n’a pas de serveur à lui. À quoi il se connecte est indiqué sous [Tes données](hilfe/fr.md#tes-données).
- **Réversible :** Quand tu le supprimes, il annule ses modifications.

Tu as trouvé une faille de sécurité ? Signale-la ainsi : [SECURITY.md](SECURITY.md)

## Bon à savoir

- **Testé** avec Ubuntu 24.04 et 26.04 et le bureau GNOME normal. L’IA locale et OpenCode n’ont été testés que sur 24.04 pour l’instant, ChatGPT, Alias et Signal seulement sans connexion, les nouveaux programmes de la version 1.7 seulement sur 24.04. Kubuntu et d’autres variantes sont prévues, mais pas encore vérifiées.
- **Langues :** Les commandes et les fichiers de réglages gardent leurs noms allemands. Les textes français, anglais et espagnols n’ont pas encore été relus par des personnes dont c’est la langue maternelle. Les corrections sont les bienvenues, voir [CONTRIBUTING.md](CONTRIBUTING.md).
- **Ta propre sauvegarde :** Aucun programme ne remplace une copie de tes fichiers les plus importants à un deuxième endroit.

## Participer

Les [bugs et les idées](https://github.com/FlorianBottermann-Noga/Wichtel/issues) sont les bienvenus, le code aussi. Tu préfères écrire en privé ? Dans Wichtel, l’enveloppe en haut à gauche ouvre le formulaire de contact. La marche à suivre est dans [CONTRIBUTING.md](CONTRIBUTING.md). Ce qui a changé est dans [CHANGELOG.md](CHANGELOG.md).

## Licence

Wichtel est un **logiciel open source** sous la [GNU General Public License, version 3](LICENSE). Tout le monde peut l’utiliser, le modifier et le partager gratuitement, en privé et au travail. Qui le partage le fait à nouveau sous la GPL 3 et avec le code source. Cela vaut aussi pour toutes les versions antérieures de ce dépôt. C’est expliqué simplement dans [hilfe/lizenz.md](hilfe/lizenz.md). Les logiciels tiers et les marques se trouvent dans [hilfe/dritte.fr.md](hilfe/dritte.fr.md).

Wichtel est un projet indépendant et n’appartient pas à Canonical, Anthropic, OpenAI, Google ou Meta. Il a été créé avec l’aide de Claude (Anthropic).

## Projet privé

Wichtel est un projet purement privé de Florian Bottermann-Noga. Il a été créé en dehors de ses heures de travail, uniquement avec des moyens privés, et n’a aucun rapport avec son activité professionnelle dans l’administration publique.

## Clause de non-responsabilité

Florian Bottermann-Noga a développé, testé et optimisé Wichtel en toute conscience et au mieux de ses connaissances, aussi avec l’aide de l’intelligence artificielle. Le code peut malgré tout contenir des erreurs. **Tu utilises Wichtel à tes propres risques.** Sauvegarde régulièrement tes données et vérifie toi-même les résultats importants.

Wichtel est fourni gratuitement et sans garantie. La responsabilité pour les dommages liés à son utilisation est exclue dans la mesure où la loi le permet, par exemple pour les dommages dus à des erreurs dans le code, à une perte de données, à des pannes ou à des résultats erronés.

La responsabilité n’est pas exclue en cas de faute intentionnelle ou de négligence grave, d’atteinte à la vie, au corps ou à la santé, de défauts dissimulés de mauvaise foi, ni celle prévue par la loi allemande sur la responsabilité du fait des produits et d’autres règles impératives. Si les versions diffèrent, la version allemande fait foi.

## Contact

Florian Bottermann-Noga<br>
Im Hufschmied 8<br>
45894 Gelsenkirchen<br>
Rhénanie-du-Nord-Westphalie, Allemagne

E-mail: [mail@bottermann-noga.com](mailto:mail@bottermann-noga.com)<br>
Site web: [bottermann-noga.com](https://bottermann-noga.com)
