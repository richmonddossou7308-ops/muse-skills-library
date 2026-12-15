---
name: montage-silences-faux-departs-meilleure-prise
description: Choisir la meilleure prise parmi plusieurs enregistrements de la même réplique française et nettoyer faux départs, répétitions et silences morts avec faster-whisper et ffmpeg, seuils chiffrés et grille de notation des prises. Activer pour prises multiples d'une voix off ou d'un dialogue à départager. Ne pas activer pour un simple retrait de silences d'un fichier unique (auto-editor, silence-removal-audio-cleanup) ni pour des sous-titres karaoké (faster-whisper-karaoke-silence-cutter).
---

# Silences, faux départs et meilleure prise

## Quand activer / ne pas activer
- Activer : 2 à 10 prises de la même réplique (voix off Bella, dialogue, face caméra), faux départs (« je… je voulais dire »), mots répétés, longues respirations, besoin d'une seule prise propre ou d'un montage de segments de prises différentes.
- Ne pas activer : fichier unique à raccourcir sans choix de prise → `auto-editor` ; nettoyage audio général + musique → `silence-removal-audio-cleanup` ; sous-titres mot à mot → `clip-vertical-sous-titres-mot-a-mot`.

## Entrées à exiger
- Les prises nommées `prise-01.wav` … `prise-N.wav` (ou vidéo), le texte exact attendu de la réplique, la durée cible, le ton voulu (drame, pub chaleureuse, annonce).
- Si le texte exact manque : transcrire d'abord, puis faire valider la lecture mot pour mot avant de couper.

## Méthode
1. Transcrire chaque prise avec timestamps mot à mot (faster-whisper local, modèle small int8, hors ligne) :
   `~/workspace/tools/bin/transcribe-media prise-01.wav fr small`
   ou en Python venv-media : `WhisperModel("small", device="cpu", compute_type="int8")`, `word_timestamps=True`, `language="fr"`, `vad_filter=True`.
2. Détecter les silences par l'énergie, pas seulement par la transcription :
   `ffmpeg -i prise-01.wav -af silencedetect=noise=-38dB:d=0.25 -f null - 2>&1 | grep -E "silence_(start|end)"`
3. Repérer les faux départs dans la transcription : même mot ou même début de phrase répété à moins de 1,2 s d'intervalle, phrase abandonnée sans verbe complet, « euh / alors / donc » enchaînés. Marquer chaque faux départ avec début/fin au mot près.
4. Noter chaque prise sur 20 : exactitude du texte /6, fluidité (faux départs, hésitations) /5, émotion juste /4, niveau et bruit de fond /3, durée dans la cible /2. La meilleure prise gagne ; un segment d'une autre prise ne remplace un passage que si le raccord tombe sur une respiration ou une consonne franche.
5. Couper avec marges de respiration : garder 0,12–0,20 s avant l'attaque du mot et 0,18–0,30 s après la fin, fondus audio de 8–15 ms à chaque coupe pour éviter les clics.
6. Assembler par liste de segments horodatés (fichier texte `segments.txt`) puis concaténer ; ne jamais ré-encoder la voix plus d'une fois.

## Seuils de départ (à ajuster après écoute)
| Cas | Seuil silence | Durée min. | Action |
|---|---|---|---|
| Voix off pub dynamique | -38 dB | 0,25 s | raccourcir à 0,15–0,22 s |
| Drame / émotion | -40 dB | 0,45 s | garder jusqu'à 0,6 s si le regard porte |
| Face caméra TikTok | -36 dB | 0,30 s | raccourcir à 0,18 s, garder les respirations audibles courtes |
| Bruit de fond présent | mesurer le plancher + 6 dB | 0,30 s | ne pas couper sous le plancher, sinon pompage audible |

## Commandes utiles
```bash
# Extraire un segment propre avec fondus anti-clic
ffmpeg -i prise-03.wav -ss 4.20 -to 9.85 -af "afade=t=in:d=0.012,afade=t=out:st=5.638:d=0.012" seg-01.wav
# Concaténer les segments retenus (même format)
ffmpeg -f concat -safe 0 -i segments.txt -c copy voix-propre.wav
# Mesurer niveau intégré et pic avant montage image
ffmpeg -i voix-propre.wav -af loudnorm=print_format=json -f null -
```

## QA avant livraison
- Écouter chaque raccord au casque : aucun clic, aucun mot tronqué, aucune respiration coupée en plein milieu.
- Comparer la transcription finale au texte exact : zéro mot inventé, zéro prix ou nom déformé.
- Vérifier durée totale, niveau (cible voix seule ≈ -16 LUFS avant mixage musique) et pic ≤ -1 dBTP.

## Application [chaîne] / TikTok
- Voix des épisodes : départager les prises de chaque réplique avant l'assemblage des clips 5 s ; la réplique retenue fixe la durée du plan, pas l'inverse.
- TikTok @[compte] : première vidéo du 15 déc. seulement après feu vert explicite ; cette skill prépare la voix, elle ne publie rien.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple chiffré de départage
- Réplique cible : 12 s, ton drame. Prise 1 : exacte mais 2 faux départs, 15,4 s. Prise 2 : exacte, 1 hésitation, 12,8 s, émotion forte. Prise 3 : mot remplacé, 11,9 s.
- Notes : prise 1 = 13/20, prise 2 = 17/20, prise 3 = 12/20 (exactitude pénalisée). Retenir la prise 2 entière plutôt qu'un collage des trois.
- Si la fin de la prise 2 est faible : remplacer seulement après la dernière respiration complète, jamais au milieu d'un groupe de souffle.
## Journal des prises à conserver
- Un tableau par réplique : prise, durée, faux départs horodatés, note /20, décision, segment retenu.
- Ce journal évite de réécouter toutes les prises à chaque reprise du montage et prouve pourquoi une prise a été écartée.
- Archiver les prises écartées avec le projet ; ne supprimer qu'après validation finale de l'épisode ou de la pub.
