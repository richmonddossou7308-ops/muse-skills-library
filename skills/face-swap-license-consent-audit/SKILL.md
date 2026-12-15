# Audit licence + consentement face swap

## Quand l'utiliser
- choisir un modèle de swap selon le cadre réel (personnel, recherche, client payant) et prouver consentement et licence avant production.
## Quand ne pas l'utiliser
- contourner une licence non commerciale, une détection ou un filigrane: refuser et proposer une voie licite.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Synthèse des licences vérifiées: GHOST Apache-2.0; REFace code MIT (dépendances à vérifier); FaceFusion OpenRAIL-AS + modèles variés; InSwapper/SimSwap/MegaFS/CSCS non commerciaux; BlendFace/HiFiFace poids flous.
## Prérequis réels
- Aucun GPU requis: audit documentaire avant installation; garder les pages de licence datées dans le dossier projet.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Qualifier l'usage: personnel, recherche, publication monétisée, client payant, publicité.
2. Identifier chaque couche: code de l'outil, poids du swapper, détecteur, restaurateur, datasets.
3. Classer chaque couche: permissive, copyleft, non commerciale, inconnue. Inconnue = bloquant pour client.
4. Recueillir le consentement documenté de chaque personne réelle (source et cible) et les droits sur les médias.
5. Choisir le modèle compatible le plus simple, ex. ghost_*_256 Apache-2.0 dans FaceFusion pour cadre commercial prudent.
6. Étiqueter le contenu synthétique selon la plateforme et la loi applicable, archiver preuves et versions.
## Paramètres réels
- Matrice: usage x modèle x licence x preuve (URL + date de consultation).
- Règle: une seule couche non commerciale contamine un livrable payant.
- Règle: code MIT/Apache ne blanchit jamais des poids non commerciaux.
- Règle: consentement source ET cible, pas seulement la personne dont on prend le visage.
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
- Croire un résumé de blog plutôt que le README/LICENSE officiel.
- Oublier détecteur (buffalo_l) et restaurateur dans la chaîne.
- Consentement oral non tracé pour un client ou une marque.
- Licences qui changent entre versions: re-vérifier à l'installation.
## Limites honnêtes
- Audit, pas un avis juridique: en cas d'enjeu, validation par un professionnel.
- Ne remplace pas les conditions des plateformes de publication.
## Source officielle consultée
- READMEs officiels cités dans les skills face swap associées.
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
