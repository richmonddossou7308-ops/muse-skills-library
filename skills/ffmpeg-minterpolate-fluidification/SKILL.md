---
name: ffmpeg-minterpolate-fluidification
description: "Use when: fluidifier un clip avec ffmpeg seul (minterpolate mci/blend, framerate) sans rien installer, choisir les paramètres et connaître les artefacts mesurés sur cette machine. Not for: qualité maximale (RIFE ncnn CPU ou OpenCV DIS locaux) ni conversion de fps broadcast avec timecode."
---

# ffmpeg minterpolate — fluidification sans installation (testé 13 déc. 2026)

ffmpeg 8.1.2 système, filtres `minterpolate` et `framerate` présents.

```bash
# Qualité ffmpeg maximale (lent, déformations possibles)
ffmpeg -i in.mp4 -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -c:v libx264 -crf 16 out.mp4
# Rapide, double image fantôme (dépannage seulement)
ffmpeg -i in.mp4 -vf "framerate=fps=48" out.mp4
```

## Mesures locales (mire 640×360, 24→48 fps, vérité terrain)

- mci/aobmc/bidir : 2 s en 8,5 s, PSNR 25,8 dB, RSS 189 Mo ;
  720×1280 1 s en 20,0 s, RSS 479 Mo (pub 30 s ≈ 10 min).
- blend / framerate : 0,8–1,0 s, PSNR 24,9 dB, fantôme net sur objets rapides.
- Battu en qualité ET en vitesse par OpenCV DIS local (5,1 s, 31,1 dB) et en
  qualité visuelle par RIFE ncnn CPU. Garder minterpolate pour : pipeline
  100 % ffmpeg, fps cible non multiple (24→30/60), dépannage sans venv.

## Règles

- `mi_mode=mci` seulement si le mouvement est modéré ; texte/mains = artefacts
  gelée. Toujours inspecter des frames interpolées avant livraison.
- Couper aux changements de plan avant ; `scd_threshold` ne remplace pas un cut.
- Ralenti : interpoler puis `setpts`, audio `atempo`. 720p max, sans filigrane.

## Paramètres utiles

- `fps=` cible absolue, multiple ou non de la source (24→30, 25→50, 30→60).
- `mi_mode=mci` compensation de mouvement ; `blend` fondu ; `dup` duplication.
- `mc_mode=aobmc` blocs adaptatifs ; `me_mode=bidir` estimation bidirectionnelle.
- `vsbmc=1` blocs de taille variable ; `scd_threshold` seuil de changement de plan.
- `me=epzs` par défaut ; changer d'algorithme seulement avec test comparatif.

## Workflow

1. ffprobe : fps source, durée, résolution ; décider fps cible et raison.
2. Test sur 2 secondes représentatives avant de lancer le clip entier.
3. Inspecter frames interpolées : gelée sur texte, mains, contours rapides.
4. Si artefacts : basculer le plan vers DIS ou RIFE ncnn CPU locaux.
5. Audio : durée inchangée si fps seul ; setpts+atempo si ralenti.
6. Export 720p, CRF 16-20, contrôle final sur téléphone.

## Pièges

- minterpolate est mono-processus gourmand : 720×1280 ≈ 20× la durée ici.
- Ne pas empiler minterpolate après un ralenti setpts sans recalculer le fps.
- Un fps cible non multiple crée des durées de frame inégales si mal choisi.
- La duplication `dup` ne fluidifie rien : elle ne sert qu'à conformer un fps.

## Checklist avant livraison

- Source, fps d'entrée et fps de sortie notés dans le rapport de rendu.
- Coupes de plan traitées séparément, aucune interpolation à travers un cut.
- Trois frames interpolées inspectées en zoom, artefacts décrits honnêtement.
- Durée finale vérifiée par ffprobe, audio présent et synchronisé.
- Résolution 720p maximum, aucun filigrane, aucun texte déformé ou débordant.
- Temps de rendu et méthode annoncés sans extrapolation présentée comme mesure.
- Fichier final relu sur téléphone ou à défaut frames début/milieu/fin vérifiées.
- Prix, noms et numéros relus contre la source utilisateur, jamais inventés.
- Si la qualité est insuffisante, le dire et proposer la voie supérieure locale.
- Conserver la source intacte ; ne jamais écraser l'original par le rendu.
- Nommer le fichier avec méthode et fps pour retrouver la recette plus tard.
- Archiver la commande exacte utilisée dans le dossier du projet concerné.
