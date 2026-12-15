---
name: trois-accroches-par-clip
description: Monter trois variantes d'ouverture du même clip vertical (question, révélation, image choc) partageant le même corps de vidéo, nommées et prêtes à comparer en publication, au lieu d'une seule accroche écrite. Activer quand un clip doit tester son ouverture. Ne pas activer pour rédiger des accroches texte seules (hook-generator, viral-hooks) ni pour changer tout le script.
---

# Trois accroches montées par clip

## Quand activer / ne pas activer
- Activer : clip terminé ou presque, ouverture incertaine, volonté de comparer 3 entrées réelles en publication ou en relecture.
- Ne pas activer : recherche d'idées d'accroches sans montage → `hook-generator` / `viral-hooks` ; refonte complète du script → `reel-script`.

## Les 3 familles d'accroche (une variante par famille)
1. Question directe : la question que le spectateur se pose, ≤ 8 mots parlés en ≤ 3 s. Ex. forme : « Et si ta propre sœur te trahissait ? »
2. Révélation avancée : montrer d'abord un fragment de la fin (image ou phrase), puis revenir au début — la révélation complète reste à la fin.
3. Image choc + silence : le plan le plus fort en premier, 0,5–1 s sans voix, puis la première réplique.

## Méthode de montage
1. Verrouiller le corps du clip (tout après la seconde 3) : un seul fichier maître, jamais trois montages divergents.
2. Produire trois ouvertures de 2–4 s : réutiliser des plans existants (recadrage, ordre, carton) avant de générer quoi que ce soit de nouveau.
3. Assembler chaque variante : `ffmpeg -f concat -safe 0 -i liste-A.txt -c copy clip-A.mp4` si mêmes codecs, sinon ré-encodage unique 720×1280.
4. Nommer sans ambiguïté : `episode03-accroche-A-question.mp4`, `-B-revelation`, `-C-image-choc`, avec la phrase d'accroche exacte dans un fichier `accroches.md`.
5. Cover assortie à chaque variante : frame expressive de l'ouverture + texte 2–5 mots, même identité visuelle.

## Critères de choix (grille /10 par variante)
- Compréhension en muet en 3 s : /3. Émotion immédiate : /3. Promesse tenue par la suite : /2. Différence réelle avec les deux autres : /2.
- Éliminer toute accroche qui promet ce que le clip ne montre pas : la rétention gagnée se reperd en commentaires.

## Publication et mesure
- Ne publier qu'une variante par plateforme et par créneau ; noter laquelle, quand, et les vues/rétention à 24 h dans le journal de publication.
- Créneaux observés sur le compte IG de l'utilisateur : 9–11 h et 15–17 h plus forts, 18–20 h plus faible — ne pas tester une accroche dans le créneau faible puis conclure qu'elle est mauvaise.
- Une accroche gagnante devient le modèle par défaut de la série jusqu'à preuve contraire sur 3 épisodes.

## QA
- Les 3 variantes ont même durée totale à ±1 s, même niveau audio, même identité visuelle.
- Aucune variante ne révèle la fin complète ; la révélation reste à la fin du corps du clip.

## Application [chaîne] / TikTok
- Chaque partie des [chaîne] sort avec ses 3 ouvertures montées ; on publie la meilleure notée, les deux autres restent en réserve pour un repost. TikTok : première vidéo seulement après feu vert explicite, accroche validée avec la légende et les réglages.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple complet sur une partie d'épisode
- Corps verrouillé : 62 s, révélation à 55 s, cliffhanger à 60 s.
- A question : « Sa propre sœur l'a trahie ? » parlé sur le visage en larmes, 2,6 s.
- B révélation : fragment de la lettre déchirée à 55 s montré 2 s sans contexte, retour au début.
- C image choc : la porte qui claque, silence 0,8 s, première réplique ensuite.
- Notes grille : A = 8/10, B = 9/10, C = 6/10 (image forte mais promesse floue) → publier B, garder A en réserve.
## Discipline de test
- Une seule variable change entre variantes : l'ouverture. Même corps, même légende de base, même créneau comparable.
- Noter vues, rétention moyenne et commentaires à 24 h pour la variante publiée ; sans ces chiffres, aucun « ça marche mieux » n'est affirmé.
- Trois épisodes gagnés par la même famille d'accroche = modèle par défaut de la série, jusqu'à un échec documenté.
- Ne jamais publier les trois variantes le même jour sur le même compte : l'audience voit un doublon, pas un test.

## Fichier accroches.md, contenu minimal
- Phrase exacte de chaque accroche, famille, durée mesurée, note de grille détaillée.
- Variante publiée : plateforme, date, heure, créneau, vues et rétention à 24 h.
- Décision : modèle retenu pour la série ou nouveau test à prévoir, avec la raison chiffrée.
- Ce fichier voyage avec le dossier de l'épisode ; sans lui, le test suivant repart de zéro.
## Quand ne pas tester
- Clip déjà validé par l'utilisateur dans sa forme : ne pas rouvrir l'ouverture sans raison.
- Sujet d'annonce officielle : une seule ouverture claire vaut mieux que trois variantes.
- Manque de temps avant le créneau de publication : publier la meilleure notée, tester sur l'épisode suivant.
