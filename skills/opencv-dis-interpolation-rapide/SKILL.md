---
name: opencv-dis-interpolation-rapide
description: "Use when: interpoler x2 vite et léger sur CPU avec le flux optique dense OpenCV DIS déjà installé (pubs 720×1280, délais courts, RAM basse), ou comparer DIS contre RIFE/minterpolate avec mesures locales. Not for: qualité maximale sur vidéo naturelle (RIFE ncnn CPU) ni grands mouvements/occlusions complexes."
---

# OpenCV DIS — interpolation x2 rapide CPU (testé 13 déc. 2026)

Script local : `~/workspace/tools/interpolation-cpu/interpolate-dis.py`
(OpenCV 5.1 venv-image, Apache-2.0, aucun modèle à télécharger).

```bash
~/workspace/tools/venv-image/bin/python ~/workspace/tools/interpolation-cpu/interpolate-dis.py in.mp4 out.mp4 [--preset ultrafast|fast|medium]
```

Méthode : flux DIS bidirectionnel, warping des deux frames vers le milieu,
mélange 50/50. Insère une frame par paire (fps x2, durée inchangée).

## Mesures locales (mire 640×360 vérité 48 fps, entrée 24 fps)

- DIS fast : 2 s en 5,1 s, PSNR 31,1 dB (meilleur des méthodes testées sur
  cette mire graphique), RSS 114 Mo.
- 720×1280 1 s 24→48 : 8,1 s, RSS 278 Mo → pub 30 s x2 ≈ 4 min.
- Comparaison : RIFE ncnn CPU 15,8 s / 28,4 dB mais contours visuellement
  plus propres ; minterpolate mci 8,5 s / 25,8 dB ; blend 24,9 dB fantôme.

## Limites honnêtes

- Halo autour des objets rapides, déformations aux occlusions, texte fin et
  mains fragiles. Preset medium : +35 % de temps, gain PSNR marginal ici.
- Couper aux changements de plan avant ; vérifier frames interpolées.
- Ralenti 0,5× : x2 DIS puis `setpts=2*PTS` au fps doublé.
- Choisir DIS quand le délai compte, RIFE ncnn CPU quand la qualité compte.

## Workflow

1. Vérifier fps et coupes du clip ; découper aux changements de plan.
2. Lancer DIS fast en x2 ; preset medium seulement si artefacts visibles.
3. Ralenti éventuel par setpts au fps doublé, audio atempo ou remplacé.
4. QA frames interpolées : halo balle/objets, mains, texte, arrière-plan.
5. Si halo gênant sur le plan héros : refaire ce seul plan en RIFE ncnn CPU,
   garder DIS pour le reste (montage hybride rapide + qualité ciblée).
6. Export 720×1280, remux audio, loudnorm, contrôle sur téléphone.

## Réglages et variantes

- `ultrafast` : brouillon de timing, qualité en retrait.
- `fast` : défaut mesuré, meilleur rapport temps/qualité ici.
- `medium` : champs de flux plus fins, +35 % de temps mesuré, gain faible.
- Résolution d'analyse réduite possible en pré-traitement si délai critique,
  au prix de détails fins ; non testée ici, à valider avant livraison.
- Ne jamais enchaîner deux x2 DIS pour un x4 sans QA intermédiaire :
  les halos se composent.

## Quand ne pas l'utiliser

- Visage parlant en gros plan : bouche et yeux déformés, préférer RIFE.
- Pluie, confettis denses, eau : flux incohérent, garder fps natif ou RIFE.
- Texte défilant fin : régénérer le texte en motion code.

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
