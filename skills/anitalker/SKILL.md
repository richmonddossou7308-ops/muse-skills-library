# AniTalker — mouvement facial découplé de l'identité

Source officielle lue : https://github.com/X-LANCE/AniTalker

## Ce que le modèle fait vraiment
Animation visage depuis portrait + audio (256x256 natif, super-résolution 512). Pas semi-corps, pas doublage vidéo.

## Use when
- visage expressif diversifié, petit modèle 2024, comparaison historique.

## Not for
- présentatrice buste, 720p natif, qualité diffusion 2025, production commerciale sans vérifier poids.

## Licence vérifiée
Apache-2.0 (dépôt X-LANCE/AniTalker) ; vérifier checkpoint et module super-résolution avant commercial.
Ne jamais promettre un usage commercial avant relecture du LICENSE du dépôt et des poids tiers effectivement téléchargés.

## Prérequis réels
GPU CUDA ancien stack : Python 3.9.0, PyTorch 1.8.0, cudatoolkit 11.1 selon README ; aucun Go VRAM officiel ; environnement isolé indispensable ; CPU non documenté comme voie production.
Guide seulement : aucun script, aucune dépendance, aucun compte, aucun paiement et aucune clé ne sont installés ou utilisés sans accord explicite de l'utilisateur. Signaler le coût GPU/location avant lancement.

## Entrées
portrait + audio ; checkpoint dans ckpts/ ; exemples outputs/monalisa_hubert/.
Préparer une voix finale propre et entière : jamais découper la voix mot à mot pour forcer la synchro, cela fait bégayer. Synchroniser l'image sur la voix.

## Étapes concrètes
1. Cloner X-LANCE/AniTalker après accord ; conda anitalker Python 3.9, stack CUDA 11.1 du README, sans polluer les autres environnements.
2. Télécharger le checkpoint du Model Zoo dans ckpts/.
3. Suivre le notebook demo.ipynb / scripts d'exemple du dépôt pour générer le 256x256.
4. Appliquer la super-résolution 512 documentée si besoin, en contrôlant le flou.
5. Composer en 720p sans filigrane seulement si le test bouche passe.

## Paramètres réels documentés
- demo.ipynb : parcours officiel d'exemple
- ckpts/ : emplacement checkpoint
- Sortie brute 256x256 ; SR vers 512x512 documentée
- Ne pas inventer de paramètre absent du README ou de l'aide --help de la version installée.

## Règles utilisateur non négociables
- Sortie 720p par défaut, jamais HD imposée.
- Aucun filigrane : si une voie hébergée gratuite en ajoute un, l'écarter sauf accord explicite.
- Voix entière, jamais découpée mot à mot.
- Tester d'abord 3 à 5 secondes avec bilabiales (p, b, m), voyelles ouvertes et silence, avant la durée complète.
- Français : valider la synchro sur échantillon, plusieurs modèles sont entraînés surtout en anglais/chinois.

## Pièges
- Stack 2024 ancien : conflits CUDA/PyTorch probables.
- 256 natif : loin du 720p sans upscale.
- Visage seul, pas de gestuelle.
- Qualité inférieure aux modèles Wan 2025.

## Critères qualité avant livraison
Expressions vivantes sans perte d'identité, bouche lisible après SR, aucun filigrane.
Vérifier aussi : durée égale à l'audio, pas de frame figée, dents et yeux stables, fond sans pulsation, audio original intact, fichier lisible sur téléphone.

## Limites honnêtes et consentement
Référence historique plus que choix production 2026. Consentement obligatoire.
Personne réelle : consentement explicite pour photo/vidéo, voix et usage prévu ; refuser usurpation, propos trompeurs et contenu diffamatoire. Mentionner le caractère généré quand le contexte peut tromper le public.

## Choix rapide dans la famille
- Doublage longue durée ou photo longue : InfiniteTalk d'abord.
- Dialogue multi-personnes : MultiTalk ou HunyuanVideo-Avatar selon licence/GPU.
- Petit GPU 12 Go : EchoMimicV3 Flash à tester.
- Expression copiée d'un acteur : LivePortrait, puis lip-sync audio séparé si besoin.
- Baseline légère : SadTalker. Qualité 720p gros GPU : Wan2.2-S2V ou InfiniteTalk 720.

## Machine réelle de l'utilisateur (précision Dec 12, 2026)
- Machine : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 Go disponibles, AUCUN GPU.
- Conclusion honnête : ce modèle ne tournera pas localement sur cette machine en production ; GPU NVIDIA obligatoire avec la VRAM documentée ci-dessus, donc location GPU ou service hébergé à valider, ou modèle léger CPU (DH_live_mini, LiteAvatar, Ultralight après entraînement GPU).
- Installer la skill ne télécharge aucun poids et ne lance aucune inférence.
