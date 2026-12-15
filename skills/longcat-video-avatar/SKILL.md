---
name: "longcat-video-avatar"
description: "Use when consented photo/text+single/dual audio needs long stable avatar permissive licence stylized/anime/animal. Not for small GPU without INT8 test, overlapping dialogue, or real people without documented consent."
---

# LongCat-Video-Avatar — MIT longue durée multi-flux

## Quand utiliser / ne pas utiliser
Use when consented photo/text+single/dual audio needs long stable avatar permissive licence stylized/anime/animal. Not for small GPU without INT8 test, overlapping dialogue, or real people without documented consent.

## Source officielle
- github.com/meituan-longcat/LongCat-Video v1 2025-12-16 v1.5 2026-05-21
- Relire README/LICENSE à l'usage; aucun chiffre absent doc inventé.

## Licence et droits
- MIT poids carte citée marques/brevets exclus; base13.6B Whisper-Large-v3 1.5 à vérifier
- Licence modèle ne donne droits visage/voix/musique/marque/lieu; consentement séparé.

## GPU VRAM CPU
- GPU/VRAM: VRAM README non indiqué sources; exemples2GPU context-parallel; 1.5 distill8steps INT8 480/720; test tiers A80040Go saturé ~44s calcul/s vidéo
- CPU: CPU non
- Disque dizaines Go selon 1.3B-19B, vérifier taille dépôt avant download autorisé.

## Entrées
- AT2V, ATI2V image, continuation, mono/multi-flux deux locuteurs tours
- Photo nette visage dégagé lumière homogène; audio propre une voix par flux niveau constant.

## Paramètres documentés
- multi script context_parallel2 checkpoint input_json use_distill model_type avatar-v1.5 use_int8 person1/person2
- Paramètre absent = lire README officiel, pas deviner.

## Étapes
1. Consentement, licence, territoire, GPU, budget temps.
2. 1.5 Whisper 720p segments continuation identité chaque segment, tours séquentiels
3. Test court grille qualité, puis durée cible segments.
4. Assembler, remuxer audio original si besoin, mesurer fichier, livrer sans filigrane.

## Pièges
- Très lent distillé tiers, continuation OOM KV, multi tours pas simultané, éval EN/ZH
- Jamais découper voix mot à mot; synchroniser image sur voix entière.
- Démos auteurs sélectionnées; valider photo/voix FR/durée réelles.

## Vs Wav2Lip honnête
- Longue stable corps stylisé multi MIT vs bouche; infrastructure lourde
- Wav2Lip pertinent dubbing rapide petit matériel; ni tête ni émotion ni corps.

## Limites
- 1.5 date2026 pas vendre 2025, v1 déc2025 oui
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

## Protocole de test longcat-video-avatar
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
