# Monter des clips IA générés avec ffmpeg
## Conformité d'abord
1. Inspecter chaque clip : `ffprobe -show_streams -show_format clip.mp4` (résolution, fps, audio, durée).
2. Conformer : 720×1280, 30 fps, H.264, yuv420p ; recadrer plutôt que déformer.
   `ffmpeg -i in.mp4 -vf "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30" -an -c:v libx264 -crf 19 clip-ok.mp4`
3. Retirer l'audio natif des clips si une voix off séparée est prévue (`-an`), garder une piste ambiance propre si utile.
## Assemblage
- Coupes franches 0 s entre clips (pas de fondu mou) sauf transition scénarisée.
- Couper têtes/queues molles : les modèles « respirent » souvent 0,3 s aux extrémités.
- Liste de concaténation puis `ffmpeg -f concat -safe 0 -i liste.txt -c copy montage.mp4` si formats identiques.
## Audio
- Voix off entière posée sur la timeline ; musique libre de droits en dessous, ducking léger.
- Loudnorm deux passes vers -14 LUFS intégré, true peak -1 dBTP pour les réseaux sociaux.
- Sons d'interface discrets synchronisés sur les apparitions, jamais sur chaque frame.
## Sous-titres
- Brûler des sous-titres lisibles (pilule sombre, mot actif surligné) ou fournir un SRT propre.
- Vérifier qu'aucun texte ne déborde de son panneau ni des zones de sécurité.
## Poids et livraison
- Viser un fichier léger (souvent ≤ 10–15 Mo pour 30–60 s en 720p) : CRF 20–23, audio AAC 128k.
- Contrôler durée, résolution, poids et LUFS mesurés avant d'annoncer la livraison.
- Extraire des frames de contrôle du montage final, pas seulement des clips sources.
## Pièges
- Mélanger 24/25/30 fps sans conformer : saccades aux raccords.
- Concat en `-c copy` de clips hétérogènes : gel d'image ou audio désynchronisé.
- Upscaler en 1080p par réflexe : la règle est 720p sauf demande explicite.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Inspecter chaque clip avec ffprobe : résolution, fps, durée, pistes audio.
2. Conformer tous les clips en 720×1280, 30 fps, sans déformation.
3. Retirer les audios natifs indésirables et couper les extrémités molles.
4. Assembler en coupes franches dans l'ordre du journal de production.
5. Poser voix entière, musique duckée et sons d'action discrets.
6. Loudnorm -14 LUFS, sous-titres vérifiés, poids et durée mesurés.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : voiceover-whole-take-sync-clips, vertical-720p-delivery-spec, video-finish.
- Lip-sync, avatar parlant et face swap relèvent des skills de la vague 24 : ne pas les dupliquer ici.

## Journal à tenir
- Date, projet, plan concerné et objectif du clip en une ligne.
- Outil et modèle exacts, palier utilisé (gratuit ou payant) et quota consommé.
- Image de départ ou référence utilisée, avec son nom de fichier versionné.
- Prompt exact envoyé, sans retouche après coup dans le journal.
- Verdict : retenu, corrigé au montage ou rejeté, avec le motif en clair.
- Fichier livré : nom, durée, résolution, poids et loudness mesurés.
## Sources et vérification
- Prix, quotas, filigranes et prérequis matériels changent vite : relire la page officielle le jour même.
- Dater toute affirmation chiffrée et indiquer où elle a été lue.
- Ne jamais transformer une estimation de blog en promesse faite à l'utilisateur.
- En cas de contradiction entre sources, annoncer la fourchette et le test qui tranche.
