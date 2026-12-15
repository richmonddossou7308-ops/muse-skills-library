# Auditer un workflow ComfyUI vidéo avant exécution
## Avant tout lancement
1. Identifier le modèle exact et sa variante (taille, quantification FP8/GGUF, T2V ou I2V).
2. Lister les fichiers requis : diffusion, VAE, encodeur texte, LoRA, upscaler ; poids total et source officielle.
3. Vérifier la VRAM annoncée pour la résolution et le nombre de frames visés, pas pour le minimum marketing.
4. Vérifier la licence du modèle et des LoRA pour l'usage prévu (commercial ou non).
5. Lister les custom nodes : origine, maintenance, code exécuté ; ne jamais installer un node inconnu sans lecture.
## Paramètres qui font exploser la mémoire
- Résolution et frames : 720p × 121 frames n'a rien à voir avec 480p × 49 frames.
- Attention type, offload modèle/texte, VAE tiling : noter les réglages du workflow d'origine.
- Batch > 1 et previews vidéo : désactiver pour le premier essai.
## Essai borné
1. Premier run : 480p, frames réduites, seed fixe, un seul clip de 5 s.
2. Mesurer temps, VRAM pic et qualité ; extrapoler avant de lancer une série.
3. Monter en 720p seulement si la marge mémoire et le temps sont acceptables.
4. Journaliser workflow JSON versionné avec le clip produit : reproductibilité.
## Sur machine sans GPU
- L'audit conclut honnêtement « non exécutable ici » et renvoie vers l'hébergé ou un GPU loué avec accord.
- Ne pas télécharger des dizaines de Go de poids pour un modèle qui ne tournera pas.
## Pièges
- Workflow « 8 Go » qui suppose offload + RAM système énorme et 20 min/clip.
- Nodes qui téléchargent des modèles depuis des miroirs non officiels.
- LoRA personnage entraîné sur une vraie personne sans consentement.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Identifier modèle, variante, quantification et type T2V/I2V du workflow.
2. Lister fichiers requis, poids total et sources officielles de téléchargement.
3. Vérifier VRAM pour la résolution et les frames visés, offload compris.
4. Lire les custom nodes avant installation : origine et code exécuté.
5. Premier essai borné : 480p, frames réduites, seed fixe, un clip.
6. Journaliser le workflow JSON versionné avec le clip produit.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : comfyui-video-pipeline, local-video-models-cpu-reality.
- Lip-sync, avatar parlant et face swap relèvent des skills de la vague 24 : ne pas les dupliquer ici.

## Journal à tenir
- Date, projet, plan concerné et objectif du clip en une ligne.
- Outil et modèle exacts, palier utilisé (gratuit ou payant) et quota consommé.
- Image de départ ou référence utilisée, avec son nom de fichier versionné.
- Prompt exact envoyé, sans retouche après coup dans le journal.
- Verdict : retenu, corrigé au montage ou rejeté, avec le motif en clair.
- Fichier livré : nom, durée, résolution, poids et loudness mesurés.
## Sources et vérification
- Prix, quotas, filigranes et prérequis matériels changent vite : relire la page officielle le jour même.
- Dater toute affirmation chiffrée et indiquer où elle a été lue.
- Ne jamais transformer une estimation de blog en promesse faite à l'utilisateur.
- En cas de contradiction entre sources, annoncer la fourchette et le test qui tranche.
