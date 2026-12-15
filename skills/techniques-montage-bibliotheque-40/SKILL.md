---
name: techniques-montage-bibliotheque-40
description: Catalogue original de 40 techniques de montage nommées (coupe franche, match cut, J/L-cut, cutaway, raccord regard, montage parallèle, etc.) avec effet recherché, conditions d'usage, pièges et réalisation ffmpeg/Remotion. Activer pour choisir comment enchaîner des plans ou débloquer une transition. Ne pas activer pour le cadrage du format (realisatrice-monteuse-sept-formats) ni pour des effets de motion design décoratifs sans fonction narrative.
---

# Bibliothèque de 40 techniques de montage

## Quand activer / ne pas activer
- Activer : deux plans à enchaîner, transition qui sonne faux, scène à dynamiser ou à ralentir, défaut de clip IA à masquer.
- Ne pas activer : choix du format global, écriture du script, effets gratuits sans raison narrative.

## Les 40 techniques (effet → quand l'utiliser)
### Raccords de base
1. Coupe franche : netteté, rythme — défaut sain des drames verticaux.
2. J-cut : la voix du plan suivant démarre avant l'image — annonce, appel, souvenir.
3. L-cut : la voix continue sur le plan suivant — réaction pendant qu'on parle.
4. Raccord regard : on coupe vers ce que le personnage voit — révélation d'objet/personne.
5. Raccord mouvement : couper pendant un geste, reprendre le geste au plan suivant — fluidité.
6. Match cut forme : même forme/cadrage entre deux plans — passage de lieu ou de temps élégant.
7. Match cut son : même son relie deux scènes — téléphone, porte, foule.
8. Cutaway : plan de réaction/détail qui masque une coupe dans le plan principal — cacher un défaut IA.
9. Insert gros plan : main, lettre, prix, écran — information que le plan large ne montre pas.
10. Plan de réaction tenu : laisser le visage encaisser — après une révélation, 1,5–3 s sans coupe.
### Temps et structure
11. Ellipse franche : sauter des heures/jours avec carton « Plus tard… » — jamais de saut de lieu inexpliqué.
12. Montage parallèle : deux actions alternées qui convergent — poursuite, rendez-vous manqué.
13. Flash-back teinté : passé marqué par couleur/cadre — un seul marqueur, constant.
14. Boucle finale : la dernière image répond à la première — replay et mémorisation.
15. Accélération progressive : plans de plus en plus courts — montée de tension avant révélation.
16. Ralentissement dramatique : plans de plus en plus longs — deuil, décision, attente.
17. Répétition variée : même geste 3 fois, 3e fois différent — humour ou obsession.
18. Fausse piste visuelle : montrer ce que le personnage croit, puis la réalité — trahison, secret.
19. Révélation retardée : garder l'information clé pour la fin (structure HPC) — rétention.
20. Cliffhanger image : couper sur un geste inachevé ou une porte qui s'ouvre — partie suivante.
### Rythme et énergie
21. Jump cut assumé : même cadrage, temps compressé — face caméra, tutoriel.
22. Coupe sur le temps musical : couper sur les temps forts mesurés — pub, concert, produit.
23. Respiration tenue : silence + plan fixe 0,6–1,2 s — avant une phrase qui compte.
24. Rafale de détails : 4–6 inserts de 0,4–0,7 s — richesse, inventaire, fête.
25. Plan-séquence simulé : enchaîner des clips 5 s au même cadrage — continuité sans vrai tournage.
26. Zoom punch-in : recadrage sec 100 % → 130 % — souligner un mot, humour.
27. Zoom lent continu : rapprochement 5–8 % sur le plan — tension qui monte sans coupe.
28. Gel d'image + annotation : figer 0,8 s, entourer/étiqueter — tutoriel, preuve, prix.
29. Écran partagé : deux lieux/personnes simultanés — appel, comparaison avant/après.
30. Surimpression carte : lieu + distance en carton — ancrage géographique réel.
### Masquer et réparer
31. Coupe sur clignement : couper quand les yeux se ferment — raccord invisible dans un même plan.
32. Détournement par le son : un bruit hors champ justifie le changement de plan.
33. Flou de transition court : 4–6 images floutées — seulement si la coupe franche est impossible ; pas de whoosh systématique.
34. Recadrage salvateur : crop 110–125 % pour sortir un défaut du cadre (main, filigrane d'outil à ne jamais laisser).
35. Inversion miroir prudente : retourner un plan si aucun texte/plaque ne trahit — vérifier les écrits.
36. Ralenti léger 80–90 % : allonger un plan trop court sans saccade ; RIFE si plus lent.
37. Accéléré 110–125 % : raccourcir un plan mou sans changer la voix (image seule).
38. Cache carton : un carton d'identité couvre 0,5 s de raccord — transition de chapitre.
39. Noir bref 6–10 images : respiration entre actes — jamais en pleine phrase.
40. Finale tenue : dernier plan + CTA immobiles ≥ 3 s — laisser le temps de lire/agir.

## Réalisation locale
- Coupes et concaténation : ffmpeg `trim`/`concat`, ou liste de segments horodatés pour ré-encoder une seule fois.
- Zoom punch-in / recadrage : `crop` + `scale=720:1280:flags=lanczos`.
- Ralenti image : `setpts=PTS/0.85` ; interpolation RIFE ncnn CPU seulement si le ralenti dépasse 25 % (lent, chiffrer avant).
- Cartons animés : Remotion/HyperFrames ; cartons fixes : PNG PIL incrusté par `overlay` avec `enable='between(t,…)'`.

## Pièges
- Enchaîner les techniques « waouh » sans fonction : chaque technique doit répondre à « qu'est-ce que le spectateur comprend/ressent de plus ? »
- Transitions sonores à chaque coupe : un son discret par action réelle, pas un whoosh par coupe.
- Raccord de lieu sans ellipse ni carton : le spectateur décroche.

## QA
- Regarder le montage en muet : l'histoire se suit-elle ? Puis les yeux fermés : la voix se suit-elle ?
- Chaque technique utilisée est nommée dans le journal de montage avec son intention.

## Application [chaîne] / TikTok
- Épisodes : techniques 1, 4, 8, 10, 11, 19, 20 par défaut ; pub [boulangerie] : 22, 24, 28, 40 ; TikTok : 21 et 26 pour le face caméra, 14 pour la boucle.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.
