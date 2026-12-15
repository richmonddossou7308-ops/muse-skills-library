# REFace diffusion face swap (WACV 2025)

## Quand l'utiliser
- un swap image réaliste par diffusion, robuste pose/couleur/occlusion, pouvant aussi transférer cheveux et accessoires.
## Quand ne pas l'utiliser
- du temps réel ou de la vidéo longue image par image sans budget calcul: diffusion = secondes par image.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- MIT selon le README du dépôt officiel Sanoojan/REFace (vérifier aussi les dépendances et checkpoints téléchargés séparément).
## Prérequis réels
- Conda dédié (setup.sh du dépôt), checkpoints et dépendances à télécharger aux chemins indiqués; VRAM non annoncée dans les sources consultées; papier: 512x512 en 4,7 s rapportées.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Créer l'environnement conda REFace et lancer sh setup.sh selon le README.
2. Télécharger le checkpoint entraîné et les dépendances aux emplacements documentés.
3. Démo GUI: sh Demo.sh pour tester des images individuelles.
4. Benchmark: scripts/inference_test_bench.py sur dataset avec masques faciaux préparé.
5. Valider identité/pose sur images avant d'envisager une séquence 720p.
## Paramètres réels
- Reformulation en inpainting auto-supervisé à l'entraînement, DDIM différentiable dans la boucle.
- Traits CLIP désenchevêtrés pose vs identité.
- Entraînement CelebAHQ via main.py --logdir models/REFace/ (exemple du README).
- Évaluation rapportée: FFHQ/CelebA, récupération d'identité élevée au papier.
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
- Checkpoints hébergés hors dépôt: provenance et licence à vérifier un par un.
- Peut transférer cheveux/accessoires: vérifier que c'est voulu, pas un défaut.
- MIT du code ne couvre pas automatiquement datasets et modèles tiers.
## Limites honnêtes
- Image d'abord; vidéo = coût et scintillement à évaluer.
- Installation recherche, pas un installeur grand public.
## Source officielle consultée
- https://github.com/Sanoojan/REFace (README, WACV 2025).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
