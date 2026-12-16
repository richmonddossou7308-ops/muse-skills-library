---
name: personnalisation-windows-reversible-sans-injection
description: Évaluer et tester prudemment une couche de personnalisation Windows 11 réversible sans injection (dock, notch, overlay verre dépoli, animations, centre de contrôle, Alt+Tab/search maison, curseurs) comme FluidWin : licence, signature, hooks clavier/souris, presse-papiers et notifications sensibles, stabilité Explorer/jeux plein écran, sortie d'urgence et retour à l'état initial. Use when the user sends a Windows customization/overlay tool or asks to make Windows look like macOS/glass. Not for debloat/optimizer scripts (optimisation-windows-prudente, lecture-critique-scripts-debloat-generes), not for Windows Server hardening, never download or run the binary on Linux or without the owner's go-ahead on his own PC.
---

# Personnalisation Windows réversible sans injection

Skill originale. Contexte déclencheur : FluidWin
(github.com/clooudfn/FluidWin), vérifié le 15 déc. 2026 :
MIT, créé le 2 nov. 2026, 185 commits, 312 étoiles, 14 releases,
version 1.6.1, 2.0 annoncée, C++, projet assisté par IA
(Claude Code) assumé par l'auteur, « early version » testée sur
son PC. Portable ZIP, sans droits admin annoncés, sans
modification des fichiers système, sans injection, binaire
**non signé** (SmartScreen attendu, dit dans le README), réseau
annoncé : météo/recherche de ville Open-Meteo, flux news
(ANSA/BBC/Guardian/Al Jazeera), vérification de mise à jour
GitHub au démarrage. Sortie d'urgence Ctrl+Alt+Shift+F12 via
processus séparé ; fermeture/crash/Task Manager restaurent
barre des tâches, animations, Snap, curseurs — sauf les
bandeaux de notification Windows si l'option notifications
FluidWin était activée (relus à la connexion suivante).

## Lire les promesses comme un ingénieur

« Sans admin, sans injection, sans toucher aux fichiers
système » est cohérent avec une couche overlay : fenêtres
topmost transparentes, masquage de la barre des tâches,
réservation d'espace écran, animations par capture/redessin.
Mais un tel outil doit forcément, pour fonctionner :

- installer des **hooks clavier/souris bas niveau** ou des
  raccourcis globaux (Win+Tab, Alt+Tab, Win+Z, snapping) :
  techniquement proche d'un keylogger, même si l'intention
  est légitime ; un antivirus peut le signaler ;
- observer les fenêtres des autres applications (titres,
  aperçus live, badges de notification) : métadonnées
  sensibles, surtout messageries et travail ;
- lire l'**historique du presse-papiers** : mots de passe,
  codes, adresses copiés y transitent ; vérifier stockage
  local ou mémoire seule, effacement, exclusion des
  contenus marqués sensibles ;
- intercepter notifications, micro/caméra, Wi-Fi/Bluetooth,
  volume par application : surface large, à activer
  fonction par fonction, jamais tout d'un coup ;
- se mettre à jour tout seul : n'accepter que la source
  officielle, vérifier que le téléchargement vient du dépôt
  et que l'empreinte publiée correspond quand elle existe.

Aucune de ces capacités n'est une preuve de malveillance ;
toutes exigent source officielle, code public relu ou
réputation, et activation progressive.

## Avant le premier lancement (sur le PC du propriétaire)

- [ ] Windows 11 confirmé (ces couches sont rarement
      compatibles Windows 10), build notée, portable sur
      secteur, sauvegarde des fichiers importants faite.
- [ ] Point de restauration créé même si l'outil se dit
      portable : curseurs, notifications et réglages
      d'accessibilité peuvent survivre à une fermeture.
- [ ] ZIP téléchargé uniquement depuis les Releases du
      dépôt officiel, jamais un miroir « gratuit » ;
      empreinte SHA-256 comparée si publiée.
- [ ] SmartScreen « Windows a protégé votre PC » : attendu
      pour un binaire non signé, mais c'est un signal à
      vérifier (source, date, réputation), pas un réflexe
      « Exécuter quand même » sur n'importe quel fichier.
- [ ] Noter l'état initial : barre des tâches, curseurs,
      notifications, animations, Snap, raccourcis.

## Test progressif, une fonction à la fois

1. Lancer, ne rien activer d'autre, vérifier dock/notch,
   puis **fermer et prouver le retour à l'état initial**
   avant tout usage quotidien.
2. Tester la sortie d'urgence documentée et la fermeture
   via le Gestionnaire des tâches : la barre des tâches
   doit revenir dans les deux cas.
3. Activer ensuite, séparément : animations de fenêtres,
   recherche/Alt+Tab maison, centre de contrôle,
   presse-papiers (en dernier, données sensibles),
   notifications maison, curseurs personnalisés.
4. Tester les cas qui cassent : jeu ou vidéo plein écran,
   présentation/projecteur, deux écrans de fréquences
   différentes, mise à l'échelle 125/150 %, applications
   lancées en administrateur (souvent non manipulables
   sans élévation), Explorer qui redémarre.
5. Mesurer l'impact : CPU/GPU au repos et en animation,
   RAM, autonomie sur batterie ; un overlay verre dépoli
   permanent peut coûter cher sur un portable modeste.
6. Après chaque mise à jour Windows, retester avant de
   laisser l'outil au démarrage automatique.

## Signaux d'arrêt

- Demande de droits admin non expliquée, désactivation de
  Defender/antivirus exigée, téléchargement hors dépôt
  officiel, télémétrie non documentée, presse-papiers
  envoyé sur un serveur, aucun moyen de sortie propre.
- Barre des tâches absente après fermeture, fenêtres
  invisibles/transparentes persistantes, raccourcis
  Windows cassés : sortie d'urgence, redémarrage,
  désactivation du démarrage auto, puis seulement diagnostic.
- Projet très jeune (semaines), auteur unique, code
  majoritairement généré par IA : utilisable en test
  réversible, pas comme fondation critique du poste de
  travail sans recul.

## Voisines

- `optimisation-windows-prudente` : performance, services,
  bloatware, optimizerDuck — pas l'apparence.
- `lecture-critique-scripts-debloat-generes` : scripts
  système générés dans le navigateur (Debloat.net).
- `windows-hardening` : durcissement serveur/conformité.
- `liquid-glass-design` : esthétique verre dépoli pour
  sites/apps, pas couche système Windows.
