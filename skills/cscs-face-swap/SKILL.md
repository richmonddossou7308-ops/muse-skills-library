# CSCS identity-preserving swap

## Quand l'utiliser
- comparer un modèle de recherche 2024 axé préservation d'identité, via dépôt officiel ou VisoMaster.
## Quand ne pas l'utiliser
- un usage commercial: académique non commercial uniquement.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Recherche académique seulement, code et poids libres pour non-commercial (README ICTMCG/CSCS, ACM Transactions on Graphics 2024).
## Prérequis réels
- Environnement de recherche du dépôt; aucun prérequis GPU/VRAM officiel retrouvé dans les sources consultées.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Lire le README officiel et la citation requise avant essai.
2. Préparer paires source/cible propres, même cadrage pour comparer aux autres modèles.
3. Via VisoMaster: CSCS utilise son propre ArcFace + adaptateur d'identité, téléchargé au premier usage.
4. Mesurer identité et attributs cible sur poses variées, pas seulement de face.
5. Garder le résultat en cadre recherche, sortie 720p si montage de test.
## Paramètres réels
- Dual surrogate generative models: identité préservée par modèles substituts duaux (papier).
- Encodeur CSCS ArcFace + identity adapter dans l'intégration VisoMaster.
- Aucun paramètre grand public documenté ici: suivre le dépôt, ne pas inventer.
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
- Licence académique stricte malgré disponibilité des poids.
- Intégration tierce: vérifier que les poids sont bien ceux du dépôt officiel.
- Benchmarks papier ne garantissent pas la vidéo réelle.
## Limites honnêtes
- Non commercial, recherche.
- Maintenance et support limités.
## Source officielle consultée
- https://github.com/ICTMCG/CSCS (README).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
