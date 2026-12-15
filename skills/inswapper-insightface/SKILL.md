# InSwapper InsightFace (inswapper_128)

## Quand l'utiliser
- comprendre et utiliser le modèle one-shot 128x128 à la base de Roop/FaceFusion/ReActor, en recherche non commerciale.
## Quand ne pas l'utiliser
- tout usage commercial, client payant ou publicité sans licence InsightFace séparée.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Code InsightFace MIT; poids inswapper_128.onnx et buffalo_l: recherche non commerciale uniquement (README officiel InsightFace); note 2025-11-24: contacter InsightFace pour licence inswapper commerciale.
## Prérequis réels
- ONNX Runtime (CPU ou GPU); sources secondaires rapportent ~4 Go VRAM en pratique (non garanti par l'éditeur); modèle ~529 Mo.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Vérifier d'abord le cadre: recherche/personnel non commercial, ou licence commerciale obtenue.
2. Préparer une photo source nette, visage de face, éclairage neutre.
3. Détection + alignement 5 points via buffalo_l, crop normalisé 128x128, inférence ONNX, recollage (paste-back).
4. Ajouter un restaurateur (GFPGAN/CodeFormer) seulement après contrôle du swap brut, licences vérifiées aussi.
5. Exporter en 720p et contrôler la cohérence sur les plans de profil.
## Paramètres réels
- Résolution interne fixe 128x128: la netteté finale vient du restaurateur, pas du modèle.
- fp16 (inswapper_128_fp16): plus rapide/léger sur GPU compatible, qualité proche.
- Seuil de détection du détecteur: trop bas = faux visages échangés dans la foule.
- Index de visage cible quand plusieurs personnes: verrouiller avant rendu long.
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
- Croire que MIT couvre les poids: faux, c'est le piège central.
- Miroirs communautaires du .onnx: provenance et licence non garanties.
- Visage source flou ou de profil: identité faible sur tout le clip.
- Mains/lunettes devant le visage: artefacts de masque fréquents.
## Limites honnêtes
- Non commercial sans licence séparée, sans exception pour les petits clients.
- 128px natif: mou sur gros plans 720p sans restauration.
- Cheveux, forme de tête et éclairage viennent de la cible, pas de la source.
## Source officielle consultée
- https://github.com/deepinsight/insightface (README, section License).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
