# Deep-Live-Cam temps réel

## Quand l'utiliser
- swap webcam/vidéo/image en une photo, maintenu, avec mouth mask et face mapping multi-personnes.
## Quand ne pas l'utiliser
- un usage commercial reposant sur inswapper sans licence, ou contourner son filtre de contenu.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Code AGPL-3.0 (hacksider/Deep-Live-Cam); modèles InsightFace rappelés non commerciaux recherche dans les crédits; édition Ultimate payante séparée, hors dépôt.
## Prérequis réels
- Python 3.11-3.14 (3.14 recommandé selon guides récents), git, ffmpeg; GPU recommandé (CUDA/CoreML), CPU possible mais lent; modèles GFPGAN + inswapper_128_fp16 dans models/.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Cloner le dépôt officiel, créer un venv, pip install -r requirements.txt (par l'utilisateur).
2. Placer les modèles documentés dans models/ depuis les liens officiels.
3. Lancer python run.py, ou --execution-provider cuda sur NVIDIA.
4. Choisir visage source, cible webcam/vidéo/image, activer mouth mask si la parole doit rester précise.
5. Face mapping pour plusieurs personnes; many faces seulement si voulu pour tout le cadre.
6. Capturer via OBS si besoin, sortie 720p, étiquetage synthétique.
## Paramètres réels
- --execution-provider cuda|coreml|cpu selon machine.
- Mouth Mask: conserve la bouche d'origine pour les mouvements de lèvres.
- Face Mapping / Many Faces: affectation par personne détectée.
- Enhancer GFPGAN optionnel après swap.
## Règles utilisateur (toujours)
- Sortie vidéo en 720p (720x1280 vertical ou 1280x720 horizontal), jamais HD imposée.
- Aucun filigrane ajouté par nous; ne jamais retirer le filigrane d'autrui.
- Personnage cohérent: même identité source sur tout le clip, vérifier les changements de plan.
- Tester d'abord sur 3-5 secondes représentatives (profil, occlusion, bouche ouverte) avant le rendu complet.
- Garder l'original intact; travailler sur une copie et nommer les sorties avec modèle + date.
## Critères qualité avant livraison
- Identité reconnaissable sans déformation des yeux, dents et ligne de mâchoire.
- Aucun scintillement temporel majeur, aucun bord de masque visible en pause image.
- Teinte de peau et éclairage raccordés au plan cible, cheveux et oreilles non mangés.
- Audio d'origine conservé tel quel sauf demande contraire; durée et fps inchangés.
- Si un plan échoue (profil extrême, main devant le visage), le signaler au lieu de le masquer.
## Pièges
- Sites homonymes et copies payantes: ne télécharger que depuis le dépôt/site officiel.
- AGPL: service réseau dérivé = obligations de source.
- Filtre de contenu intégré: ne pas chercher à le désactiver.
## Limites honnêtes
- Modèle inswapper non commercial malgré code AGPL.
- Temps réel = compromis qualité, surtout profils et occlusions.
## Source officielle consultée
- https://github.com/hacksider/Deep-Live-Cam (README).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
