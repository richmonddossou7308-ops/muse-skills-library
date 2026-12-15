# tools/ — socle d'outils locaux (texte/code léger uniquement)

Registre complet, testé sur Ubuntu 24.04 x86_64 sans GPU :
[`REGISTRE-OUTILS.md`](REGISTRE-OUTILS.md). Ce dossier publie uniquement ce
qui permet de **reproduire** l'installation : README par outil, manifests
épinglés (`package.json`/`package-lock.json`, `requirements.txt` relevés des
venv), wrappers et scripts maison, notes de licences ([`LICENCES.md`](LICENCES.md)).

**Non inclus** (trop lourds ou non redistribuables ici) : binaires, modèles et
poids IA, venv, `node_modules`, caches, médias de preuve, secrets. Taille
locale totale ≈ 22 Go ; ce dossier texte ≈ quelques centaines de Ko.

## Carte

| Dossier | Contenu publié | Local (non inclus) |
|---|---|---|
| `bin/` | wrappers shell/Python + carte des symlinks | cibles dans `opt/`/venv |
| `venv-media/`, `venv-image/`, `venv-docs/` | `requirements.txt` épinglés + README | venv 1,1 Go / 778 Mo / 116 Mo |
| `models/`, `opt/` | README d'inventaire (sources, versions) | poids 562 Mo, binaires 427 Mo |
| `design-motion/` | Remotion/HyperFrames/GSAP, Manim, resvg/Inkscape, Blender/Natron/Playwright : manifests, scripts, OFL | 4,1 Go |
| `sd-cpp/` | README sd.cpp + DreamShaper 8 LCM, log de génération | 3,9 Go (binaire + GGUF) |
| `video-cpu-lot-a/` | README Wan 2.1 1.3B GGUF CPU, scripts de test, log | 4,6 Go (poids) |
| `comfyui/` | README (commit épinglé) + requirements du venv | 2,8 Go (clone + venv) |
| `liveportrait/`, `lotb-portrait-cpu/` | README d'état + requirements / script TPS maison | 2,3 Go / 79 Mo |
| `codacy/`, `verity/` | README + manifests npm épinglés + wrapper | 1,3 Go / 31 Mo |
| `interpolation-cpu/` | README mesuré + scripts DIS/RIFE | 46 Mo (binaire + modèles RIFE) |
| `context-mode/` | README + manifest npm (non branché) | 16 Mo |
| `svd/`, `hunyuan-cogvideox/` | notes de vérification (non installés localement) | — |
| `tests*/` | scripts de preuve + fixture CSV | médias de preuve |

## Reproduire

1. Lire le registre (§1 système, §2-4 socle, §8 design-motion, §10-25 lots).
2. Recréer chaque venv : `python3 -m venv <venv> && <venv>/bin/pip install -r <requirements.txt>`
   (respecter le pin `av==18.1.1` de venv-media).
3. `npm ci` dans les dossiers JS à partir des lockfiles épinglés.
4. Re-télécharger binaires/modèles depuis les **sources officielles** citées
   dans chaque README, vérifier les sha256 quand ils sont donnés.
5. Adapter les chemins `~/workspace/tools/...` des wrappers/scripts.
