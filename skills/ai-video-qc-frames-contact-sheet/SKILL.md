# QC frames des clips IA : planche contact
## Extraction
1. Pour chaque clip : frames à 0,2 s, milieu, et 0,2 s avant la fin.
   `ffmpeg -ss 0.2 -i clip.mp4 -frames:v 1 qc/clip-01-a.png` (répéter aux instants voulus).
2. Assembler une planche contact étiquetée par plan pour comparer d'un coup d'œil.
3. Regarder aussi le clip en mouvement : certaines déformations n'existent qu'entre frames.
## Points de contrôle
- Visage : même personne du début à la fin, pilosité et coiffure stables, dents/yeux normaux.
- Mains et corps : nombre de doigts, membres, posture ; produit tenu de façon plausible.
- Produit/texte : forme, étiquette, aucun texte fondu, prix absent du clip généré.
- Fond : pas de bleu/vert résiduel, décor stable, pas d'objet qui apparaît/disparaît.
- Filigrane : coins et centre inspectés, y compris petite étoile d'outil en bas à droite.
- Continuité : tenue, lumière et position raccordables avec les clips voisins.
## Verdict par clip
- OK / corrigeable au montage (couper, recadrer, étalonner) / à régénérer, avec motif écrit.
- Ne jamais livrer sur la seule foi de la miniature du builder.
## Montage final
- Refaire une planche contact du montage livré : raccords, cartes motion design, sous-titres, finale.
- Vérifier durée, 720×1280, poids, LUFS mesurés et absence de temps mort entre clips.
## Pièges
- QC seulement sur la première frame : la dérive arrive souvent après 2 s.
- Écran d'ordinateur trop grand : contrôler aussi en taille téléphone.
- Valider un clip dont l'audio natif dit autre chose que le texte prévu.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Extraire trois frames par clip : début, milieu, fin.
2. Assembler la planche contact étiquetée par plan.
3. Contrôler visage, mains, produit, fond, filigrane et continuité.
4. Regarder aussi chaque clip en mouvement, pas seulement les stills.
5. Rendre un verdict écrit par clip : OK, corrigeable, à régénérer.
6. Refaire la planche sur le montage final avant livraison.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : video-gen-reroll-triage, video-qa, vertical-720p-delivery-spec.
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
