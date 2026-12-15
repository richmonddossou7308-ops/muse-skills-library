---
name: regie-pipeline-episodes-fichiers-etats
description: "Activer pour organiser la production d'épisodes en dossiers et états suivis : idée, script, voix, clips, montage, validation, publié. Ne pas activer pour un tableau de bord commercial ni pour publier directement. Voisines : tableau-bord-production-2-posts-jour, journal-production-reprise-sans-refaire, short-form-pipeline."
---

# Régie pipeline d'épisodes, fichiers et états

## États d'un épisode
idee, script, voix, plans, clips, montage, validation, pret,
publie, archive. Un épisode a exactement un état à la fois, écrit
dans son fichier de suivi, jamais deviné depuis le nom d'un dossier.

## Arborescence par épisode
- 00-suivi.md : état, dates, plateforme, feu vert requis ou obtenu.
- 01-script.md : texte exact validé, accroche, cliffhanger, légende.
- 02-voix/ : prise entière, transcription horodatée, table voix.
- 03-plans.md : fiches plans, images de base, prompts, statuts.
- 04-clips/ : clips générés nommés par plan_id, rejets séparés.
- 05-montage/ : projet, exports intermédiaires, rapport de niveaux.
- 06-final/ : fichier livrable unique, cover, légende finale.
- 07-publication.md : liens publiés, heure, chiffres relevés.

## Règles de nommage
Le plan_id ne change jamais ; un clip régénéré prend un suffixe de
version, l'ancien part dans les rejets avec son motif. Le fichier
final porte série, partie et version, par exemple
histoires-[nom]-p03-v2-720x1280.mp4.

## Transitions d'état, conditions
- script vers voix : texte relu, durée estimée compatible.
- voix vers plans : transcription horodatée et table voix complète.
- plans vers clips : chaque plan a image de base et prompt.
- clips vers montage : aucun plan manquant sans repli décidé.
- montage vers validation : QA identité passée, réserves écrites.
- validation vers pret : feu vert selon la plateforme, TikTok
  toujours explicite, [boulangerie] jamais sans accord nommé.
- pret vers publie : lien réel vérifié après publication, pas
  seulement « envoyé ».

## Vue d'ensemble
Un fichier index liste tous les épisodes, leur état, le prochain
geste à faire et le bloqueur éventuel : quota d'outil, crédits
voix, validation en attente, photo manquante. La régie répond en
un coup d'œil à : qu'est-ce qui peut partir aujourd'hui ?

## Hygiène
Les rejets et intermédiaires lourds se purgent après publication
confirmée, en gardant script, voix, table voix et fichier final.
Rien de publié ne dépend d'un fichier temporaire.

## Index, exemple de ligne
P03, état clips, 9 plans sur 12 générés, bloqueur quota outil
du jour, prochain geste générer P03-10 en repli, créneau visé
demain matin, feu vert plateforme non requis pour IG et FB.
## Règle d'or de la régie
Si l'état écrit et le contenu du dossier se contredisent, le
dossier gagne et l'état se corrige immédiatement. La régie sert
à dire la vérité de la production, pas à embellir l'avancement.

## Sauvegarde de la régie
L'index et les fichiers de suivi sont légers : ils se copient
avec le dossier de la série à chaque sauvegarde. Perdre les
clips coûte des quotas, perdre la régie coûte la mémoire de
toutes les décisions déjà prises sur la série entière.
