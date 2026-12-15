# Roop (legacy, archivé)

## Quand l'utiliser
- comprendre un ancien projet Roop ou migrer un workflow Roop existant vers FaceFusion/ReActor.
## Quand ne pas l'utiliser
- une nouvelle installation de production: le projet est archivé et non maintenu.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Extension WebUI s0md3v/roop: AGPL-3.0; modèles InsightFace utilisés: non commerciaux (recherche).
## Prérequis réels
- Ancien environnement AUTOMATIC1111 WebUI; dépendances figées, compatibilité non garantie avec les versions récentes.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Identifier ce qui est réellement installé: extension WebUI images (dépôt actuel archivé) vs ancien outil vidéo autonome des tutoriels.
2. Ne pas télécharger de forks douteux ni de sites homonymes non affiliés.
3. Inventorier les réglages utilisés (visage source, restauration, index) avant migration.
4. Recréer le workflow dans FaceFusion (processeurs) ou ReActor (nœuds ComfyUI).
5. Comparer sur le même extrait 720p avant d'abandonner l'ancien rendu.
## Paramètres réels
- Remplacement de visages spécifiques par index dans l'extension WebUI.
- Si rien n'est échangé sans erreur: image jugée NSFW par le filtre ou aucun visage détecté (README).
- Restauration faciale optionnelle après swap, comme dans les outils successeurs.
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
- Suivre un tutoriel python run.py alors que le dépôt actuel est une extension WebUI.
- roop-unleashed: dépôt désactivé par GitHub selon sources récentes, à éviter.
- Aucune mise à jour de sécurité: ne pas exposer en service réseau.
## Limites honnêtes
- Archivé par l'auteur (arrêt de développement annoncé), lecture seule.
- Licence modèle non commerciale inchangée malgré l'archivage.
## Source officielle consultée
- https://github.com/s0md3v/roop (README d'archivage).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
