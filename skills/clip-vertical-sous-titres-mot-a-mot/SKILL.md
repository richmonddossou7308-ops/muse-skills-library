---
name: clip-vertical-sous-titres-mot-a-mot
description: Produire des sous-titres mot à mot synchronisés (mot actif surligné) pour clips verticaux 720×1280 depuis faster-whisper, en ASS incrusté par ffmpeg, safe zones TikTok/Instagram, sans jamais découper la voix. Activer quand un clip vertical parlé doit être compris en muet. Ne pas activer pour des sous-titres de film longs formats ni quand seuls 2-3 mots-clés à l'écran sont demandés.
---

# Clips verticaux : sous-titres mot à mot synchronisés

## Quand activer / ne pas activer
- Activer : dialogue ou voix off en vertical, compréhension en muet indispensable, mot actif surligné demandé.
- Ne pas activer : texte écran limité aux répliques clés (≤ 3 mots) — c'est un choix éditorial différent ; longs métrages et sous-titres multilingues de catalogue → outils dédiés.
- Voisines : `karaoke-captions` (MLX/macOS), `caption-word-reveal`, `auto-captions-subtitles` ; ici : chaîne locale Linux faster-whisper + ASS + règles de la maison.

## Principe non négociable
La voix reste une prise entière. On synchronise les sous-titres sur ses timestamps réels ; on ne découpe jamais la voix mot à mot pour forcer un alignement (ça fait bégayer).

## Chaîne de production
1. Transcrire avec timestamps par mot :
   `~/workspace/tools/bin/transcribe-media voix.wav fr small` puis, si besoin du JSON mot à mot, Python venv-media :
   `segments,info = model.transcribe("voix.wav", language="fr", word_timestamps=True, vad_filter=True)`
2. Corriger la transcription contre le texte exact validé : noms, prix, lieux. Un mot mal transcrit = sous-titre faux affiché ; la correction se fait sur le texte, les timestamps restent.
3. Regrouper en lignes de 3–6 mots, maximum 2 lignes, durée d'affichage ≥ 0,7 s par ligne ; ne jamais couper un groupe de sens (nom + adjectif, prix + devise).
4. Générer un fichier ASS : style 720×1280, police grasse lisible, contour sombre ou pilule, mot actif en couleur d'accent via balises `\k` (karaoké) ou événements mot à mot.
5. Incruster : `ffmpeg -i clip.mp4 -vf "ass=sous-titres.ass" -c:a copy -c:v libx264 -preset medium -crf 19 clip-sous-titre.mp4`
   Alternative sans ré-encodage image : piste `mov_text` seulement si la plateforme la lit — pour TikTok/IG, l'incrusté est la règle.

## Réglages de départ (720×1280)
| Élément | Valeur |
|---|---|
| Taille de police | 44–54 px, gras |
| Position | centre bas, ligne de base vers y = 900–980 px |
| Safe zones | rien d'essentiel sous y = 1080 ni dans la colonne boutons droite (120 px) |
| Mot actif | accent de l'identité visuelle, jamais rouge sur fond rouge |
| Fond | pilule sombre 70 % d'opacité ou contour 3 px |
| Avance d'affichage | ligne visible 80–120 ms avant le premier mot parlé |

## Contrôles
- Synchro : vérifier 5 mots au hasard image par image ; écart toléré ≤ 120 ms.
- Lisibilité : frame exportée à la taille d'un téléphone, texte lu en 2 secondes.
- Aucun sous-titre ne couvre un visage, un prix ou un produit nommé au même moment : décaler la ligne ou le plan, pas les deux au hasard.
- Orthographe des noms propres et des montants relue contre la source validée.

## Variantes
- Répliques clés seulement : garder la même chaîne mais ne générer que les lignes choisies (≤ 3 mots, plus grands, 56–64 px).
- Double langue FR/EN : deux pistes ASS séparées, jamais deux lignes de langues différentes empilées en vertical.

## Application [chaîne] / TikTok
- Épisodes : sous-titres complets si l'épisode est dialogué, sinon répliques clés selon la consigne en vigueur ; TikTok @[compte] : mot à mot complet pour le face caméra, identité visuelle de la série.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple de ligne ASS (style de départ)
```ass
[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
[V4+ Styles]
Style: Maison,Arial Black,50,&H00FFFFFF,&H0000C9A2,&H90000000,&H00000000,-1,0,0,0,100,100,0,0,3,3,0,2,40,40,300,1
[Events]
Dialogue: 0,0:00:01.20,0:00:03.40,Maison,,0,0,0,,{\k45}Elle {\k38}a {\k52}tout {\k60}perdu
```
- Les durées `\k` sont en centisecondes, calculées depuis les timestamps mot à mot de faster-whisper, pas estimées à l'œil.
- Marge basse de 300 px dans le style : la ligne reste au-dessus de la zone d'interface du bas en 720×1280.
## Cas particuliers
- Deux locuteurs : une couleur d'accent par personnage, constante sur tout l'épisode, jamais plus de deux couleurs.
- Mot crié ou chuchoté : taille +10 % ou italique seulement, pas d'effet tremblant qui nuit à la lecture.
- Chiffre ou prix parlé : afficher le montant en chiffres avec la devise, exactement comme validé.
- Silence dramatique : aucun sous-titre pendant la respiration tenue ; le vide fait partie du rythme.
