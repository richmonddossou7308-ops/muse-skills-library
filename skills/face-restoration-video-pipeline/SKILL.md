---
name: face-restoration-video-pipeline
description: Use when: restaurer le visage d'un présentateur/avatar dans une vidéo entière en 720p sans scintillement, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: face-swap d'un tiers, suppression de filigrane, fausse preuve vidéo.
---

# Pipeline restauration visage vidéo 720p — cohérence temporelle

**Consentement.** Uniquement pour soi-même, un personnage fictif ou une personne avec consentement documenté ; jamais usurpation, contournement d'identité ni suppression du filigrane d'autrui.

## Use when / Not for

Use when: restaurer le visage d'un présentateur/avatar dans une vidéo entière en 720p sans scintillement, pour soi-même, un personnage fictif ou une personne avec consentement documenté. Not for: face-swap d'un tiers, suppression de filigrane, fausse preuve vidéo.

## Ce que c'est

Restaurer une vidéo n'est pas restaurer N photos : détection, alignement, modèle et masque doivent être temporellement cohérents, sinon dents/yeux/peau scintillent. Pipeline : extraction frames sans recompression destructive, détection+tracking (YuNet/MediaPipe/SCRFD selon licence), alignement 512 lissé, restauration (GFPGAN/RestoreFormer++/VQFR selon licence, CodeFormer seulement non commercial), recollage masqué (parsing BiSeNet ou masque doux), ré-encodage 720p, audio d'origine intact.

## Paramètres réels

- Cible 720p : travailler à la résolution source puis livrer 720p ; ne pas upscaler 2x tout le cadre par réflexe (GFPGAN -s 1 ou resize final contrôlé).
- Choix modèle par licence d'abord : commercial → RestoreFormer++/VQFR/GFPGAN (tiers à lire) ; CodeFormer/GPEN/InsightFace poids = non commercial.
- Fidélité : CodeFormer w 0.7-1.0 ou VQFR f plus haut en vidéo qu'en photo pour limiter la dérive.
- Lissage : matrice d'alignement et masque filtrés temporellement (moyenne glissante courte), réinitialisation aux cuts.
- Blend restauré/original aligné 60-90 % souvent plus stable que 100 % restauré.
- Aucun filigrane ajouté ; conserver fps, durée et piste audio d'origine.

## Étapes

1. Valider consentement, licence modèle et droits sur la vidéo source.
2. Tester 2-3 secondes représentatives (parole, sourire, profil) avant le rendu complet.
3. Détecter/tracker, journaliser frames sans visage et cuts ; ne jamais restaurer un visage de fond non consentant par accident (-only_center_face ou sélection de track).
4. Restaurer les crops alignés en batch, recoller avec masque lissé.
5. Contrôler en lecture réelle à vitesse normale + image par image sur bouche/yeux : le scintillement se voit en mouvement.
6. Vérifier identité par score SFace/ArcFace calibré sur quelques frames, plus avis de la personne.
7. Encoder 720p, vérifier durée/fps/audio, livrer avant/après court.

## Pièges

- Restaurer frame par frame sans tracking = jitter d'alignement et identité qui respire.
- Background upsampler Real-ESRGAN sur toute la vidéo : coût, textures qui rampent, décalage visage/fond.
- Changement de plan non détecté : lissage qui traverse le cut crée des fantômes.
- Compression source forte : le restaurateur invente des dents différentes selon la frame, monter la fidélité ou blender.
- Ne pas promettre de VRAM/temps sans mesurer sur la machine et la durée réelles.

## Critères de qualité

- Aucun scintillement visible en lecture normale sur segment témoin.
- Identité stable (score + œil humain), bordure invisible en mouvement.
- 720p, fps/durée/audio conformes, aucun filigrane ajouté, licences consignées.

## Licence exacte

Licence = celle du maillon le plus restrictif (détecteur, parsing, restaurateur, upsampler). Documenter chaque poids ; un seul maillon non commercial rend la livraison commerciale non conforme.

## Limites

Ne répare ni lip-sync, ni regard, ni expression : seulement la qualité du visage. Détails inventés frame par frame, d'où le lissage.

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
