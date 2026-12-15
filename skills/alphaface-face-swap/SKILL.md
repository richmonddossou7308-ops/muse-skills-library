# AlphaFace 256 (2026)

## Quand l'utiliser
- un swapper récent robuste aux poses, 256x256, via VisoMaster Fusion ou le dépôt officiel, en vérifiant les poids.
## Quand ne pas l'utiliser
- affirmer un droit commercial sur les poids sans preuve: les sources divergent (dépôt MIT, poids classés non commerciaux ailleurs).
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Dépôt officiel andrewyu90/Alphaface_Official rapporté MIT; FaceFusion classe alphaface_256 non commercial et un autre outil aussi: traiter les poids comme non commerciaux jusqu'à clarification écrite.
## Prérequis réels
- ONNX ~529 Mio dans VisoMaster Fusion, encodeur ArcFace W600K réutilisé, matrice de reprojection emp.npy; VRAM officielle non retrouvée.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Lire le papier arXiv:2601.16429 (2026) et le dépôt officiel avant essai.
2. Via VisoMaster Fusion: sélectionner AlphaFace dans la liste des swappers, aucun réglage dédié selon sa doc.
3. Si le fichier manque: python download_models.py (doc Fusion).
4. Comparer poses difficiles contre ghost_2_256 et hyperswap sur le même extrait.
5. Documenter la licence retenue avant tout usage client; en cas de doute, rester non commercial.
## Paramètres réels
- Résolution 256, option 512/Auto par tuilage dans certains outils.
- Identité lue via l'embedding ArcFace Inswapper/W600K, reprojetée par emp.npy 512x512.
- FP16 via TensorRT dans Fusion (allowlist), graphe FP32 d'origine.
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
- Divergence de licence code vs poids: le piège principal.
- Modèle très récent: peu de recul, exports ONNX communautaires variables.
- Ne pas confondre forte ressemblance et droit d'usage.
## Limites honnêtes
- Preuve commerciale des poids non établie dans les sources consultées.
- Écosystème d'intégration encore jeune.
## Source officielle consultée
- https://arxiv.org/abs/2601.16429 et docs AlphaFace de VisoMaster Fusion.
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
