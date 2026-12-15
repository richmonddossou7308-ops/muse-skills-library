---
name: gfpgan-face-restoration
description: Use when: TencentARC GFP-GAN v1.2/v1.3/v1.4, prior StyleGAN2 CS-SFT, fond Real-ESRGAN, -bg_tile, crop 512, pour soi-même/fictif/consentement documenté. Not for: swap, usurpation, filigrane d'autrui.
---

# GFPGAN — restauration visage

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: restaurer/améliorer un visage flou, compressé ou généré avec GFPGAN (TencentARC), photo ou frame, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: face-swap, usurpation, vidéo temps réel, suppression de filigrane d'autrui.

## Ce que c'est

GFPGAN (GFP-GAN) restaure un visage dégradé en exploitant le prior génératif d'un GAN de visages pré-entraîné (StyleGAN2) via des couches CS-SFT. Le pipeline officiel détecte les visages (facexlib/RetinaFace), les aligne en crop 512×512, restaure, puis recolle dans l'image, avec upsampling du fond optionnel par Real-ESRGAN. C'est le remplaçant local typique de la fonction « enhance face » d'AKOOL/HeyGen pour une photo ou une frame extraite.

## Paramètres réels

- `-v` version du modèle : `1`, `1.2`, `1.3` (défaut README 1.3 ; poids v1.4 aussi publiés, plus de détail et meilleure identité annoncés que v1.3).
- `-s` upscale final de toute l'image, défaut 2. Pour une livraison 720p, garder `-s 1` ou recadrer/redimensionner après, jamais gonfler au-delà du besoin.
- `-bg_upsampler realesrgan` (défaut) améliore le fond ; le désactiver si seul le visage compte ou si la VRAM manque.
- `-bg_tile 400` par défaut : taille de tuile du fond, 0 = pas de tuilage. Réduire (200/100) si OOM.
- `-only_center_face` : ne restaurer que le visage central (présentateur unique).
- `-aligned` : entrée déjà cropée/alignée 512×512, saute détection+alignement.
- `-ext auto|jpg|png`, `-suffix` pour nommer les crops restaurés.
- Exemple officiel : `python inference_gfpgan.py -i inputs/whole_imgs -o results -v 1.3 -s 2`.

## Étapes

1. Vérifier le consentement et les droits sur l'image source ; garder l'original intact, travailler sur une copie.
2. Choisir la version : v1.4/v1.3 pour rendu naturel sur très basse ou haute qualité, v1.2 souvent plus net mais peut durcir ; tester 2 versions sur 1 image témoin.
3. Lancer sur une seule image d'abord, inspecter yeux, dents, oreilles, bordure de recollage à 100 %.
4. Ajuster `-s` et `-bg_tile` selon mémoire ; si le fond Real-ESRGAN crée des textures fausses, couper le bg upsampler.
5. Comparer avant/après côte à côte : identité, âge apparent, grain de peau. Si l'identité dérive, essayer l'autre version ou baisser l'intensité par blend 50-70 % avec l'original aligné.
6. Exporter en PNG pour la frame maître, puis version 720p sans aucun filigrane ajouté.

## Pièges

- V1.3 « plus naturel » mais moins net et peut légèrement changer l'identité (dit par les auteurs) : ne jamais livrer sans contrôle d'identité.
- Visages très petits (< ~40 px), de profil extrême ou occlus : détection/alignment échouent ou inventent des traits.
- Le fond upsamplé peut créer un décalage de netteté visage/fond très visible en vidéo.
- Ne pas enchaîner GFPGAN après un autre restaurateur : double prior = peau plastique.
- Python ≥3.7, PyTorch ≥1.7, basicsr + facexlib ; GPU NVIDIA/CUDA optionnel, version « clean » sans extensions CUDA, CPU possible mais lent. Aucune VRAM minimale officielle publiée : ne pas promettre un chiffre, mesurer sur la machine cible.

## Critères de qualité

- Identité reconnaissable par la personne elle-même, pas seulement « plus net ».
- Pas de dents/yeux dupliqués, pas d'oreille fondue, bordure invisible à 100 %.
- Couleur de peau cohérente avec le cou/les mains non restaurés.
- Résolution finale conforme (720p si vidéo), aucun filigrane ajouté.

## Licence exacte

Code Apache-2.0 (TencentARC/GFPGAN), SAUF composants tiers listés dans LICENSE : notamment StyleGAN2 sous licence NVIDIA non commerciale (recherche/évaluation) et DFDNet CC BY-NC-SA 4.0 ; facexlib MIT. Donc « Apache » ne suffit pas pour un usage commercial : lire le LICENSE du dépôt et vérifier quels composants le chemin d'inférence utilisé embarque réellement.

## Limites

Restauration aveugle : les détails fins sont hallucinés de façon plausible, pas récupérés. Inadapté comme preuve d'identité. Pas de contrôle de fidélité continu (contrairement à CodeFormer/VQFR).

## Source officielle

- https://github.com/TencentARC/GFPGAN

Skill originale rédigée depuis la documentation publique officielle ci-dessus ; aucun code ni poids copié, aucune installation exécutée par cette fiche.
Sortie vidéo éventuelle : 720p, aucun filigrane ajouté.

## Entrées et sorties attendues

- Entrée : copie de travail du média source, jamais l'original unique.
- Entrée : identité de la personne et base de consentement notées dans le dossier.
- Entrée : usage final déclaré (personnel, recherche, client, publicité) avant choix du modèle.
- Sortie : média traité en 720p si vidéo, sans aucun filigrane ajouté.
- Sortie : témoin avant/après sur au moins une frame ou photo représentative.
- Sortie : journal des paramètres exacts utilisés, pour reproduire le résultat.
- Sortie : mention des frames ou visages rejetés et de la raison du rejet.

## Protocole de test

1. Choisir un échantillon court mais difficile : parole, sourire, léger profil, lumière réelle du projet.
2. Lancer un seul réglage à la fois et noter l'effet, sinon la cause d'un défaut reste inconnue.
3. Inspecter à 100 % les yeux, les dents, les oreilles, les cheveux et la bordure de traitement.
4. Inspecter en lecture normale si vidéo : un défaut invisible en pause peut scintiller en mouvement.
5. Comparer l'identité avec la référence consentie, à l'œil et, si utile, par score calibré.
6. Faire valider par la personne concernée ou le client avant le rendu complet.
7. Archiver l'échantillon validé avec ses paramètres comme référence de non-régression.

## Journal de production

- Modèle et version exacts, nom du fichier de poids et sa provenance.
- Licence vérifiée pour le code, pour les poids et, si pertinent, pour les données d'entraînement.
- Paramètres non par défaut et raison de chaque écart.
- Machine utilisée et temps mesuré, sans extrapoler à une autre machine.
- Défauts observés, réglage qui les corrige, défauts restants assumés.
- Décision go / no-go et nom de la personne qui valide.

## Décision go / no-go

- No-go si le consentement est absent, ambigu ou retiré.
- No-go si la licence du poids interdit l'usage visé, même si le code est libre.
- No-go si l'identité dérive au point que la personne ne se reconnaît plus.
- No-go si le résultat doit passer pour un enregistrement authentique alors qu'il est reconstruit.
- Go seulement si échantillon, licence, consentement et critères de qualité sont tous au vert.
