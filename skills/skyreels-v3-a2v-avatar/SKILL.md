---
name: "skyreels-v3-a2v-avatar"
description: "Use when consented image+up to200s audio needs720p avatar singing/multi and Skywork licence cleared. Not for permissive-only, small GPU without FP8 test, or real people without documented consent."
---

# SkyReels-V3-A2V-19B — 720p 200s

## Quand utiliser / ne pas utiliser
Use when consented image+up to200s audio needs720p avatar singing/multi and Skywork licence cleared. Not for permissive-only, small GPU without FP8 test, or real people without documented consent.

## Source officielle
- github.com/SkyworkAI/SkyReels-V3 2026-01-29 hors2025
- Relire README/LICENSE à l'usage; aucun chiffre absent doc inventé.

## Licence et droits
- Skywork Community License skywork-license non-OSI relire commercial
- Licence modèle ne donne droits visage/voix/musique/marque/lieu; consentement séparé.

## GPU VRAM CPU
- GPU/VRAM: 19B720P audio≤200s Python3.12 CUDA12.8; VRAM officielle non tranchée, 24Go+ reco synthèse 56-60 estimations tiers FP8/offload
- CPU: CPU non
- Disque dizaines Go selon 1.3B-19B, vérifier taille dépôt avant download autorisé.

## Entrées
- Image+audio+texte ZH/EN/KO chant réel/cartoon/animal
- Photo nette visage dégagé lumière homogène; audio propre une voix par flux niveau constant.

## Paramètres documentés
- generate_video.py task_type a2v model_id Skywork/SkyReels-V3-A2V-19B image audio cité
- Paramètre absent = lire README officiel, pas deviner.

## Étapes
1. Consentement, licence, territoire, GPU, budget temps.
2. Licence, test10s FR non listé avant200s, segments5s
3. Test court grille qualité, puis durée cible segments.
4. Assembler, remuxer audio original si besoin, mesurer fichier, livrer sans filigrane.

## Pièges
- FR absent, custom, plus lourd, 2026
- Jamais découper voix mot à mot; synchroniser image sur voix entière.
- Démos auteurs sélectionnées; valider photo/voix FR/durée réelles.

## Vs Wav2Lip honnête
- 720p200s scène vs bouche; coût licence inverses
- Wav2Lip pertinent dubbing rapide petit matériel; ni tête ni émotion ni corps.

## Limites
- Pas confondre A2 Apache sans audio
- Aucun parfait: bouche mains identité FR prouvés par test.

## Règles production utilisateur
- 720p par défaut; natif inférieur dit explicitement, composition/upscale sans prétendre natif.
- Aucun filigrane, sortie locale; démo hébergée filigranée refusée comme gratuite.
- Long montage clips courts image-to-video repère 5s assemblés, voix entière jamais mot à mot.
- Personne réelle consentement documenté image+voix, divulgation synthétique si requise.
- Aucune installation/téléchargement/dépense sans accord explicite et GPU identifié.
## Critères qualité
1. Bouche plosives p/b/m fermées, dents nettes, synchro phrase française réelle.
2. Identité début/milieu/fin, couleur/coiffure/vêtements stables.
3. Mains/doigts comptés, gestes compatibles, aucun membre surnumaire.
4. Audio original intact niveau homogène aucun décalage segments.
5. Résolution/durée/poids mesurés, aucun filigrane, lecture téléphone.

## Protocole de test skyreels-v3-a2v-avatar
- Phrase test 1 plosives : « Papa prépare le pain pour demain matin. »
- Phrase test 2 labiales et chiffres : « Le pack coûte 4500 francs, disponible dimanche. »
- Phrase test 3 émotion : même phrase dite neutre, joyeuse, puis grave.
- Générer 5 secondes, inspecter image par image les fermetures de bouche.
- Générer 60 secondes si le modèle revendique la longue durée, comparer première et dernière seconde.
- Noter temps de génération, VRAM mesurée, résolution réelle et échecs, sans score inventé.
- Rejeter si dents fondues, mains déformées, identité changée ou couleur dérivée.
- Comparer au même audio en Wav2Lip seulement comme repère de synchro, pas de qualité globale.
- Archiver paramètres, graine si disponible, version des poids et licence relue.
- Ne livrer au client qu'après validation sur sa photo et sa voix consenties.

## Verdict machine utilisateur (4 cœurs partagés, 7,8 Go RAM, aucun GPU)
- **Non faisable sur CPU 4 cœurs/7,8 Go** : modèle diffusion GPU documenté ci-dessus, poids/RAM dépassent la machine, aucun mode CPU officiel praticable. Skill installée comme documentation/routeur uniquement, aucun modèle ni poids installé. Alternative CPU à chercher dans les skills légères type Wav2Lip amélioré, pas ce modèle.
