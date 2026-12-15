# HiFiFace 256 (implémentation non officielle)

## Quand l'utiliser
- étudier un swap guidé forme 3D et priors sémantiques, ou hififace_unofficial_256 dans FaceFusion.
## Quand ne pas l'utiliser
- un usage commercial fondé sur le seul BSD du code: la licence des poids FaceFusion est inconnue.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Code maum-ai/hififace BSD-3-Clause (implémentation non officielle du papier IJCAI 2021); poids hififace_unofficial_256 classés licence inconnue par FaceFusion.
## Prérequis réels
- PyTorch Lightning, modèle 256x256, Docker documenté (docker build -t hififace:latent .); entraînement VGGFace2 dans cette implémentation.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Distinguer papier officiel, implémentation non officielle et poids ONNX tiers.
2. Essai rapide via FaceFusion hififace_unofficial_256 en cadre non commercial prudent.
3. En autonome: suivre le README maum-ai (Docker, checkpoints), vérifier la provenance des poids.
4. Comparer forme du visage source conservée vs ghost/simswap sur mêmes paires.
5. Exporter 720p seulement après contrôle des bords et de la mâchoire.
## Paramètres réels
- Modèle 256x256 guidé par forme 3D et prior sémantique (papier).
- Pixel boost FaceFusion possible sur les modèles 256, coût VRAM à surveiller.
- Aucun réglage d'identité grand public documenté dans les sources consultées.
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
- BSD du code ne couvre pas des poids d'origine inconnue.
- Implémentation non officielle: écarts au papier possibles.
- Ancienneté (2021-2023) face aux modèles 256 récents.
## Limites honnêtes
- Licence des poids à clarifier avant client.
- Recherche, pas un produit maintenu.
## Source officielle consultée
- https://github.com/maum-ai/hififace (README, BSD-3-Clause).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
