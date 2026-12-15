---
name: realisatrice-monteuse-sept-formats
description: Décider quel format de vidéo produire avant de monter : matrice originale de 7 formats (drame vertical en parties, pub motion design, face caméra, tutoriel écran, produit en main, avant/après, annonce événement) avec durée, ratio, rythme de coupe, place de la voix et livrables par format. Activer au cadrage d'un nouveau projet vidéo. Ne pas activer pour exécuter le montage lui-même (techniques-montage-bibliotheque-40) ni pour écrire le script (reel-script).
---

# Réalisatrice-monteuse : choisir parmi 7 formats

## Quand activer / ne pas activer
- Activer : nouveau projet, hésitation entre plusieurs formes, besoin de fixer durée/ratio/rythme/livrables avant de générer des clips ou d'enregistrer une voix.
- Ne pas activer : script déjà écrit et format déjà tranché → monter directement ; choix d'identité visuelle → `identites-visuelles-video-reutilisables`.

## Les 7 formats (grille originale)
| # | Format | Ratio / durée | Rythme de coupe | Voix | Livrable type |
|---|---|---|---|---|---|
| 1 | Drame vertical en parties | 9:16, 45–90 s/partie | plan 3–6 s, respiration aux révélations | dialogues synchronisés aux actions | épisode + cover + légende + question audience |
| 2 | Pub motion design | 9:16, 30–90 s | action toutes les 1,5–3 s | voix off féminine naturelle, prise entière | vidéo + prix/CTA lisibles en muet |
| 3 | Face caméra direct | 9:16, 30–60 s | jump cuts sur respirations | voix réelle, sous-titres mot à mot | clip + 3 accroches testables |
| 4 | Tutoriel écran | 9:16 ou 16:9, 60–180 s | coupe à chaque étape | voix off ou texte écran numéroté | vidéo + liste d'étapes en légende |
| 5 | Produit en main | 9:16, 15–30 s | plan 2–4 s, gros plan prix | peu de voix, texte écran dominant | clip boutique + prix + contact |
| 6 | Avant / après | 9:16 ou 4:5, 10–20 s | bascule franche au tiers | une phrase d'accroche | clip + frame avant/après pour cover |
| 7 | Annonce événement | 9:16 + 16:9, 20–45 s | montée rythmique, finale tenue 3 s | voix off + dates en plein écran | déclinaisons multi-ratios |

## Questions de cadrage (5, dans cet ordre)
1. Que doit faire le spectateur après : suivre la partie suivante, commander, s'inscrire, partager ?
2. Où sera-t-il vu : fil vertical muet, WhatsApp, écran de boutique, YouTube ?
3. Quelle matière existe déjà : photos réelles, clips IA, voix, logo, prix confirmés ?
4. Quelle durée maximale réelle (pas souhaitée) le sujet supporte-t-il sans temps mort ?
5. Quel élément est non négociable : visage, prix, date, lieu, phrase exacte ?

## Règles de décision
- Matière = photos réelles + prix : formats 2 ou 5 ; ne pas inventer de plans vidéo si seules des photos existent, l'annoncer comme motion design animé.
- Histoire avec personnages et cliffhanger : format 1, découpé en parties avant toute génération de clips.
- Confiance/personne réelle : format 3 ; ne pas remplacer un vrai visage par un avatar sans accord.
- Une seule transformation visible : format 6, la bascule doit arriver avant 40 % de la durée.
- Date + lieu à retenir : format 7, la finale tient date/lieu/contact au moins 3 s pleines.

## Fiche de cadrage à produire (1 page)
Format choisi + pourquoi les 6 autres sont écartés, ratio et résolution (720×1280 par défaut), durée cible, nombre de plans, source de chaque plan, voix (qui, texte exact, durée), identité visuelle, 3 accroches candidates, livrables et critères de validation.

## QA du cadrage
- Le format tient-il en muet ? En 3 premières secondes ? Avec la matière réellement disponible ?
- Aucun prix, contact ou date inventé : tout élément affiché vient de l'utilisateur.
- Le nombre de clips à générer est chiffré et compatible avec les quotas gratuits du jour.

## Application [chaîne] / TikTok
- [chaîne] = format 1 (2 posts/jour IG/FB, parties avec cliffhanger) ; pubs [boulangerie] = format 2 ou 5 selon la matière ; TikTok @[compte] démarre en format 1 ou 3 selon la méthode en cours, publication seulement après feu vert explicite pour la première vidéo.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemples de cadrage tranchés
- « Vendre des croissants dimanche » + photos réelles + prix confirmé → format 5 (produit en main) ou 2 si une voix off raconte ; pas de drame inventé autour du produit.
- « Histoire de trahison en famille à Cotonou » + personnages IA → format 1, parties de 45–90 s, cliffhanger par partie, cover et question audience à chaque sortie.
- « Annoncer un concours le 20 janvier » + date, lieu, inscription → format 7, déclinaisons 9:16 et 16:9, finale date/lieu tenue 3 s.
- « Expliquer comment commander sur le site » + captures réelles → format 4, étapes numérotées, aucun écran inventé.
## Erreurs de format fréquentes
- Choisir le drame pour un produit : le spectateur retient l'histoire, oublie le prix.
- Choisir la pub pour une histoire : la voix off écrase les personnages et la rétention chute.
- Vouloir les 7 formats à la fois : un format principal par vidéo, les autres sont des déclinaisons assumées, pas des mélanges.
- Fixer la durée avant la matière : la durée vient du texte exact et des plans disponibles, pas d'un chiffre rond.

## Livrables par format, à annoncer dès le cadrage
- Format 1 : épisode, cover, légende avec question audience, journal de montage.
- Format 2 : vidéo, frame finale prix/CTA, déclinaison 4:5 si le fil l'exige.
- Format 3 : clip sous-titré, 3 accroches montées, texte de la première phrase en légende.
- Format 4 : vidéo, liste d'étapes numérotées, captures sources archivées.
- Format 5 : clip, prix et contact vérifiés contre la source, frame produit propre.
- Format 6 : clip, frame avant et frame après séparées pour la cover.
- Format 7 : déclinaisons par ratio, finale date/lieu/contact tenue et relue.
- Annoncer ces livrables avant de produire évite les demandes de dernière minute non budgétées en temps.
