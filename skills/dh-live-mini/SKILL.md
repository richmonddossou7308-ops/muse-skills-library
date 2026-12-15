# DH_live_mini — digital human CPU/web temps réel

Source lue : https://github.com/kleinlee/dh_live/blob/HEAD/README_en.md

## Ce que le modèle fait vraiment
Animation 2D depuis vidéo/avatar préparé + audio, sans entraînement individuel. Ce n'est pas de la diffusion photoréaliste ni du doublage d'une vidéo existante : résolution visage 128 annoncée, bouche pilotée très légèrement.

## Use when
- Voir description : cas léger/CPU précis de ce modèle.

## Not for
- Qualité diffusion 2025, corps photoréaliste, doublage vidéo existante.

## Licence vérifiée
MIT License selon README_en ; MAIS application commerciale de la partie web/avatar = autorisation logo/licence via matesx.com selon README, à vérifier avant vente.

## Prérequis réels et machine utilisateur
CPU faisable : support CPU ajouté 2025-03-11, inférence web sans GPU temps réel mobile annoncée, 39 Mflops/frame, ressources web compressibles ~3 Mo ; DH_live complet = 256 visage, GPU série 30+ ; machine utilisateur 4 cœurs/2,1 Go RAM dispo = candidat le plus réaliste, à tester court.
Machine réelle : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, aucun GPU. Guide seulement : aucun poids, script, compte ou paiement sans accord explicite.

## Entrées
avatar/vidéo préparée selon le parcours DH_live_mini, audio ou chaîne dialogue vad-asr-llm-tts ; checkpoints sur BaiduDrive/GoogleDrive selon README.
Voix finale entière, jamais découpée mot à mot.

## Étapes concrètes
1. Lire README_en et la partie autorisation commerciale web avant tout usage client.
2. Cloner kleinlee/DH_live après accord ; conda dh_live Python 3.11.
3. Sans GPU : installer PyTorch CPU (pip install torch) au lieu de la roue cu124, puis requirements.txt.
4. Télécharger les checkpoints depuis les liens officiels du README dans checkpoint/.
5. Tester la démo web/inférence mini sur 5 s, mesurer fps et RAM sur la machine réelle, exporter/composer 720p sans filigrane si l'autorisation le permet.

## Paramètres réels documentés
- DH_live_mini : 39 Mflops/frame, visage 128, sans entraînement
- DH_live : 55046 Mflops/frame, visage 256, GPU 30-series+
- web_demo/server_realtime.py : dialogue temps réel vad-asr-llm-tts-digital human
- PyTorch CPU : pip install torch ; GPU : roue cu124
- Ne pas inventer de paramètre absent du README ou de --help.

## Règles utilisateur
- 720p par défaut en composition finale, aucun filigrane sauf accord explicite.
- Tester 3-5 s français avec bilabiales avant durée complète.
- Mesurer fps et RAM réelle sur la machine partagée.

## Pièges
- Résolution visage 128 : bouche petite en 720p vertical, cadrage à composer.
- Logo/autorisation commerciale web : ne pas promettre sans filigrane commercial sans lire l'autorisation.
- Checkpoints hors GitHub (Baidu/Google Drive) : provenance à vérifier.
- Qualité 2D très inférieure à InfiniteTalk/Hallo3.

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
