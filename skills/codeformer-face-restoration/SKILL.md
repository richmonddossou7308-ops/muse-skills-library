---
name: codeformer-face-restoration
description: Use when: S-Lab NTU codebook lookup transformer, poids de fidélité w entre 0 et 1, --has_aligned, colorisation/inpainting de crop, pour soi-même/fictif/consentement documenté. Not for: commercial sans autorisation, swap.
---

# CodeFormer — restauration visage à fidélité réglable

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: restaurer un visage dégradé avec CodeFormer en réglant le compromis fidélité/qualité (w 0-1), pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: usage commercial sans autorisation des auteurs, face-swap, usurpation.

## Ce que c'est

CodeFormer (S-Lab NTU, NeurIPS 2022) prédit les codes d'un codebook de visages appris via un transformer : le visage dégradé aligné 512×512 est reconstruit depuis des entrées discrètes de haute qualité. Son atout unique : le poids de fidélité `w` règle en continu qualité perceptuelle contre fidélité à l'entrée, ce que GFPGAN ne permet pas.

## Paramètres réels

- `-w` fidelity weight ∈ [0,1] : petit w = qualité plus lisse/propre, grand w = plus fidèle à l'identité et aux détails d'origine. Repères officiels : 0.5 crop aligné, 0.7 image entière, 1.0 exemple vidéo.
- `--has_aligned` : entrée déjà cropée/alignée 512×512 (mode d'évaluation du papier).
- `--bg_upsampler realesrgan` : fond amélioré par Real-ESRGAN ; `--face_upsample` : visage restauré encore upsamplé.
- `--input_path` image, dossier ou vidéo (.mp4/.mov/.avi acceptés par le script officiel).
- Scripts annexes officiels : `inference_colorization.py`, `inference_inpainting.py` sur crops alignés.
- Exemple : `python inference_codeformer.py -w 0.7 --input_path [image]`.

## Étapes

1. Vérifier consentement/droits ; décider d'abord si l'usage est commercial (licence bloquante, voir plus bas).
2. Produire une planche w = 0.3 / 0.5 / 0.7 / 0.9 sur la même frame et choisir au vu de l'identité, pas de la netteté seule.
3. Pour un présentateur vidéo : w élevé (0.7-1.0) réduit la dérive d'identité entre frames.
4. Image entière : activer bg_upsampler seulement si le fond doit suivre ; sinon recoller sur fond original.
5. Contrôler les bords cheveux/oreilles où le masque de parsing peut couper.
6. Exporter PNG maître puis 720p, sans filigrane ajouté.

## Pièges

- w trop bas = visage « beau mais quelqu'un d'autre » ; w=1 peut réinjecter bruit et artefacts d'origine.
- PyTorch ≥1.7.1, CUDA ≥10.1 selon README ; aucune VRAM minimale officielle publiée.
- Détecteur par défaut RetinaFace (facelib) ; option dlib ajoutée en 2023 pour meilleure préservation d'identité selon les auteurs.
- Les démos tierces non officielles sont déconseillées par les auteurs ; plateformes officielles citées : Hugging Face, Replicate, OpenXLab.
- Ne pas confondre licence du code et droit d'usage commercial des poids.

## Critères de qualité

- Planche de w archivée avec le choix retenu et raison (identité vs qualité).
- Yeux/dents plausibles, pas de symétrie artificielle excessive.
- Cohérence temporelle si vidéo : pas de scintillement des dents/yeux entre frames voisines.

## Licence exacte

NTU S-Lab License 1.0 : redistribution et usage NON COMMERCIAUX uniquement ; usage commercial = autorisation des auteurs requise. C'est le point décisif vs GFPGAN/RestoreFormer++. Ne jamais le brancher dans une pub client payante sans accord écrit.

## Limites

Codebook FFHQ : biais vers les visages type FFHQ, détails inventés. Fidélité réglable mais pas de garantie d'identité.

## Source officielle

- https://github.com/sczhou/CodeFormer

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
