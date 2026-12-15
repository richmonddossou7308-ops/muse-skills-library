---
name: montage-multiformat-declinaison
description: Décliner un montage vidéo maître vers 9:16, 16:9, 1:1 et 4:5 par recadrage suivi (visage/produit), fond flou assorti ou recomposition, avec ffmpeg et OpenCV, en gardant texte et prix dans les safe zones. Activer quand une vidéo doit vivre sur plusieurs plateformes. Ne pas activer pour décliner une image fixe de campagne (format-declination-safe-zones) ni pour un simple redimensionnement sans recomposition.
---

# Déclinaison multi-format d'un montage

## Quand activer / ne pas activer
- Activer : maître 9:16 à sortir aussi en 16:9 (YouTube/écran), 1:1 ou 4:5 (fil), ou inverse ; annonce événement multi-plateformes.
- Ne pas activer : visuel fixe de campagne → `format-declination-safe-zones` ; changement de résolution seul → `vertical-720p-delivery-spec`.

## Formats et résolutions de livraison (720p, jamais HD par défaut)
| Ratio | Résolution | Usage |
|---|---|---|
| 9:16 | 720×1280 | TikTok, Reels, Shorts, WhatsApp |
| 16:9 | 1280×720 | YouTube, écran boutique, présentation |
| 1:1 | 720×720 | fil classique |
| 4:5 | 720×900 | fil portrait (plus de hauteur qu'1:1) |

## Trois stratégies, dans cet ordre de préférence
1. Recomposition depuis les sources : replacer plans, cartons et sous-titres dans le nouveau cadre — meilleur résultat, exige les sources et le journal de montage.
2. Recadrage suivi : fenêtre de crop qui suit le visage ou le produit. Détection OpenCV (venv-image, `FaceDetectorYN`) échantillonnée à 2 images/s, trajectoire lissée (moyenne mobile 0,5 s), crop ffmpeg par segments.
3. Fond flou assorti : image entière en contain-fit sur fond flouté de la même image — acceptable pour un témoignage, jamais pour un drame où le cadre compte :
   `ffmpeg -i in.mp4 -filter_complex "[0:v]split[a][b];[a]scale=1280:720,boxblur=24:2[bg];[b]scale=-2:720[fg];[bg][fg]overlay=(W-w)/2:0" out-169.mp4`

## Règles
- Texte, prix, logo et CTA sont replacés dans les safe zones du format cible, jamais simplement croppés.
- Sous-titres régénérés à la taille du nouveau format (pas étirés).
- Un visage ne doit jamais être coupé au front ou au menton par le recadrage suivi : marge de 12 % autour du visage détecté.
- Si le sujet sort du cadre cible plus de 20 % du temps, passer en stratégie 1 ou 3 et le dire.

## QA par format
Frame de contrôle aux secondes 1, milieu, finale pour chaque ratio ; texte entièrement dans le cadre ; aucun élément d'interface de plateforme ne couvre prix/CTA ; durée et audio identiques au maître.

## Application [chaîne] / TikTok
- Épisodes : maître 9:16 ; 16:9 seulement à partir de l'épisode 2 de la série paysage quand demandé. Annonces et pubs : déclinaisons 9:16 + 4:5 par défaut, 16:9 pour écran.
## Limites honnêtes
- Machine Muse : CPU sans GPU (4 cœurs partagés). Ordres de grandeur à re-mesurer sur le fichier réel : transcription faster-whisper small int8 ≈ 1,6 s de calcul par seconde d'audio (mesuré : 6 s de voix FR en 9,6 s) ; encodage x264 720×1280 preset medium ≈ 0,5–1,5× temps réel selon les filtres ; interpolation RIFE ncnn CPU = plusieurs minutes par clip de 5 s. Annoncer ces délais, ne jamais promettre un rendu instantané.
- Aucun montage magique : l'automatisation propose des coupes et des mesures ; le choix dramatique (garder un silence, une hésitation, un regard) reste une décision humaine validée sur frames.
- Ne jamais découper une voix off mot à mot pour forcer une synchro : garder la prise entière, synchroniser les images sur la voix.
- Règle durable de l'utilisateur : 720p jamais HD, aucun filigrane, clips de 5 s en image-to-video pour les longs montages.

## Exemple de déclinaison d'une annonce
- Maître 9:16 720×1280, 30 s : titre en haut, date au centre, contact en finale.
- 16:9 1280×720 : recomposition depuis les sources, titre à gauche, date et lieu à droite, contact en bandeau bas ; pas de fond flou pour une annonce officielle.
- 4:5 720×900 : recadrage suivi sur le visage de l'intervenant, titre replacé sous le menton, date tenue en finale.
- 1:1 720×720 : seulement si le fil l'exige ; sinon le 4:5 couvre le besoin avec plus de hauteur.
## Contrôle des safe zones par format
- 9:16 : interface bas et colonne boutons droite ; 16:9 : aucun recouvrement, marges de 5 % suffisent.
- 4:5 et 1:1 : légende du fil sous la vidéo, donc aucun texte essentiel collé au bord bas.
- Vérifier chaque déclinaison sur une capture du vrai téléphone quand c'est possible ; l'émulateur ne montre pas toutes les interfaces.
- Livrer les déclinaisons dans un dossier nommé par format, jamais mélangées au maître.

## Procédure recadrage suivi, pas à pas
- Échantillonner le maître à 2 images par seconde et détecter visage ou produit (OpenCV, venv-image).
- Construire la trajectoire du centre du sujet, la lisser sur 0,5 s pour éviter les à-coups.
- Découper en segments où la fenêtre de crop est quasi fixe ; un crop ffmpeg par segment, puis concaténation.
- Ajouter la marge de 12 % autour du visage avant de fixer la fenêtre définitive.
- Contrôler les frames de début, milieu et finale de chaque segment raccordé.
## Nommage des livrables
- `nom-maitre-9x16.mp4`, `nom-16x9.mp4`, `nom-4x5.mp4`, `nom-1x1.mp4` dans le même dossier de livraison.
- Même durée et même audio partout ; toute différence est signalée dans le rapport.

## Cas où refuser une déclinaison
- Le maître est déjà un recadrage agressif : décliner encore dégrade le visage et le texte.
- Le prix ou le contact n'existe qu'en finale du maître et serait illisible dans le format cible.
- Dans ces cas, proposer une recomposition depuis les sources ou livrer le seul format maître, en le disant clairement.
- Une déclinaison illisible publiée quand même coûte plus cher en confiance qu'un format absent.
