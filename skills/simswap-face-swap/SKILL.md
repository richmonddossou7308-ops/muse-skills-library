# SimSwap (256 / 512 HQ)

## Quand l'utiliser
- comparer un modèle de recherche one-shot image+vidéo, ou l'essayer via FaceFusion (simswap_256, simswap_unofficial_512).
## Quand ne pas l'utiliser
- un usage commercial ou un rendu client: licence non commerciale.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- CC-BY-NC 4.0, usage académique et non commercial uniquement (README officiel neuralchen/SimSwap).
## Prérequis réels
- Python 3.6+, PyTorch 1.5+, torchvision, OpenCV, insightface, timm==0.5.4; GPU >=3 Go mémoire selon guide de préparation; testé Windows/Ubuntu.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Préférer l'essai via FaceFusion pour éviter l'environnement ancien, en notant la licence NC.
2. En autonome: suivre Preparation puis Inference du dépôt officiel, modèle 224/256 ou bêta 512 (crop_size 512).
3. Choisir le mode de fusion: masque recommandé pour meilleur rendu, bounding-box en alternative.
4. Sélectionner les visages: plus haute confiance, tous, ou indices spécifiés (multiples possibles).
5. Contrôler identité et bords sur un extrait avant vidéo complète 720p.
## Paramètres réels
- crop_size 512 pour le modèle SimSwap-HQ bêta entraîné sur VGGFace2-HQ.
- Mode masque vs bounding-box pour recoller le visage.
- Entraînement seulement: batch >1 obligatoire, >16 recommandé, 400k-800k itérations conseillées (README).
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
- Dépendances anciennes (timm épinglé) qui cassent sur Python récent.
- ArcFace checkpoint à retélécharger si ancienne copie (note du README).
- Projet au ralenti: dernier changement de code rapporté en 2023.
## Limites honnêtes
- Non commercial strict (CC-BY-NC 4.0).
- 512 = bêta, pas un modèle de production garanti.
## Source officielle consultée
- https://github.com/neuralchen/SimSwap (README).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
