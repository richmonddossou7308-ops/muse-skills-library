# LiteAvatar — avatar 2D temps réel CPU 30 fps

Source lue : http://githot.net/projects/HumanAIGC/lite-avatar

## Ce que le modèle fait vraiment
Avatar 2D préconstruit piloté par audio : ASR efficace, prédiction paramètres bouche, générateur visage 2D léger. Pas clone photoréaliste depuis photo, pas doublage vidéo.

## Use when
- Voir description : cas léger/CPU précis de ce modèle.

## Not for
- Qualité diffusion 2025, corps photoréaliste, doublage vidéo existante.

## Licence vérifiée
MIT rapporté pour LiteAvatar dans OpenAvatarChat ; licence poids non énoncée clairement dans README lu : vérifier avant commercial.

## Prérequis réels et machine utilisateur
CPU seulement 30 fps annoncé par HumanAIGC, sans accélération GPU, déployable mobile ; installation recommande Python 3.10 et CUDA 11.8 mais inférence CPU supportée ; machine 4 cœurs/2,1 Go RAM = test réaliste en avatar préconstruit, mesurer RAM.
Machine réelle : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, aucun GPU. Guide seulement : aucun poids, script, compte ou paiement sans accord explicite.

## Entrées
données avatar échantillon data/sample_data.zip ou galerie LiteAvatarGallery, fichier audio ; modèles via download_model.sh/bat.
Voix finale entière, jamais découpée mot à mot.

## Étapes concrètes
1. Cloner HumanAIGC/lite-avatar après accord ; Python 3.10, pip install -r requirements.txt dans environnement isolé.
2. Extraire data/sample_data.zip vers le dossier avatar choisi ; autres avatars via LiteAvatarGallery.
3. Télécharger les modèles : bash download_model.sh sous Linux.
4. Lancer python lite_avatar.py --data_dir chemin_avatar --audio_file voix.wav --result_dir resultat.
5. Mesurer fps/RAM sur 4 cœurs, composer en 720p vertical sans filigrane, voix entière.

## Paramètres réels documentés
- --data_dir : données avatar
- --audio_file : voix conductrice
- --result_dir : sortie
- 30 fps CPU annoncé, pas une garantie sur cœurs partagés
- Ne pas inventer de paramètre absent du README ou de --help.

## Règles utilisateur
- 720p par défaut en composition finale, aucun filigrane sauf accord explicite.
- Tester 3-5 s français avec bilabiales avant durée complète.
- Mesurer fps et RAM réelle sur la machine partagée.

## Pièges
- Avatar préconstruit : identité imposée, pas la présentatrice du client sans données adaptées.
- Licence poids floue.
- 2D bouche seulement : pas d'expressions diffusion.
- 30 fps mesuré par l'équipe, à re-mesurer sur machine partagée.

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
