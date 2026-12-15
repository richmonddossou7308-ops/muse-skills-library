# FaceFusion face swap local

## Quand l'utiliser
- remplacer AKOOL en local avec une plateforme maintenue, choix de modèles et processeurs empilables (swap, enhancer, lip sync).
## Quand ne pas l'utiliser
- un simple échange ponctuel sans installation, ou un usage commercial sans vérifier la licence du modèle choisi.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Code OpenRAIL-AS (restrictions d'usage, pas MIT); chaque modèle a sa licence: ghost_*_256 Apache-2.0, hyperswap_* ResearchRAIL, inswapper/simswap/blendswap/alphaface non commerciaux, hififace_unofficial/uniface inconnues (page licences FaceFusion, vérifiée via sources citant docs officielles).
## Prérequis réels
- Python 3.12 (conda, pip 25.0), Git, FFmpeg; GPU 8 Go VRAM minimum selon FAQ officielle, 12 Go+ confortable; CPU/CoreML/DirectML/MIGraphX/OpenVINO/CUDA selon machine.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Créer l'environnement conda python=3.12 puis cloner le dépôt officiel facefusion/facefusion (par l'utilisateur, jamais de script tiers).
2. Installer le runtime adapté: python install.py default|cuda@12|directml|migraphx|openvino selon le matériel (syntaxe des versions récentes; vérifier le README de la version installée).
3. Lancer l'UI: python facefusion.py run --open-browser, ou le mode headless pour un lot.
4. Choisir le processeur face_swapper, ajouter face_enhancer seulement si le visage est mou.
5. Pour un usage commercial, choisir ghost_1/2/3_256 (Apache-2.0) et documenter le choix; sinon assumer la licence du modèle.
6. Prévisualiser, régler la sélection du visage cible, puis rendre en 720p.
## Paramètres réels
- --processors face_swapper face_enhancer (empilables, ordre = ordre d'exécution).
- Modèle swapper: hyperswap_1a_256 par défaut (ResearchRAIL) — le changer si licence commerciale requise.
- Pixel boost: résolution interne du swap de 128x128 jusqu'à 1024x1024; monter seulement si VRAM suffisante.
- Poids du swap (face swapper weight): force du remplacement, baisser si l'identité écrase l'expression.
- Mode headless: python facefusion.py headless-run -s source.jpg -t cible.mp4 -o sortie.mp4 --processors face_swapper.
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
- Confondre licence du code et licence des modèles: l'erreur la plus coûteuse.
- Installer le mauvais runtime ONNX (CUDA vs DirectML) donne un repli CPU silencieux et très lent.
- Filtre de contenu intégré non désactivable: ne pas chercher à le contourner.
- Les tutoriels anciens citent inswapper par défaut et 4 Go VRAM: périmés.
## Limites honnêtes
- Installation technique, non recommandée aux débutants selon le README.
- 8 Go VRAM minimum officiel; en dessous, échecs ou lenteur extrême.
- Licences modèles à revérifier à chaque version.
## Source officielle consultée
- https://github.com/facefusion/facefusion (README, FAQ, page licences via docs officielles).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
