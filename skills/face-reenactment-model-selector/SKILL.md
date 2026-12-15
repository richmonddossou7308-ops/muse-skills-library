---
name: face-reenactment-model-selector
description: >-
  Choose between LivePortrait, FOMM, TPSMM, Hallo, EchoMimicV3, AniPortrait and research models by input type, licence and GPU. Uniquement soi-même, personnages fictifs/IA, ou consentement documenté de la personne; jamais usurpation, contournement de détection, ni suppression de filigrane. Use when replacing Hedra or AKOOL with a local face animation stack. Not for impersonation or bypassing platform rules.
---

# Face Reenactment Model Selector
## But
Choisir le bon modèle local de réanimation de visage selon l'entrée disponible, la licence et le GPU, au lieu de forcer un seul outil type Hedra/AKOOL.
## Consentement (obligatoire)
Uniquement soi-même, personnages fictifs/IA, ou consentement documenté, image et voix. Refuser usurpation, contournement de détection, suppression de filigrane. Sans consentement clair, arrêter avant tout test.
## Arbre de décision
1. Entrée vidéo de conduite, qualité production, GPU modeste: LivePortrait (MIT code, remplacer InsightFace si commercial).
2. Entrée vidéo, baseline légère ou comparaison historique: FOMM vox-256 (MIT, 256x256).
3. Entrée vidéo, grand écart de pose source/driving: TPSMM (MIT, 256x256) ou LivePortrait d'abord.
4. Entrée audio seule, contrôle pose/face/lip séparé: Hallo (MIT dépôt, bases à auditer, A100 testé, anglais documenté).
5. Entrée audio + prompt, portrait/demi-corps, licence propre: EchoMimicV3 Flash (Apache-2.0, 12G VRAM annoncé, 768x768 max).
6. Entrée audio ou vidéo, diffusion SD1.5 512 acceptée, 24 Go: AniPortrait (Apache-2.0 code, bases OpenRAIL-M à auditer).
7. Recherche seulement: DaGAN CC BY-NC 4.0, Face-Vid2Vid NVIDIA non commercial, PIRenderer licence non clarifiée.
## Tableau licence rapide
- Commercial envisageable après audit des composants: LivePortrait sans InsightFace, FOMM, TPSMM, EchoMimicV3.
- Commercial à auditer composant par composant: Hallo, AniPortrait (bases SD1.5/wav2vec).
- Non commercial / bloqué: DaGAN, Face-Vid2Vid, PIRenderer.
## GPU et résolution
- Léger: LivePortrait (~130M paramètres, pas de VRAM min officielle), FOMM/TPSMM 256.
- Moyen: EchoMimicV3 Flash 12G annoncé.
- Lourd: Hallo A100 testé, AniPortrait viser 24 Go, OOM rapporté à 10 Go.
- Cible livraison 720p: composer/upscaler prudemment, ne jamais annoncer 720p natif pour un modèle 256/512.
## Protocole de test équitable
1. Même source, même driving/audio, même segment 5 s difficile pour chaque candidat.
2. Noter identité, lèvres, yeux, dents, fond, flicker, temps, VRAM mesurée.
3. Vérifier en muet: la parole doit se lire sur les lèvres.
4. Garder le modèle gagnant et sa config exacte dans le journal de production.
## Cohérence personnage
Même image source, même cadrage, même seed/config par série; tout changement de modèle en cours de série se voit et doit être validé.
## Pièges
- Choisir sur une démo marketing au lieu du segment réel.
- Oublier la licence des détecteurs/bases derrière un code MIT/Apache.
- Audio français sur modèle documenté anglais sans test.
## Livrable de la sélection
Modèle retenu, licence, GPU/VRAM mesurée, paramètres, limites connues, plan B.
## Grille de notation du test
- Identité sur 5: visage reconnaissable sans hésitation en fin de segment.
- Lèvres sur 5: lecture muette de la phrase test.
- Yeux sur 5: clignements, regard, absence de fonte.
- Fond sur 5: stabilité épaules, bords, décor.
- Coût sur 5: temps par seconde, VRAM mesurée, échecs.
- Licence: éliminatoire si incompatible avec l'usage, avant toute note qualité.
## Questions avant choix
- Entrée réelle disponible: vidéo conducteur, audio seul, ou les deux.
- Langue de la parole et qualité de l'enregistrement.
- Cadrage final vertical 720x1280 ou horizontal 1280x720.
- Durée totale et nombre de répliques de la série.
- GPU réellement accessible, pas seulement souhaité.
## Sortie du choix
- Modèle principal, modèle de secours, paramètres de départ.
- Risque principal nommé: licence, OOM, français, résolution native.
- Test suivant daté avec segment et critères d'échec.
