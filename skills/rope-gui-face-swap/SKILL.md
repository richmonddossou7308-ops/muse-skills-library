# Rope GUI face swap

## Quand l'utiliser
- un éditeur vidéo GUI local rapide (lecteur temps réel, mapping multi-visages, occlusion CLIP) sous CUDA.
## Quand ne pas l'utiliser
- macOS/AMD ou un débutant sans GPU NVIDIA: configuré CUDA uniquement selon README.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- GPL-3.0 (Hillobar/Rope); modèle inswapper_128 InsightFace non commercial.
## Prérequis réels
- NVIDIA CUDA (Toolkit 11.8 dans les notes d'installation citées), Windows orienté .bat; threads selon VRAM (ex. 24 Go ~9 threads avec GFPGAN, README).
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Installer CUDA Toolkit documenté puis lancer Rope.bat (par l'utilisateur).
2. Définir dossiers Target Video, Source Faces, Video Output; Load Models.
3. Charger une vidéo, Find Target Faces sur une frame, mapper sources vers cibles.
4. Activer SWAP, prévisualiser en lecture, régler bornes et fondu.
5. Occlusion CLIP: Pos face/head, Neg hair/hand, gain et flou ajustés par plan.
6. Rendre en 720p et inspecter les occlusions main/cheveux.
## Paramètres réels
- Nombre de threads selon mémoire GPU; GFPGAN activable pour restauration.
- Bornes du visage source/cible et blending réglables.
- CLIP seg: mots positifs/négatifs, gain, blur des zones à protéger.
- Paramètres vidéo cible repris à l'export (versions récentes).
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
- Projet personnel fourni tel quel, support limité selon l'auteur.
- CUDA seulement: pas de repli propre AMD/Apple.
- Threads trop nombreux = saturation VRAM et plantage.
## Limites honnêtes
- Inswapper non commercial malgré GUI GPL.
- Interface dense, courbe d'apprentissage réelle.
## Source officielle consultée
- https://github.com/Hillobar/Rope (README/releases).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
