# Synchroniser les clips sur une voix off entière
## Règle absolue
- La prise de voix reste entière et fluide ; ce sont les images qui se calent sur elle.
- Découper la voix mot à mot pour forcer la synchro la rend bégayante : interdit.
## Méthode
1. Enregistrer ou générer la voix off complète, débit naturel, pauses courtes entre phrases.
2. Transcrire localement avec faster-whisper (modèle small int8, CPU, hors-ligne) pour obtenir les timestamps par mot/segment.
3. Construire la table de synchro : instant de chaque produit/mot-clé → clip ou carte à afficher.
4. Placer les clips de 5 s et les apparitions de texte sur ces instants ; ajuster la durée des plans, pas la voix.
5. Si un plan est trop court, le prolonger (ralenti léger, boucle propre, motion design) plutôt que compresser la voix.
6. Vérifier à l'écoute : chaque élément nommé est visible au moment où il est dit, ni avant ni après.
## Rythme
- Pauses entre phrases courtes (~0,15–0,3 s) pour un enchaînement dynamique sans temps mort.
- Ne pas accélérer la voix au-delà du naturel pour rentrer dans une durée arbitraire : couper du texte ou des plans.
## Sous-titres mot à mot
- Le surlignage mot à mot se fait sur les timestamps Whisper, sans toucher à l'audio.
- Pilule sombre lisible, mot actif en dégradé, aucun débordement.
## Pièges
- Timestamps Whisper décalés sur noms propres/prix : corriger à l'oreille les instants critiques.
- Musique qui masque la voix : ducking et niveau voix prioritaire, loudnorm final -14 LUFS.
- Refaire la voix pour un seul mot : régénérer la phrase entière pour garder le timbre.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Enregistrer ou générer la voix complète en une prise fluide.
2. Transcrire localement avec faster-whisper pour les timestamps.
3. Construire la table instant → clip/carte pour chaque élément nommé.
4. Placer les plans sur les instants de la voix, jamais l'inverse.
5. Prolonger les plans trop courts plutôt que compresser la voix.
6. Écouter le montage entier : chaque élément visible quand il est dit.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : generated-clips-montage-ffmpeg, native-audio-vs-voiceover-decision, motion-design-over-ai-clips.
- Lip-sync, avatar parlant et face swap relèvent des skills de la vague 24 : ne pas les dupliquer ici.

## Journal à tenir
- Date, projet, plan concerné et objectif du clip en une ligne.
- Outil et modèle exacts, palier utilisé (gratuit ou payant) et quota consommé.
- Image de départ ou référence utilisée, avec son nom de fichier versionné.
- Prompt exact envoyé, sans retouche après coup dans le journal.
- Verdict : retenu, corrigé au montage ou rejeté, avec le motif en clair.
- Fichier livré : nom, durée, résolution, poids et loudness mesurés.
## Sources et vérification
- Prix, quotas, filigranes et prérequis matériels changent vite : relire la page officielle le jour même.
- Dater toute affirmation chiffrée et indiquer où elle a été lue.
- Ne jamais transformer une estimation de blog en promesse faite à l'utilisateur.
- En cas de contradiction entre sources, annoncer la fourchette et le test qui tranche.
