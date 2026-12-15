# DeepFaceLab modèle entraîné

## Quand l'utiliser
- la plus haute qualité sur une paire d'identités précise, avec entraînement dédié et contrôle fin extraction/alignement/conversion.
## Quand ne pas l'utiliser
- un swap one-shot rapide ou un nouveau projet sans accepter un dépôt archivé.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- GPL-3.0 (dépôt iperov/DeepFaceLab, archivé en novembre 2024 selon revues citant GitHub); modèles entraînés et données: droits séparés.
## Prérequis réels
- GPU CUDA pour entraînement (VRAM non annoncée dans les sources consultées); beaucoup de données faciales propres des deux identités et du temps GPU.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Constituer des jeux de visages source et cible variés (poses, expressions, éclairages), consentement documenté.
2. Extraction et alignement des visages, tri des faux positifs et doublons.
3. Entraîner le modèle de la paire, surveiller les aperçus, arrêter avant surapprentissage.
4. Conversion sur la vidéo cible, réglage masque/couleur, puis export 720p.
5. Archiver modèle, réglages et licences dans le dossier projet.
## Paramètres réels
- Résolution du modèle entraîné: compromis qualité/temps/VRAM à tester sur la machine réelle.
- Masque XSeg pour occlusions (mains, cheveux, lunettes).
- Correction couleur et fondu des bords à la conversion.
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
- Dépôt archivé: pas de correctifs, compatibilité drivers à tester.
- Peu de données source = identité instable dès que la pose change.
- GPL-3.0: obligations si redistribution d'un dérivé.
## Limites honnêtes
- Heures à jours de préparation/entraînement selon matériel.
- Un modèle = une paire d'identités, pas un swap universel.
## Source officielle consultée
- https://github.com/iperov/DeepFaceLab (README, licence GPL-3.0).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
