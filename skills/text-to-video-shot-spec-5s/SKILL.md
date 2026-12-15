# Spécifier un plan text-to-video de 5 secondes
## Anatomie d'un plan exécutable
1. Sujet précis : âge apparent, tenue, coiffure — les mêmes mots à chaque clip d'une série.
2. Action unique et bornée : « verse le café », pas « prépare et sert le petit-déjeuner en discutant ».
3. Décor et lumière : lieu, heure, source de lumière, palette dominante.
4. Caméra : un mouvement (fixe, dolly-in lent, panoramique droite) et une échelle de plan.
5. Invariants : « visage inchangé, tenue inchangée, aucun texte, pas de changement de décor ».
6. Durée et format : 5 s, vertical 9:16, 720p.
## Gabarit
« [Sujet + tenue], [action unique], dans [décor], [lumière], [échelle de plan], [mouvement caméra lent], [invariants], aucun texte à l'écran. »
## Découper un script
- 1 phrase de voix off ≈ 1 plan ; si la phrase dépasse 5 s, la couper en deux plans complémentaires.
- Alterner échelles : large d'établissement, moyen d'action, gros plan produit/visage.
- Prévoir le plan de secours : si le modèle échoue, un plan fixe animé légèrement (Ken Burns) ou un motion design.
## Négatifs et refus
- Négatifs courts et ciblés (mains déformées, texte, logo) ; les longues listes dégradent souvent le résultat.
- Formulation neutre pour éviter les refus automatiques : décrire la tenue factuellement, éviter les superlatifs corporels.
## Audio natif
- Si le modèle génère le son : écrire le dialogue entre guillemets, court, une langue, un locuteur par clip.
- Sinon prévoir voix off séparée et demander le silence/ambiance seule pour ne pas polluer le montage.
## Validation
- Générer, extraire 3 frames (début/milieu/fin), vérifier action lisible sans le son.
- Noter prompt exact + modèle + résultat dans le journal pour reproduire les plans qui marchent.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Écrire le sujet avec les mots canoniques de la série, sans variation.
2. Réduire l'action à un verbe borné réalisable en 5 s.
3. Fixer décor, lumière, échelle de plan et un seul mouvement de caméra.
4. Ajouter les invariants : visage, tenue, décor, aucun texte.
5. Préciser l'audio attendu : dialogue court entre guillemets ou silence/ambiance.
6. Générer, extraire trois frames et juger l'action lisible sans le son.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : camera-motion-prompt-grammar, video-prompt-dialects, biela-video-builder-5s-clips.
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
