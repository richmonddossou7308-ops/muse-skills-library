---
name: insomnia-mac-keep-awake
description: "Garder un Mac Apple Silicon éveillé capot fermé pour qu'un agent (Claude Code, Codex, Cursor) finisse une longue tâche : installer Insomnia (gratuit, open source, MIT, version 0.2.0 relue), lancer et arrêter des sessions, réglages recommandés et précautions. Mac Apple Silicon, macOS 26 ou plus. Ne jamais taper le mot de passe de l'utilisateur à sa place, ne jamais lancer sudo soi-même. Quand l'utilisateur veut laisser un agent travailler Mac fermé, ou demande comment empêcher son Mac de se mettre en veille pendant une longue tâche. Ne pas utiliser : sur Mac Intel, sur Windows ou Linux, ou pour empêcher la veille d'un simple téléchargement (utiliser caffeinate)."
---

# Insomnia — ton agent continue de bosser, Mac fermé

Insomnia est une petite appli gratuite et open source (licence MIT, [github.com/krishhgg/Insomnia](https://github.com/krishhgg/Insomnia)) qui garde un Mac éveillé, même capot fermé, pendant une durée choisie. L'écran et le rétroéclairage du clavier s'éteignent, Slack, WhatsApp et Discord se mettent en pause, le son se coupe, et le Mac passe en économie d'énergie sur batterie. Les agents, le terminal et les autres applis continuent de tourner.

Guide source : Loucash, « Insomnia — ton agent continue de bosser, Mac fermé », version 0.2.0, sortie le 13/11/2026, relue le 19/11. Ce guide reprend le contenu du guide ; l'appli elle-même n'est pas installée par cette skill, c'est l'utilisateur qui la compile sur son Mac en suivant les étapes.

## When to Use

- L'utilisateur veut laisser Claude Code, Codex ou Cursor finir une longue tâche sans garder son Mac ouvert.
- L'utilisateur demande comment empêcher son Mac de se mettre en veille capot fermé.
- L'utilisateur demande comment lancer, prolonger ou arrêter une session Insomnia, ou comment la désinstaller.

## When NOT to Use

- Mac Intel : Insomnia est fait pour les Mac à puce Apple (M1 ou plus récent), non testé sur Intel.
- Windows ou Linux : Insomnia est une appli macOS uniquement.
- Pour un simple besoin ponctuel de veille empêchée en terminal : utiliser `caffeinate` au lieu d'installer une appli.
- Ne jamais proposer `brew install insomnia` : cela installe un autre logiciel du même nom (le client d'API de Kong).

## Prérequis

- Un Mac à puce Apple sous macOS 26 ou plus récent (menu Pomme, puis « À propos de ce Mac »).
- Claude Code (l'onglet Code de l'appli Claude, ou Claude Code dans un terminal) ou Codex. Le chat de Claude ou de ChatGPT sur le web ne peut pas installer d'appli sur le Mac.
- Le mot de passe de session Mac de l'utilisateur, une fois. C'est lui qui le tape dans le Terminal, jamais l'IA.
- Les outils de ligne de commande d'Apple, pour compiler l'appli. S'ils manquent, aider à les installer (`xcode-select --install`, ou Réglages Système > Général > Mise à jour de logiciels).

## Règles de sécurité (à respecter strictement)

- **Ne jamais lancer sudo soi-même et ne jamais demander le mot de passe de l'utilisateur.** Quand une commande en a besoin, la donner à l'utilisateur pour qu'il la colle dans le Terminal, et attendre qu'il dise que c'est fini.
- **Ne rien installer d'autre que ce qui est écrit ici sans l'accord de l'utilisateur.**
- **Ne jamais utiliser `brew install insomnia`** (autre logiciel du même nom).
- L'installation ajoute une règle sudo (`/etc/sudoers.d/insomnia`) qui permet au compte de lancer sans mot de passe quatre commandes de mise en veille et d'économie d'énergie (`pmset`). Toute appli lancée sous ce compte pourra s'en servir : c'est pour ça que l'installation demande le mot de passe. La règle reste tant que l'utilisateur n'a pas désinstallé Insomnia. Le prévenir, et lui rappeler de désinstaller quand il n'en a plus besoin.

## Étape 1 — Installer Insomnia

Faire coller ce prompt dans Claude Code ou Codex, puis suivre les étapes dans l'ordre :

```text
Installe-moi Insomnia (https://github.com/krishhgg/Insomnia), l'appli gratuite et open source qui garde mon Mac éveillé capot fermé pendant une durée que je choisis, pour que mes agents continuent de travailler. Suis les étapes dans l'ordre.

Règles : ne lance jamais sudo toi-même et ne me demande jamais mon mot de passe. Quand une commande en a besoin, donne-la-moi pour que je la colle dans le Terminal, et attends que je te dise qu'elle est finie. N'installe rien d'autre que ce qui est écrit ici sans mon accord.

1. Vérifie mon Mac, sans rien installer :
- macOS 26 ou plus récent (sw_vers -productVersion) et une puce Apple (sysctl -n hw.optional.arm64 doit afficher 1). Sinon, explique-moi pourquoi Insomnia ne marchera pas, et arrête-toi ;
- git, et Swift 6.2 ou plus récent (swift --version). S'il en manque un, ou si Swift est trop ancien, aide-moi à installer ou à mettre à jour les outils de ligne de commande d'Apple (xcode-select --install, ou Réglages Système > Général > Mise à jour de logiciels), puis vérifie de nouveau ;
- regarde si Insomnia est déjà installé (~/Applications/Insomnia.app) et si un dossier ~/Insomnia existe déjà. Si oui, dis-le-moi et demande-moi quoi faire avant d'y toucher.

Attention : « brew install insomnia » installe un autre logiciel du même nom (le client d'API de Kong). Ne l'utilise jamais.

2. Télécharge le code de la version 0.2.0, celle qui a été relue, dans mon dossier personnel :

git clone --branch v0.2.0 --depth 1 https://github.com/krishhgg/Insomnia.git ~/Insomnia

Puis vérifie que « git -C ~/Insomnia rev-parse HEAD » affiche exactement 7b0044960446a3e280c682eed57a3ef53f86e6ff. Sinon, arrête-toi et dis-le-moi.

3. Explique-moi en quelques lignes ce que l'installation va ajouter, d'après la partie « What the installer changes on your Mac » du README, puis attends mon OK :
- l'appli, dans ~/Applications ;
- un agent de secours, qui passe chaque minute : si l'appli a planté, il remet les réglages de mon Mac comme avant à la fin prévue de la session ;
- une règle sudo (/etc/sudoers.d/insomnia) qui permet à mon compte de lancer sans mot de passe quatre commandes de mise en veille et d'économie d'énergie (pmset). Toute appli lancée sous mon compte pourra s'en servir : c'est pour ça que l'installation demande mon mot de passe.

4. Donne-moi cette commande à coller dans le Terminal. Elle compile l'appli (une ou deux minutes), puis me demande mon mot de passe de session une fois :

cd ~/Insomnia && ./scripts/install.sh && open ~/Applications/Insomnia.app

Préviens-moi que les caractères ne s'affichent pas quand je tape mon mot de passe. Si la compilation échoue, lis l'erreur et aide-moi : docs/install.md, dans le dossier, explique les erreurs connues.

5. Quand je te dis que c'est fini, vérifie que l'agent de secours tourne (launchctl print gui/$(id -u)/com.insomnia.backstop) et que l'œil d'Insomnia est dans ma barre des menus, en haut à droite. Si macOS bloque l'ouverture de l'appli, dis-moi de l'autoriser dans Réglages Système > Confidentialité et sécurité.

6. Pour finir, explique-moi en quelques lignes :
- comment lancer une session (clic sur l'œil, une durée, puis je peux fermer le capot) et l'arrêter avant la fin (garder le bouton appuyé sur la croix, ou clic droit sur l'œil puis End session) ;
- les réglages à vérifier avant ma première session (clic droit sur l'œil, puis Settings) : « Lock the screen » dans « When the lid closes », à activer sauf si un agent pilote mon écran ; les applis mises en pause capot fermé (Slack, WhatsApp et Discord par défaut) ; et les seuils de batterie ;
- qu'il vaut mieux faire une première session courte, capot ouvert, pour voir comment ça marche ;
- comment tout désinstaller : cd ~/Insomnia && ./scripts/uninstall.sh (il retire l'appli, l'agent de secours et la règle sudo).
```

Ce qui va se passer : l'IA vérifie le Mac, télécharge la version 0.2.0 et contrôle qu'elle a bien le code relu ; elle explique ce que l'installation ajoute, et attend l'OK de l'utilisateur ; elle donne une seule ligne à coller dans le Terminal : l'appli se compile, puis le mot de passe est demandé une fois (les caractères ne s'affichent pas quand on le tape, c'est normal) ; macOS peut afficher une notification d'élément ajouté en arrière-plan : c'est l'agent de secours d'Insomnia, le laisser activé.

## Étape 2 — Lancer une session

1. **Cliquer sur l'œil**, en haut à droite de l'écran, et choisir une durée. Par défaut, trois petites cases (jours, heures, minutes) ; en style « Popover » (Settings, puis General, puis Menu bar), des boutons de durée s'affichent.
2. **Le minuteur s'affiche à côté de l'œil.** On peut fermer le capot : l'agent continue. Le rouvrir n'arrête pas la session.
3. **Pour ajouter du temps**, cliquer sur l'œil (+30m, +1h, ou Custom). Une session dure 30 jours au plus.
4. **Pour arrêter avant la fin**, garder le bouton appuyé sur la croix (« Hold to end the session »). En style par défaut, clic droit sur l'œil, puis End session.
5. **À la fin du minuteur**, si le capot est fermé, le Mac se met en veille tout seul. Sinon, il reprend ses réglages habituels.

**L'agent peut aussi lancer la session lui-même.** L'appli doit être ouverte (l'œil est dans la barre des menus). Exemple à donner à l'agent :

```text
Avant de commencer, lance une session Insomnia de 3 heures avec la commande ~/Applications/Insomnia.app/Contents/MacOS/Insomnia --session start 10800. Quand tu as fini la tâche, termine-la avec la même commande et --session end.
```

Le nombre, c'est la durée en secondes (3 heures = 10 800). Avec `--session status`, il dit le temps qui reste ; avec `--session extend 3600`, il ajoute une heure.

## Étape 3 — Les bons réglages

Clic droit sur l'œil, puis Settings (en style « Popover », un simple clic sur l'œil suffit). L'appli est en anglais.

| Réglage | Conseil |
|---|---|
| **When the lid closes → Lock the screen** | **L'activer.** Quand le capot se ferme, l'écran se verrouille et le mot de passe est demandé à l'ouverture. Les agents dans le terminal et dans le navigateur continuent. Seul un agent qui pilote l'écran (le « computer use ») attend la reconnexion. Ce réglage est désactivé au départ : quelqu'un qui ouvre le Mac pendant une session tombe sur la session ouverte. |
| **Apps → Freeze when lid closes** | Slack, WhatsApp et Discord sont mis en pause capot fermé ; tout le reste continue. On peut ajouter une appli gourmande dont on n'a pas besoin. Jamais le terminal ni l'agent. |
| **Battery** | Au départ : économie d'énergie sous 40 %, fin de la session sous 10 % (sur batterie). Les garder. |
| **Protect against overheating** | Laisser activé : économie d'énergie si le Mac chauffe fort, fin de la session s'il chauffe trop. |
| **General → Keep the screen on and unlocked** | Laisser désactivé, sauf si un agent pilote l'écran pendant l'absence : sinon l'écran se verrouille et l'agent s'arrête. Dans ce cas, n'importe qui peut ouvrir le Mac déverrouillé. |
| **If Wi-Fi drops → Join an iPhone hotspot** | En option. Sur l'iPhone, donner un nom unique au partage de connexion (Insomnia rejoint le premier réseau qui porte ce nom, sans vérifier qu'il est protégé). Sur le Mac, « Ask to join hotspots » doit être sur « Automatiquement ». Dans Insomnia, taper le nom du partage et son mot de passe (rangé dans le trousseau). macOS demande l'accès à la localisation pour lire les noms des réseaux Wi-Fi ; Insomnia ne lit jamais la position. |

## Précautions

- **Jamais dans un sac fermé.** Le projet l'écrit en gras en haut de sa page : poser le Mac sur une surface dure et aérée. Capot fermé et en pleine tâche, il chauffe.
- **Brancher le Mac pour les longues tâches.** Sur batterie, la session s'arrête sous 10 %.
- **Choisir une durée réaliste.** Les garde-fous de batterie et de chaleur ne marchent que si l'appli tourne. Si elle plante, le Mac reste éveillé jusqu'à l'heure de fin prévue. Ensuite, l'agent de secours remet tout comme avant.
- **La règle sudo reste tant que l'utilisateur n'a pas désinstallé.** N'importe quelle appli lancée sous son compte peut s'en servir pour couper la mise en veille ou le mode économie d'énergie, sans mot de passe. Ça ne touche qu'à ces deux réglages, mais désinstaller Insomnia quand on n'en a plus besoin. Le développeur prépare une version qui redemande le mot de passe à chaque session (pas encore sortie le 19/11/2026).
- **Capot fermé, le micro intégré est coupé.** C'est matériel, sur les Mac à puce Apple : pour une visio capot fermé, il faut des AirPods ou un micro externe.
- **Navigateur capot fermé :** Chrome, Arc et Comet ralentissent les fenêtres cachées, donc toutes, capot fermé. Le menu de l'œil propose de relancer le navigateur sans ce frein (« Relaunch … unthrottled »). Il demande avant, car il ferme le navigateur : les onglets ne reviennent que s'il les rouvre au démarrage.

## Tout désinstaller

Dans le Terminal :

```bash
cd ~/Insomnia && ./scripts/uninstall.sh
```

Il arrête la session en cours, puis retire l'appli, l'agent de secours et la règle sudo. Il redemande le mot de passe. Pour effacer aussi les réglages et les journaux, ajouter `--purge` à la fin de la commande. Ensuite, supprimer le dossier `Insomnia` du dossier personnel.

## Questions rapides

- **C'est gratuit ?** Oui, open source (licence MIT), sans abonnement. Seule l'installation passe par l'abonnement Claude ou ChatGPT, le temps de quelques messages.
- **C'est sûr ?** Le guide Loucash a relu le code le 09/11/2026, puis tout ce qui a changé dans la version 0.2.0 le 19/11. L'appli n'envoie rien sur Internet : pas de statistiques, pas de mise à jour automatique, aucune bibliothèque extérieure. Seul le bouton « Check for updates » interroge GitHub, quand on clique dessus, et il n'installe rien. Les points d'attention sont dans « Précautions ».
- **Pourquoi la version 0.2.0, et pas la toute dernière ?** Parce que c'est celle qui a été relue. Le prompt vérifie même que le code téléchargé est exactement celui-là. Pour savoir si une version plus récente existe : Settings, puis General, puis « Check for updates ». Avant de mettre à jour, demander à l'agent de lire ce qui a changé.
- **Ça marche avec Codex et Cursor ?** Oui. Insomnia ne met en pause que les applis de sa liste (Slack, WhatsApp et Discord au départ). Le terminal, Claude, Codex, Cursor et le reste continuent de tourner.
- **Et sur un Mac Intel ?** Non : Insomnia est fait pour les Mac à puce Apple. Sur Intel, le développeur dit que ce n'est pas testé.

## Critères de réussite

- L'utilisateur sait si son Mac est compatible avant toute installation (macOS 26+, puce Apple, Swift 6.2+).
- Le code téléchargé est vérifié (version 0.2.0, commit 7b0044960446a3e280c682eed57a3ef53f86e6ff).
- L'utilisateur a compris ce que l'installation ajoute (appli, agent de secours, règle sudo) et a donné son OK avant.
- L'utilisateur n'a jamais tapé son mot de passe à la place de l'IA, et l'IA n'a jamais lancé sudo elle-même.
- Une session peut être lancée, prolongée, arrêtée et désinstallée proprement.
