---
name: "cyberhost-talking-body"
description: "Use when evaluating CyberHost zero-shot talking-body research hand/face integrity or deciding production replacement. Not for deployment until official code/weights/licence verified, never real people without documented consent."
---

# CyberHost — corps parlant papier à vérifier

## Quand utiliser / ne pas utiliser
Use when evaluating CyberHost zero-shot talking-body research hand/face integrity or deciding production replacement. Not for deployment until official code/weights/licence verified, never real people without documented consent.

## Source officielle
- arXiv2409.01876 ICLR2025 cyberhost.github.io
- Relire README/LICENSE à l'usage; aucun chiffre absent doc inventé.

## Licence et droits
- Aucune licence code/poids trouvée, aucun dépôt officiel identifié: non déployable, pas open source
- Licence modèle ne donne droits visage/voix/musique/marque/lieu; consentement séparé.

## GPU VRAM CPU
- GPU/VRAM: VRAM non indiqué sources lues
- CPU: Non documenté
- Disque dizaines Go selon 1.3B-19B, vérifier taille dépôt avant download autorisé.

## Entrées
- Papier image+audio corps entier Region Codebook mains/visage, variante head A2V-H
- Photo nette visage dégagé lumière homogène; audio propre une voix par flux niveau constant.

## Paramètres documentés
- Aucun paramètre public vérifié, ne pas inventer commandes
- Paramètre absent = lire README officiel, pas deviner.

## Étapes
1. Consentement, licence, territoire, GPU, budget temps.
2. Checklist code/poids/licence/VRAM/FR, si non basculer InfiniteTalk/Wan-S2V/EchoMimicV3, pas miroirs non officiels
3. Test court grille qualité, puis durée cible segments.
4. Assembler, remuxer audio original si besoin, mesurer fichier, livrer sans filigrane.

## Pièges
- Confondre papier SOTA FID/FVD/AKD avec produit utilisable
- Jamais découper voix mot à mot; synchroniser image sur voix entière.
- Démos auteurs sélectionnées; valider photo/voix FR/durée réelles.

## Vs Wav2Lip honnête
- Papier corps/mains vs bouche; pratique Wav2Lip utilisable, CyberHost non vérifié
- Wav2Lip pertinent dubbing rapide petit matériel; ni tête ni émotion ni corps.

## Limites
- Skill évaluation honnête pas installation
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

## Protocole de test cyberhost-talking-body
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
