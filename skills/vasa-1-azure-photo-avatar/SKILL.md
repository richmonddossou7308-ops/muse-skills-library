---
name: vasa-1-azure-photo-avatar
description: >-
  Use when evaluating Microsoft VASA-1 for a photo avatar and routing to the official Azure Photo Avatar service with consent verification. Not for local or free use: no public VASA-1 code or weights, unofficial downloads must be refused. Personnes réelles : consentement documenté uniquement (photo, voix et vidéo de conduite), jamais d'usurpation.
---

# VASA-1 — pas de code public, voie Azure Photo Avatar

## Ce que c'est, honnêtement
VASA-1 (Microsoft Research Asia, NeurIPS 2024) génère une tête parlante expressive depuis une photo et un audio : lèvres, expressions, regard, clignements, pose. Le papier rapporte 512x512 jusqu'à 40 fps en ligne dans le système de recherche.
Il n'existe pas de code ni de poids VASA-1 publics officiels à installer. Toute archive « VASA-1 gratuit » tierce est à refuser.
La voie officielle actuelle : Azure Photo Avatar, modèle de base `vasa-1` pour un affichage tête seule, résolution photo avatar 512x512 selon Microsoft Learn : https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/custom-photo-avatar-create

## Supériorité concrète vs Wav2Lip
- Performance faciale complète et coordonnée (regard, clignements, expression, tête) depuis une photo, contre bouche seule.
- Service hébergé avec vérification de consentement intégrée, là où Wav2Lip local n'a aucun garde-fou.
- En échange : cloud payant et éligibilité limitée, contre gratuit local pour les modèles ouverts.

## Prérequis réels
- Compte Azure, ressource Microsoft Foundry / Speech, région supportée ; accès custom photo avatar limité selon éligibilité et critères d'usage, demande via formulaire d'admission (Microsoft Learn).
- Photo éligible ; si personne réelle : vidéo de consentement de la même personne lisant la déclaration, mp4/mov, plus de 3 s et moins d'1 minute, moins de 500 MB, vérification d'identité par Microsoft.
- Environ une minute d'audio de consentement pour rapprocher la voix de l'avatar selon la doc.
- GPU/VRAM locaux : sans objet, service hébergé. CPU local : sans objet.
- Prix : non indiqué dans les pages lues ; vérifier la tarification Azure en vigueur avant tout engagement, ne jamais annoncer gratuit.
- Licence : conditions du service Azure, pas une licence open source.

## Étapes
1. Décider d'abord si un modèle ouvert local suffit (Ditto, EchoMimicV3, JoyVASA) : VASA-1 n'est pas installable.
2. Si Azure retenu : vérifier éligibilité, région, budget, et obtenir le consentement vidéo de la personne.
3. Créer le custom photo avatar dans Microsoft Foundry : type Photo avatar, base model VASA-1 (tête seule) ; VASA-2 preview = haut du corps.
4. Alternative sans personne réelle : « Create with AI » génère l'image source, pas de vidéo de consentement requise.
5. Tester synthèse batch ou temps réel selon le besoin ; VASA-1 supporte les deux selon Microsoft Learn.
6. Exporter et monter en 720p sans filigrane ajouté ; divulguer l'avatar IA à la publication.

## Paramètres réels (Microsoft Learn)
- `type: photo-avatar`, `model: vasa-1` (ou `vasa-2` preview), `character`, `customized: true` pour un avatar personnalisé dans Voice Live.
- Photo source attendue 512x512 pour les avatars standard.
- Visage humain réel ou virtuel ; traits cartoon disproportionnés non supportés.

## Pièges et défauts réels
- Confondre papier de recherche et produit : les chiffres 40 fps sont ceux du système de recherche, pas une garantie du service.
- Éligibilité refusée ou région non supportée : prévoir le plan B ouvert dès le départ.
- Consentement vidéo non conforme (script, identité) : création bloquée, c'est voulu.
- Coût récurrent cloud contre coût GPU unique des modèles ouverts : comparer sur le volume réel.

## Limites honnêtes
- Aucune installation locale, aucun poids, aucun usage hors Azure.
- Pour un besoin gratuit et local dès aujourd'hui, router vers Ditto ou EchoMimicV3.

## Critères qualité (vérifier avant livraison)
- Synchro bouche : fermer les yeux et écouter, puis regarder en muet ; les fermetures bilabiales (p, b, m) doivent coïncider.
- Identité : comparer première frame générée et portrait source (forme du visage, dents, lunettes, cheveux).
- Tête et regard : pas de glissement du crâne, clignements présents, regard stable sans dérive.
- Netteté : zoom 200 % sur bouche et yeux ; rejeter dents fondues, contours doubles, peau plastique.
- Temporalité : aucun saut de pose entre segments, pas de scintillement du fond ni des épaules.
- Audio : voix originale intacte, aucun écrêtage, durée vidéo = durée audio à une frame près.
- Format utilisateur : exporter en 720p par défaut, sans filigrane, clips courts image-to-video assemblés ensuite.
- Divulgation : signaler que la vidéo est générée par IA quand elle est publiée.

## Comparaison honnête vs Wav2Lip
- Wav2Lip ne régénère que la zone de la bouche sur une vidéo existante : tête, regard et émotions restent ceux de la vidéo d'origine, et la bouche régénérée est la zone la plus floue de l'image.
- Ici, le mouvement facial complet (bouche, expression, pose de tête selon le modèle) est synthétisé, ce qui donne une performance cohérente à partir d'une seule photo.
- En échange, Wav2Lip reste plus simple et plus léger quand on a déjà une vraie vidéo de la personne et qu'on veut seulement corriger les lèvres (doublage).
- Aucun de ces modèles ne garantit une synchro labiale parfaite en français : tester sur 5 secondes avant tout long rendu.

## Routage rapide dans la famille portrait parlant
- Photo + audio, commercial, GPU moyen : tester Ditto puis EchoMimicV3 Flash.
- Photo + audio, expression générée, animaux ou stylisé : JoyVASA.
- Vidéo de conduite disponible : LivePortrait, contrôle régional.
- Émotion nommée en recherche : FLOAT ; contrôle séparé bouche/pose/émotion : EDTalk.
- Style de parole par référence, académique : DreamTalk.
- Pose contrôlable et mouvement vif : AniTalker ; diffusion photoréaliste 512 : AniPortrait.
- Réglages pose/visage/lèvres séparés : Hallo, en gardant l'avertissement langue anglaise.
- Baseline simple ou repli : SadTalker, en sachant ses limites 2023.
- VASA-1 : aucun local, Azure Photo Avatar avec consentement vérifié, ou modèle ouvert.
- Toujours comparer sur le même extrait de 5 s, même photo, même voix, avant de choisir.
- Noter pour chaque test : modèle, paramètres, graine, temps mesuré, VRAM mesurée, défauts vus.
