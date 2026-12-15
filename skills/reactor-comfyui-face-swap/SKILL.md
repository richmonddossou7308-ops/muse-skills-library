# ReActor nœuds ComfyUI

## Quand l'utiliser
- swap dans un graphe ComfyUI existant (génération puis remplacement), restauration et FaceBoost intégrés.
## Quand ne pas l'utiliser
- un usage commercial avec inswapper, ou du contenu 18+: détecteur de nudité intégré.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- GPL-3.0 pour les nœuds ComfyUI-ReActor (Gourieff); modèles inswapper_128/buffalo_l non commerciaux; HyperSwap ResearchRAIL via FaceFusion Labs.
## Prérequis réels
- ComfyUI installé; modèles dans ComfyUI/models/insightface (inswapper) et models/hyperswap; ROCm/CoreML supportés depuis 0.5.2 selon guides.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Installer via ComfyUI Manager (ReActor) ou cloner dans custom_nodes puis install.bat sous Windows.
2. Vérifier la présence de inswapper_128.onnx et buffalo_l, sinon les placer aux dossiers documentés.
3. Graphe minimal: Load Image cible + Load Image source -> ReActor Fast Face Swap -> Save Image.
4. Régler restauration, index de visages et poids de swap avant un lot vidéo.
5. Exporter les frames en 720p et contrôler la continuité.
## Paramètres réels
- swap_model inswapper_128.onnx par défaut; facedetection retinaface_resnet50.
- face_restore_model codeformer-v0.1.0.pth ou GFPGAN, face_restore_visibility 1, codeformer_weight 0.5 en départ.
- input_faces_index/source_faces_index: 0 = premier visage, listes possibles (ex. 0,1).
- ReActorSetWeight: force 0-100% par pas de 12,5%; FaceBoost: restaurer/agrandir avant recollage.
- detect_gender_input/source: restreindre par genre détecté en foule.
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
- Build InsightFace Windows capricieux: suivre le troubleshooting officiel, pas des DLL aléatoires.
- Restauration trop forte = visage plastique, identité déformée.
- GPL-3.0 + licences modèles: deux couches à respecter.
## Limites honnêtes
- Post-traitement d'images/frames, pas un générateur vidéo.
- 128px natif inswapper, HyperSwap 256 si licence acceptée.
## Source officielle consultée
- https://github.com/Gourieff/ComfyUI-ReActor (README).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
