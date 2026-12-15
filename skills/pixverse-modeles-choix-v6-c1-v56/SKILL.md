# PixVerse — choix de modèle (vérifié 13 déc. 2026)

## Catalogue propriétaire officiel
- V6 Max : qualité maximale, text/image-to-video, audio natif optionnel,
  1 à 15 s, 360p à 1080p ; pas de première+dernière image, pas de
  références multi-sujets, pas de templates selon carte API.
- C1 : cinéma, action, effets visuels complexes, 1 à 15 s, audio
  optionnel, première+dernière image et références supportées.
- V6 : génération générale, références vidéo, extension, multi-shot,
  1 à 15 s, audio optionnel, première+dernière image supportée.
- V5.6 : plus économique, 5/8/10 s, 10 s non supporté en 1080p API,
  audio optionnel, première+dernière image supportée.
- V5 : base et multi-transition, 5/8 s, pas de colonne audio API.
- R2 : mondes interactifs temps réel, distinct des clips fixes.
- Legacy V5.5, V5 Fast, V4.5, V4, V3.5 : disponibilité variable
  selon endpoint et compte, ne pas promettre sans vérifier l'interface.

## Arbre de décision
1. Clip pub standard 5 s 720p 9:16 : V6 par défaut.
2. Action complexe, VFX, caméra cinéma : C1.
3. Qualité maximale sans contrainte de frames : V6 Max.
4. Première et dernière image imposées : C1, V6, V5.6 ou V5,
   jamais V6 Max.
5. Budget serré, plan simple : V5.6.
6. Multi-transition keyframes multiples : V5 selon doc API.
7. Dialogue ou ambiance native : V6 Max, C1, V6 ou V5.6 avec audio
   activé, coût supérieur accepté avant génération.
8. Lip-sync ou avatar parlant : fonction Speech dédiée, pas le
   modèle vidéo général ; consentement voix/visage obligatoire.

## Coûts API de référence, clip 5 s 720p
- V6 : 45 crédits sans audio, 60 avec audio, environ 0,20/0,27 USD.
- C1 : 50 sans audio, 65 avec audio.
- V6 Max : 55 sans audio, 75 avec audio.
- V5.6 : 45 sans audio, 90 avec audio, forfait 5 s.
- Référence : 225 crédits API = 1 USD. Crédits API séparés des
  crédits Web, jamais interchangeables.
- Coût Web exact : affiché dans l'application, non publié sans compte.

## Modèles tiers dans l'interface
- Seedance, MiniMax, FLUX, Wan, Google, Kling, Grok, OpenAI selon
  sélecteur officiel du moment.
- Droits commerciaux PixVerse : modèles PixVerse payants seulement.
  Modèles tiers = règles de leur plateforme, à vérifier séparément.
- Templates et Platform Creative Materials : usage dans la plateforme
  et non commercial sauf autorisation expresse, même en payant.

## Règles non négociables (utilisateur)
- 720p et 5 s par défaut, aucun filigrane livrable.
- Aucun paiement ni compte sans accord explicite.
- Ne jamais annoncer 4K natif : API documentée jusqu'à 1080p,
  accès 4K des plans supérieurs selon modèle seulement.

## Critères d'acceptation
- Modèle choisi justifié par fonction, durée, audio et coût.
- Licence du modèle exact vérifiée avant usage commercial.
