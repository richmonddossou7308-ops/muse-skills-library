# VisoMaster Fusion desktop

## Quand l'utiliser
- un studio desktop multi-modèles (Inswapper, InStyleSwapper, SimSwap, GhostFace, CSCS, DFM) avec masques fins et webcam.
## Quand ne pas l'utiliser
- un usage commercial sans trier la licence de chaque modèle, ou télécharger depuis des sites homonymes non affiliés.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- GPL-3.0 pour VisoMaster/VisoMaster-Fusion; chaque modèle garde sa licence (SimSwap/CSCS/Inswapper non commerciaux, Ghost Apache-2.0, AlphaFace dépôt MIT mais poids à vérifier).
## Prérequis réels
- Windows + NVIDIA orienté; lanceur portable installant Python 3.12, Git, FFmpeg, PyTorch/CUDA/TensorRT; providers CUDA/TensorRT/CPU; modèles volumineux (script complet ~16 Go rapporté).
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Ne télécharger que depuis le dépôt officiel VisoMasterFusion/VisoMaster-Fusion.
2. Lancer le lanceur portable ou l'installation manuelle conda documentée.
3. Télécharger les modèles nécessaires seulement (download_models.py), pas tout par défaut si disque limité.
4. Mapper référence vers visage cible, choisir le modèle selon licence et qualité.
5. Régler masques par partie du visage et occlusion XSeg, restaurateur en dernier.
6. Rendre 720p, contrôler identité et bords sur plusieurs plans.
## Paramètres réels
- Modèles: Inswapper128, InStyleSwapper256 A/B/C, SimSwap512, GhostFace v1-v3, CSCS, DFM, AlphaFace selon version.
- Provider TensorRT par défaut dans Fusion, CUDA/CPU en repli.
- Expression Restorer et Face Editor LivePortrait pour expression/pose.
- Paramètres très nombreux (427 dans Fusion v3.12.3 rapportés): changer un réglage à la fois.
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
- Sites visomaster.com/.org signalés non affiliés par le README Fusion.
- 16 Go de modèles: disque et temps de téléchargement à prévoir.
- GPL-3.0 du code ne blanchit aucun modèle non commercial.
## Limites honnêtes
- Windows/NVIDIA d'abord; autres plateformes limitées.
- Complexité élevée, risque de sur-réglage incohérent entre plans.
## Source officielle consultée
- https://github.com/VisoMasterFusion/VisoMaster-Fusion (README).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
