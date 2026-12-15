---
name: montage-continuite-raccords-clips-ia
description: Assembler des clips IA image-to-video de 5 s en scène continue : continuité personnage/décor/lumière, ordre des plans, cutaways et inserts pour masquer les défauts de génération, transitions franches sans whoosh. Activer pour les drames et pubs construits en clips IA courts. Ne pas activer pour générer les clips eux-mêmes ni pour un tournage réel multi-caméras.
---

# Continuité et raccords entre clips IA de 5 secondes

## Quand activer / ne pas activer
- Activer : scène ou épisode assemblé depuis des clips IA de ~5 s (image-to-video), défauts de génération à gérer au montage.
- Ne pas activer : génération des clips (outils vidéo gratuits en chaîne), montage de rushes réels.

## Avant l'assemblage : tri des clips
1. Regarder chaque clip en entier, noter : début utilisable (souvent 0,3–0,8 s de mise en place), fin utilisable, défauts (visage qui change, barbe qui apparaît sur un personnage glabre, mains, texte inventé, filigrane d'outil).
2. Classer : A = propre sur 4–5 s ; B = propre sur 2–3 s (à raccourcir) ; C = inutilisable sauf cutaway très court ou recadrage.
3. Vérifier la continuité entre clips voisins : même tenue, même coiffure, même décor, lumière cohérente, direction de regard compatible.

## Assemblage
- Ordre narratif d'abord, durée ensuite : chaque clip est taillé à la longueur de l'action ou de la réplique, pas gardé à 5 s par défaut.
- Coupe franche par défaut (0 s de transition) ; fondu seulement pour ellipse ou fin d'acte.
- Raccord sur mouvement ou sur regard quand c'est possible ; sinon cutaway insert (main, objet, lieu) de 1–2 s entre les deux plans.
- Même image de départ détourée pour tous les clips d'un même personnage quand la ressemblance compte ; ne pas mélanger deux générations du même visage dans une même scène sans cutaway entre elles.

## Masquer un défaut sans tricher sur le contenu
| Défaut | Parade montage |
|---|---|
| Visage qui dérive en fin de clip | couper avant la dérive, cutaway de réaction |
| Barbe/mains fausses sur une zone | recadrage 110–125 % si le défaut sort du cadre |
| Texte inventé dans le décor | recadrer, flou local léger, ou écarter le clip |
| Petit filigrane d'outil en coin | recadrer au-dessus ; le signaler honnêtement, jamais le laisser |
| Lumière incohérente | étalonnage léger commun (courbes/température) sur toute la scène |

## Commandes
```bash
# Tailler un clip à sa partie propre
ffmpeg -i clip-04.mp4 -ss 0.6 -to 4.4 -c:v libx264 -preset medium -crf 19 -c:a aac plan-04.mp4
# Concaténer des plans homogènes (720x1280, même fps)
ffmpeg -f concat -safe 0 -i plans.txt -c copy scene.mp4
# Étalonnage léger commun
ffmpeg -i scene.mp4 -vf "eq=contrast=1.04:saturation=1.06,colorbalance=rs=0.03:bs=-0.03" -c:a copy scene-etalo.mp4
```

## QA continuité
Regarder la scène en muet : qui est où, qui regarde qui, le lieu est-il le même ? Puis avec le son : chaque réplique démarre quand le personnage agit. Tout saut de lieu exige un carton de transition (« Plus tard… », « Il sort de… »).

## Application [chaîne] / TikTok
- Épisodes : 8–14 clips de 5 s par partie, tri A/B/C avant assemblage, [nom] glabre vérifié clip par clip ; TikTok : même discipline, aucun clip publié sans la QA frames finale.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple d'assemblage de scène (6 plans)
- Plan 1 : entrée dans la cour, clip A propre 4 s. Plan 2 : réaction de la sœur, clip B raccourci à 2,5 s avant dérive du visage.
- Plan 3 : insert lettre dans la main, 1,8 s, masque le changement de génération du visage.
- Plan 4 : dialogue en plan moyen, clip A, réplique synchronisée sur le geste. Plan 5 : raccord regard vers la porte. Plan 6 : porte qui s'ouvre, coupe franche, cliffhanger.
- Durée de scène : environ 17 s pour 6 clips sources de 5 s ; le reste est écarté, pas étiré.
## Registre de continuité par personnage
- Tenue, coiffure, accessoires, main dominante, direction de regard par défaut : notés une fois, vérifiés à chaque clip.
- Décor : éléments fixes (porte, table, enseigne) et leur position ; tout élément qui change de place entre clips voisins exige un cutaway ou un carton.
- Lumière : heure supposée de la scène ; un clip trop lumineux au milieu d'une scène du soir se corrige en étalonnage ou s'écarte.

## Tri A/B/C, critères écrits
- A : visage stable, décor cohérent, aucun texte inventé, 4–5 s utilisables.
- B : défaut localisé dans le temps ou l'espace, 2–3 s propres récupérables par taille ou recadrage.
- C : visage faux, lieu incohérent, filigrane impossible à sortir du cadre : écarté, sauf insert très court justifié.
- Le tri est noté clip par clip avant l'assemblage ; assembler sans tri fait perdre plus de temps qu'il n'en gagne.
## Ordre de réparation quand la scène ne tient pas
- D'abord l'ordre des plans, ensuite les tailles, ensuite les cutaways, en dernier la régénération d'un clip.
- Chaque régénération coûte un quota d'outil gratuit : la réserver au plan qui bloque vraiment la scène.
