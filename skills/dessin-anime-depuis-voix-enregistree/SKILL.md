---
name: dessin-anime-depuis-voix-enregistree
description: "Activer quand un épisode animé vertical part d'une prise de voix déjà enregistrée ou dictée et qu'il faut en tirer scènes, images de base et animation synchronisée. Ne pas activer pour écrire le scénario seul, choisir une voix TTS, ni pour un cartoon dessiné en code SVG. Voisines : cartoon-shorts, voiceover-whole-take-sync-clips, decoupage-voix-en-scenes-5s."
---

# Dessin animé depuis une voix enregistrée

## Principe
La voix est la partition, l'image suit. On ne réécrit pas la prise pour
coller aux clips disponibles : on découpe l'épisode d'après ce qui est
réellement dit, au moment où c'est dit. C'est l'inverse du montage
classique et c'est ce qui évite les répliques qui démarrent sur un
personnage encore immobile.

## Entrées exigées
- Fichier voix propre : wav ou mp3, une seule prise continue par scène,
  sans musique de fond, niveau homogène.
- Qui parle à chaque réplique : nom du personnage, pas seulement « voix 1 ».
- Identité visuelle de référence : image de base de chaque personnage,
  lieu réel photographié quand le décor est un lieu réel de Cotonou.
- Format cible : 720×1280, durée visée, plateforme de destination.

## Pipeline
1. Nettoyer la prise : suppression du bruit léger, normalisation,
   silences ramenés à 0,15–0,3 s entre phrases. Ne jamais découper
   mot à mot, la voix deviendrait bégayante.
2. Transcrire localement avec Whisper pour obtenir les instants de
   début et de fin de chaque segment parlé.
3. Construire la table voix : segment, personnage, texte exact,
   début, fin, émotion, action visible attendue.
4. Transformer chaque segment en plan : cadrage, décor, geste qui
   démarre sur le premier mot accentué, sortie de plan sur la fin
   de la réplique.
5. Générer ou choisir l'image de base de chaque plan, personnage
   reconnaissable d'un plan à l'autre, même tenue dans une même scène.
6. Animer en image-to-video par clips courts, environ 5 s, dialogue
   inclus quand l'outil le permet ; sinon bouche fermée et plan
   d'écoute plutôt qu'une bouche qui bouge au hasard.
7. Assembler sur la table voix : le geste commence avec la réplique,
   le changement de lieu se fait sur une pause ou un carton de
   transition explicite, jamais par téléportation.
8. Ajouter musique douce sous la voix, ducking, puis loudnorm final
   autour de -14 LUFS, pic sous -1 dB.
9. Extraire des images de contrôle aux instants de début de chaque
   réplique et vérifier personnage, décor et lisibilité.

## Table voix, format minimal
Colonnes : id, debut_s, fin_s, personnage, texte, emotion, plan,
decor, geste_declencheur, statut_clip. Un segment sans plan assigné
bloque le montage, il ne se « casera » pas tout seul.

## Règles de cohérence
- Un personnage garde visage, coiffure et tenue dans toute une scène.
- [nom] reste sans barbe, visage glabre, dans chaque prompt et chaque
  contrôle d'image.
- Un lieu réel se trace depuis une photo réelle du lieu, jamais
  inventé de mémoire.
- Si la voix dit un objet, un prix ou un nom, l'élément est visible
  au moment où il est prononcé, ni avant ni après.
- Texte à l'écran : répliques clés seulement, trois mots maximum,
  contenu dans son panneau, sans débordement.

## Repli quand l'animation échoue
- Outil gratuit épuisé ou filigrané : passer au suivant de la chaîne
  sans payer et sans livrer de filigrane.
- Clip refusé : plan d'écoute, dos, profil, mains ou décor en
  mouvement, avec la voix en hors champ assumé.
- Ken Burns seulement en dernier recours, signalé honnêtement dans
  le rapport de livraison, jamais présenté comme vraie vidéo.

## Contrôle avant livraison
- Écoute complète sans regarder : l'histoire se comprend.
- Visionnage muet : accroche lisible en trois secondes, cliffhanger
  visible, question d'audience présente.
- Durée, résolution 720p et taille de fichier mesurées, pas estimées.
- Aucun filigrane, aucun visage étranger, aucune barbe apparue.
