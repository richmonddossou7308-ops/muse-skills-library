# Ultralight Digital Human — entraînement par personne, inférence légère

Source lue : https://repopicks.com/p/anliyuan__ultralight-digital-human/

## Ce que le modèle fait vraiment
Modèle individuel entraîné sur vidéo d'une personne (3-5 min, visage entier, son propre), puis bouche pilotée par nouvel audio. Pas photo+audio instantané, pas doublage généraliste.

## Use when
- Voir description : cas léger/CPU précis de ce modèle.

## Not for
- Qualité diffusion 2025, corps photoréaliste, doublage vidéo existante.

## Licence vérifiée
Licence floue : badge Apache-2 dans README mais aucun fichier LICENSE relevé dans le dépôt anliyuan/Ultralight-Digital-Human ; ne pas utiliser commercialement sans clarification écrite.

## Prérequis réels et machine utilisateur
Entraînement/prétraitement : NVIDIA CUDA (Python 3.10, PyTorch CUDA) ; inférence annoncée temps réel mobile, visage 160, 1100 Mflops/frame selon comparatif DH_live ; machine utilisateur sans GPU = entraînement local impossible, inférence légère seulement après modèle entraîné ailleurs.
Machine réelle : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, aucun GPU. Guide seulement : aucun poids, script, compte ou paiement sans accord explicite.

## Entrées
vidéo 3-5 min d'une seule personne consentante, visage visible, audio propre ; fichier manuel Google Drive dans data_utils/ selon README ; audio de test.
Voix finale entière, jamais découpée mot à mot.

## Étapes concrètes
1. Obtenir consentement écrit de la personne filmée pour entraînement et propos générés.
2. Cloner anliyuan/Ultralight-Digital-Human après accord ; conda Python 3.10 PyTorch CUDA sur machine GPU de location.
3. Placer le fichier data_utils/ depuis le lien officiel, lancer prétraitement puis train.py selon README.
4. Inférence : python inference.py --asr hubert --dataset ... --audio_feat audio_hu.npy selon README, puis remux audio ffmpeg.
5. Exporter 720p composé sans filigrane seulement après clarification licence.

## Paramètres réels documentés
- --asr hubert dans l'exemple d'inférence
- --audio_feat fichier .npy de traits audio
- pth2onnx.py : export ONNX pour déploiement léger
- Visage 160, entraînement individuel obligatoire
- Ne pas inventer de paramètre absent du README ou de --help.

## Règles utilisateur
- 720p par défaut en composition finale, aucun filigrane sauf accord explicite.
- Tester 3-5 s français avec bilabiales avant durée complète.
- Mesurer fps et RAM réelle sur la machine partagée.

## Pièges
- Pas de LICENSE : risque commercial réel.
- Démo historique avec présentateur sans permission signalée : ne jamais reproduire ce modèle d'usage.
- Un modèle par personne : pas d'avatar générique instantané.
- Auteur pointe vers FeatherTalk plus récent : vérifier maintenance.

## Critères qualité
Bouche synchronisée à la voix entière, pas de saccade, identité avatar stable, audio intact, fichier lisible téléphone, aucun filigrane non autorisé.

## Limites et consentement
Léger veut dire résolution/expressivité limitées face aux modèles diffusion GPU. Consentement explicite de toute personne réelle filmée, entraînée ou doublée ; refuser usurpation et propos trompeurs.

## Alternatives
Qualité supérieure GPU : InfiniteTalk, Hallo3, Wan2.2-S2V. Duix-Avatar écarté ici : GPU NVIDIA obligatoire, RTX 4070 et 32 Go RAM recommandés, licence custom.

## Protocole de test sur la machine réelle
1. Fermer les autres charges lourdes : seulement ~2,1 Go RAM disponibles.
2. Tester 5 secondes de français avec bilabiales, voyelles ouvertes et un silence.
3. Mesurer temps de génération, fps effectif et RAM de pointe.
4. Vérifier bouche fermée sur p, b, m et absence de décalage audio croissant.
5. Composer en 720p vertical sans étirer le visage ; fond propre derrière l'avatar.
6. Comparer honnêtement avec un échantillon GPU InfiniteTalk avant promesse client.
7. Si le test échoue, ne pas insister localement : location GPU courte ou modèle hébergé validé.
8. Archiver paramètres, version du dépôt et licence lue avec le rendu de test.
