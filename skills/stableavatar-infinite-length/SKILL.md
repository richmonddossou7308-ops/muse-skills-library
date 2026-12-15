---
name: "stableavatar-infinite-length"
description: "Use when consented image+audio needs infinite-length identity talking head modest resolution low-VRAM offload. Not for native720p, mux included, CPU-only, or real people without documented consent."
---

# StableAvatar — longue durée 1.3B MIT

## Quand utiliser / ne pas utiliser
Use when consented image+audio needs infinite-length identity talking head modest resolution low-VRAM offload. Not for native720p, mux included, CPU-only, or real people without documented consent.

## Source officielle
- github.com/Francis-Rings/StableAvatar arXiv2508.08248
- Relire README/LICENSE à l'usage; aucun chiffre absent doc inventé.

## Licence et droits
- MIT code/carte sources; base Wan2.1-Fun1.3B wav2vec KimVocal vérifier
- Licence modèle ne donne droits visage/voix/musique/marque/lieu; consentement séparé.

## GPU VRAM CPU
- GPU/VRAM: 512²/480x832/832x480; modes full/sequential offload; tiers ~18Go plein5s ~3Go sequential mesurer
- CPU: Offload CPU oui, CPU seul non
- Disque dizaines Go selon 1.3B-19B, vérifier taille dépôt avant download autorisé.

## Entrées
- Image+audio+prompt preprocessing vocal/lip-mask LoRA
- Photo nette visage dégagé lumière homogène; audio propre une voix par flux niveau constant.

## Paramètres documentés
- inference.sh GPU_memory_mode, PyTorch2.6 CUDA12.4/2.7 12.8 cité, sortie sans audio mux ffmpeg
- Paramètre absent = lire README officiel, pas deviner.

## Étapes
1. Consentement, licence, territoire, GPU, budget temps.
2. Test60s identité mux original composition720p coutures sliding-window
3. Test court grille qualité, puis durée cible segments.
4. Assembler, remuxer audio original si besoin, mesurer fichier, livrer sans filigrane.

## Pièges
- <720p basic1.3B pro non publié démo Pro
- Jamais découper voix mot à mot; synchroniser image sur voix entière.
- Démos auteurs sélectionnées; valider photo/voix FR/durée réelles.

## Vs Wav2Lip honnête
- Identité longue MIT faible VRAM vs bouche; netteté480-512
- Wav2Lip pertinent dubbing rapide petit matériel; ni tête ni émotion ni corps.

## Limites
- Illimité auteurs dérive mesurer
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

## Protocole de test stableavatar-infinite-length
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
