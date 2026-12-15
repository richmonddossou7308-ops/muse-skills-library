# GHOST one-shot (ai-forever)

## Quand l'utiliser
- un swap one-shot image/vidéo sous licence permissive, ou les modèles ghost_1/2/3_256 dans FaceFusion pour un cadre commercial.
## Quand ne pas l'utiliser
- attendre une maintenance active du dépôt d'origine: code ancien, préférer l'intégration FaceFusion.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Apache-2.0 pour le dépôt ai-forever/ghost (anciennement sberbank-ai/sber-swap); README: pas de changement de visage sans consentement.
## Prérequis réels
- Dépôt d'origine: pile ancienne (ère CUDA 10.1, PyTorch 1.6 dans les exemples Docker communautaires); via FaceFusion: voir prérequis FaceFusion (8 Go VRAM min officiel).
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Voie recommandée: FaceFusion avec ghost_2_256 (modèle principal 2 blocs AAD) ou ghost_1/3 selon vitesse/qualité.
2. Voie dépôt: python inference.py --source_paths source.jpg --target_video cible.mp4 --out_video_name sortie.mp4.
3. Pour cibler une personne précise: --target_faces_paths avec un crop de son visage; sinon tous les visages détectés sont échangés.
4. Image vers image: ajouter --image_to_image True --target_image cible.jpg --out_image_name sortie.png.
5. Vérifier le rendu 720p, surtout bouche et regard.
## Paramètres réels
- --num_blocks 1|2|3 (générateurs U-Net; 2 = modèle principal), --backbone unet par défaut.
- --batch_size défaut 40 frames, --crop_size 224, --similarity_th 0.15 pour la sélection des visages cibles.
- --use_sr: super-résolution optionnelle après swap.
- --G_path: poids du générateur, défaut weights/G_unet_2blocks.pth.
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
- Environnement d'origine très ancien: conflits CUDA/PyTorch probables sur machine récente.
- Sans --target_faces_paths, tous les visages de la vidéo sont remplacés.
- Apache-2.0 du dépôt ne dispense pas de vérifier détecteur/restaurateur ajoutés autour.
## Limites honnêtes
- Maintenance du dépôt quasi arrêtée depuis 2022 selon revues citant GitHub.
- 256px natif dans FaceFusion: restauration souvent nécessaire en gros plan.
## Source officielle consultée
- https://github.com/ai-forever/ghost (README, inference.py).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
