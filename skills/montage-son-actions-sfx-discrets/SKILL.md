---
name: montage-son-actions-sfx-discrets
description: Design sonore d'un montage court : un son discret par action réelle (pop, clic, page), musique en ducking sous la voix, normalisation loudnorm vers -14 LUFS, interdiction du whoosh systématique. Activer quand une vidéo muette ou mal mixée doit recevoir son son. Ne pas activer pour composer une musique originale ni pour un mixage de concert multipiste.
---

# Son du montage : effets discrets par action

## Quand activer / ne pas activer
- Activer : motion design ou drame à sonoriser, voix + musique + effets à équilibrer, niveau final à livrer.
- Ne pas activer : composition musicale, restauration audio d'archive, mixage live.
- Voisines : `audio-mixing`, `dubbed-audio-mix-ducking-lufs` ; ici règles maison : son par action, discrétion, niveau de publication.

## Principes
1. Chaque action visible importante a son son : apparition de carton = pop doux, prix qui tombe = clic net, page qui tourne = froissement. Une action sans son paraît inachevée ; un son sans action paraît gratuit.
2. Discrétion : effets 12–20 dB sous la voix, courts (60–250 ms), jamais de whoosh à chaque transition.
3. La voix commande : la musique baisse sous chaque phrase (ducking), remonte dans les respirations.

## Chaîne ffmpeg
```bash
# Ducking musique sous voix (sidechain)
ffmpeg -i voix.wav -i musique.wav -filter_complex "[1:a][0:a]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=300[mus];[0:a][mus]amix=inputs=2:weights=1 0.7[mix]" -map "[mix]" mix.wav
# Placer un effet à un timecode précis
ffmpeg -i mix.wav -i pop.wav -filter_complex "[1:a]adelay=3250|3250,volume=0.35[fx];[0:a][fx]amix=inputs=2:normalize=0" mix-fx.wav
# Normalisation finale deux passes (mesurer puis appliquer)
ffmpeg -i mix-fx.wav -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
ffmpeg -i mix-fx.wav -af loudnorm=I=-14:TP=-1:LRA=11:measured_I=<mesure>:measured_TP=<mesure>:measured_LRA=<mesure>:measured_thresh=<mesure>:linear=true final-audio.wav
```

## Repères de niveaux
| Élément | Niveau relatif |
|---|---|
| Voix | référence, intégrée ≈ -16 LUFS avant musique |
| Musique sous voix | -18 à -24 LUFS, ducking -6 à -10 dB |
| Effets d'action | pics -20 à -28 dBFS, audibles sans sursaut |
| Mix final publié | -14 LUFS ±1, pic vrai ≤ -1 dBTP |

## Méthode
1. Lister les actions du montage avec timecodes (depuis le journal de montage).
2. Choisir un effet par famille d'action, le réutiliser à l'identique : la répétition crée l'identité sonore.
3. Poser voix, puis musique duckée, puis effets ; écouter en entier au casque puis sur haut-parleur de téléphone.
4. Normaliser en dernier, mesurer, écrire les chiffres dans le rapport de livraison.

## Pièges
- Musique qui couvre les consonnes : baisser la musique, pas monter la voix sans fin.
- Effets pris sur des banques à licence floue : n'utiliser que des sons libres vérifiés ou synthétisés localement, et le noter.
- Normaliser avant d'ajouter les effets : refaire la mesure après tout ajout.

## Application [chaîne] / TikTok
- Épisodes : musique douce duckée sous dialogues, sons d'ambiance de lieu réels et discrets ; pubs : pop par produit nommé, prix en clic net, finale tenue avec musique qui se résout.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple de carte sonore d'une pub de 30 s
- 0,0 s : pop doux sur l'apparition du logo. 2,5 s : clic net sur le prix. 6–20 s : un pop par produit nommé, identique à chaque fois.
- 21 s : froissement léger sur l'ouverture du pack. 26 s : résolution musicale, finale tenue sans effet.
- Musique duckée de 8 dB sous chaque phrase de la voix off ; remontée de 2 dB dans la respiration avant le prix final.
- Mesure finale : -14,1 LUFS intégrés, pic vrai -1,2 dBTP, écrits dans le rapport de livraison.
## Bibliothèque d'effets maison
- Garder un dossier d'effets libres vérifiés ou synthétisés, nommés par action : pop-carton, clic-prix, page, porte-douce, notification.
- Même effet = même action, d'une vidéo à l'autre : c'est une signature sonore, pas une contrainte.
- Tout nouvel effet est écouté seul puis dans le mix ; s'il attire l'attention sur lui-même, il est trop fort ou trop long.
