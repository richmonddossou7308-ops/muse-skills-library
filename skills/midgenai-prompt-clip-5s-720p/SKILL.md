# MidGenAI — prompt texte→vidéo pour clips 5 s verticaux 720p (13 déc. 2026)
## Contraintes du service (vérifiées)
- Texte→vidéo uniquement : pas de première frame, donc décrire sujet, lieu, lumière et mouvement entièrement dans le prompt ; pas de personnage récurrent fidèle d'un clip à l'autre.
- Clips jusqu'à 10 s annoncés, ≤1080p annoncé, styles prédéfinis, audio/fps non promis : viser 5 s utiles, vertical si le ratio est proposé, finir en 720x1280 au montage.
## Structure de prompt (anglais recommandé)
`[sujet + action unique] in [lieu type Cotonou/Bénin si pertinent, décrit sans marque], [lumière/heure], [mouvement caméra lent : slow push-in / gentle pan], vertical 9:16 composition, subject centered with headroom, photorealistic, natural motion, no text, no logo, no watermark`
- Une seule action par clip de 5 s ; verbes de mouvement doux (walks, pours, waves) plutôt que scènes complexes.
- Répéter la même description de sujet/style/mouvement caméra sur les clips d'une série pour limiter les ruptures ; accepter que le visage change — réserver aux plans d'ambiance, produits génériques, décors, transitions.
- Interdits dans le prompt : prix, numéros, noms de marques, texte à lire, visage de personne réelle identifiable.
## Workflow
1. Générer 2–3 variantes du même prompt (gratuit sans compteur annoncé, dans le fair-use ; si rate-limit, s'arrêter).
2. Choisir sur frames début/milieu/fin : mains, texte parasite, déformations, 4 coins sans filigrane.
3. ffprobe puis montage 720x1280, 5 s, motion design + sous-titres + voix off entière par-dessus.
4. Journaliser prompt gagnant, style, réglages, mesures.
## Place dans la chaîne
B-roll/ambiance après Flow/Vids/LoreMotion et en complément de Flyne ; jamais pour le héros personnage/produit qui exige une image de départ (Flow/Vids/LoreMotion/Flyne d'abord).
## Règles non négociables (utilisateur)
- 720p livré, clips 5 s, zéro filigrane, consentement personnes réelles, aucun contournement de limite.
