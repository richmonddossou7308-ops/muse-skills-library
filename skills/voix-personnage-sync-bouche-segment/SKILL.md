---
name: voix-personnage-sync-bouche-segment
description: "Activer quand la bouche d'un personnage animé doit suivre sa réplique segment par segment, avec choix entre dialogue inclus, animation faciale locale ou plan d'écoute. Ne pas activer pour une voix off sans personnage visible ni pour cloner une voix. Voisines : cartoon-3d-character-lip-sync, voiceover-whole-take-sync-clips, conversion-voix-consentie-choix."
---

# Synchronisation bouche d'un personnage par segment

## Niveau de promesse honnête
La synchronisation au phonème exact n'est pas disponible gratuitement
de façon fiable sur cette machine. Le niveau livrable est le segment :
la bouche s'ouvre sur le début de la réplique, bouge pendant qu'elle
dure, se ferme à sa fin, avec des ouvertures plus marquées sur les
voyelles accentuées. Dire ce niveau clairement plutôt que promettre
un lip-sync parfait.

## Ordre de préférence des méthodes
1. Dialogue inclus dans la génération image-to-video : la réplique
   est donnée à l'outil, bouche et geste naissent ensemble.
2. Animation faciale locale type LivePortrait sur image de base,
   seulement après test CPU concluant et mémoire suffisante ; un
   test qui sature la RAM se reporte, il ne se force pas.
3. Déformation cartoon locale type TPS OpenCV : bouche dessinée
   pilotée par l'enveloppe sonore du segment, style assumé.
4. Plan d'écoute ou hors champ : l'interlocuteur réagit pendant que
   la voix parle, aucun mensonge visuel.
5. Dos, profil lointain ou mains : la bouche n'est pas le sujet.

## Pilotage par le son, méthode locale
- Extraire l'enveloppe d'amplitude du segment voix, lissée sur
  environ 80 ms pour éviter les tremblements.
- Mapper l'amplitude sur trois états de bouche : fermée, entrouverte,
  ouverte ; les consonnes fermées du français comme p, b, m forcent
  un retour bref à l'état fermé quand la transcription les place.
- Fermer la bouche sur chaque silence de plus de 0,2 s, sans
  exception : une bouche qui bouge dans le vide détruit la scène.
- Garder la tête et les yeux vivants : clignements, léger mouvement,
  sinon la bouche synchronisée sur un visage figé paraît fausse.

## Contrôles image par image
- Première image du segment : bouche encore fermée ou en train de
  s'ouvrir, pas déjà grande ouverte.
- Milieu de réplique accentuée : ouverture visible.
- Dernière image : bouche refermée, expression cohérente avec la
  fin de la phrase.
- Aucun flou de bouche, aucun dédoublement de lèvres, dents non
  déformées ; un défaut visible fait rejeter le plan.

## Cas particuliers
- Deux personnages à l'écran : seul celui qui parle bouge la bouche,
  l'autre écoute ; vérifier plan par plan, c'est l'erreur la plus
  fréquente des générations automatiques.
- Cri, rire ou pleur : l'expression prime, la précision des lèvres
  passe au second plan, mais le début et la fin restent calés.
- Réplique très courte, moins d'une seconde : plan d'écoute souvent
  plus propre qu'une bouche animée en catastrophe.

## Rapport de livraison
Indiquer la méthode utilisée par plan et le niveau réel obtenu :
dialogue inclus, segment piloté, ou hors champ. Ne jamais écrire
« bouche synchronisée » sans préciser à quel niveau.

## Réglages de départ à tester
Commencer avec un seuil de silence bas, une ouverture maximale
modérée et un lissage court, puis regarder le résultat à vitesse
réelle avant de toucher aux chiffres. Un réglage qui semble bon
image par image peut paraître mécanique en lecture continue.
## Test d'acceptation rapide
Montrer trois segments, une phrase calme, une phrase accentuée,
un silence entre deux phrases. Si la bouche bouge pendant le
silence ou reste fermée sur la phrase accentuée, le réglage est
refusé et on retombe sur le plan d'écoute pour ce personnage.
## Conservation des réglages
Noter les réglages retenus par personnage dans sa fiche de bible
de style, pour garder la même bouche d'un épisode à l'autre.
