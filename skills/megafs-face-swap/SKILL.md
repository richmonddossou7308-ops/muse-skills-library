# MegaFS megapixel one-shot

## Quand l'utiliser
- étudier un swap 1024x1024 de recherche (StyleGAN2) et son jeu de données de détection de falsification.
## Quand ne pas l'utiliser
- une production vidéo ou un usage commercial: licence non commerciale et entrées type dataset.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- CC BY-NC 4.0 pour le système et le dataset (suivant CelebA-HQ); attribution requise, commercial interdit sans licence séparée.
## Prérequis réels
- Python 3.6, PyTorch 1.5.1, CUDA 10.1/10.2, StyleGAN2 externe (guide d'inférence); entrées CelebA-HQ 1024x1024 + masques CelebAMask-HQ 19 classes.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Préparer les données au format dataset: images 1024x1024 numérotées, masques sémantiques 19 classes alignés.
2. Lancer inference.py avec --swap_type ftm (principal), id injection ou lcr, --img_root et --mask_root, srcID/tgtID.
3. Comparer les trois modules de transfert sur la même paire source/cible.
4. Réduire proprement vers 720p pour le montage, sans upscale artificiel.
5. Documenter l'attribution CC BY-NC dans le dossier du projet.
## Paramètres réels
- --swap_type ftm|injection|lcr: Face Transfer Module, ID Injection, Latent Code Replacement.
- srcID/tgtID: identifiants entiers des images source et cible dans le dataset.
- Architecture: HieRFE (encodeur hiérarchique W++) + FTM + générateur StyleGAN2 figé.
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
- Ce n'est pas un outil vidéo: pas de timeline, pas de suivi temporel.
- Pile logicielle 2021: installation sur GPU récent incertaine.
- Dataset CelebA-HQ: ses propres conditions s'ajoutent à CC BY-NC.
## Limites honnêtes
- Non commercial, recherche et détection de deepfakes.
- Entrées contraintes au format CelebA-HQ/Mask, pas des photos libres sans préparation.
## Source officielle consultée
- https://arxiv.org/abs/2105.04932 et dépôt One-Shot-Face-Swapping-on-Megapixels (README/inference).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
