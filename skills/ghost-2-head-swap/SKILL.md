# GHOST 2.0 head swap

## Quand l'utiliser
- échanger une tête entière (pas seulement le visage interne) sur image, poses extrêmes, fondu avec fond et teinte de peau.
## Quand ne pas l'utiliser
- un swap vidéo temps réel ou un pipeline simple: c'est un modèle de recherche image.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Apache-2.0 (dépôt ai-forever/ghost-2.0); README: pas de changement de tête sans consentement.
## Prérequis réels
- Conda python=3.10, face-alignment, facenet_pytorch, fvcore, pytorch3d (nightly), numpy==1.23.1 imposé après installation (README).
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Créer l'environnement conda python=3.10 et installer dans l'ordre du README (pytorch3d nightly inclus).
2. Réinstaller numpy==1.23.1 comme indiqué, sinon incompatibilités.
3. Inférence: python inference.py --source source.jpg --target cible.jpg --save_path result.png, ou le notebook inference.ipynb.
4. Comparer avec un swap visage classique: ici cheveux/forme de tête suivent davantage la source.
5. Intégrer l'image validée dans le montage 720p sans réétirer.
## Paramètres réels
- Modules Aligner (réanimation de tête, identité multi-échelles) + Blender (fondu fond/peau).
- Entraînement: VoxCeleb2 structuré person_id/video_folder en h5, prétraitement preprocess_image.py.
- Aucun paramètre vidéo documenté: traiter image par image si vidéo, avec risque de scintillement.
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
- Installation fragile (pytorch3d nightly, numpy épinglé): réserver à une machine de test.
- Head swap change la silhouette: raccord cou/épaules à inspecter.
- Ne pas confondre avec GHOST 1 (face swap) ni ghost_2_256 de FaceFusion.
## Limites honnêtes
- Recherche image, pas un remplaçant AKOOL vidéo clé en main.
- Maintenance et VRAM non garanties par le README.
## Source officielle consultée
- https://github.com/ai-forever/ghost-2.0 (README).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
