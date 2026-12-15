# DeepFaceLive temps réel

## Quand l'utiliser
- swap temps réel webcam/streaming sous Windows avec modèles DFM entraînés ou photo unique (Insight).
## Quand ne pas l'utiliser
- un montage vidéo hors ligne de haute qualité, ou macOS/Linux: Windows uniquement documenté.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- GPL-3.0 (dépôt iperov/DeepFaceLive, archivé novembre 2024); modèles fournis: vérifier chaque modèle, ne pas utiliser de visages réels sans consentement.
## Prérequis réels
- Windows 10, GPU DirectX 12 (RTX 2070+ / RX 5700 XT+ recommandé), CPU AVX moderne, 4 Go RAM, fichier d'échange 32 Go+ (README officiel).
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Mettre à jour les pilotes GPU DirectX 12.
2. Choisir la source: webcam ou vidéo; choisir détecteur, modèle DFM ou photo unique.
3. Régler fusion (merging) et sortie, tester en 720p avant direct.
4. Pour une identité précise, entraîner le DFM avec DeepFaceLab plutôt qu'un modèle public.
5. Étiqueter le flux comme synthétique quand il est partagé.
## Paramètres réels
- Face Animator: animer une photo statique, ~25 fps rapportés avec GPU 35 TFLOPS (README).
- Choix du dispositif de calcul et du détecteur selon latence/qualité.
- Paramètres de fusion par modèle: à régler par paire de visages.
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
- Archivé: aucune compatibilité garantie avec drivers récents.
- Modèles publics de personnes réelles: consentement absent = ne pas utiliser.
- Latence et scintillement en basse lumière.
## Limites honnêtes
- Windows 10 documenté seulement.
- Qualité temps réel inférieure à un rendu hors ligne soigné.
## Source officielle consultée
- https://github.com/iperov/DeepFaceLive (README).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
