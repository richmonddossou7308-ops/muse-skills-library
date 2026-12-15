# Motion design par-dessus des clips IA
## Principe
- Le clip IA porte l'image et l'émotion ; le motion design porte l'information exacte (prix, contact, étapes).
- Aucun panneau ne couvre un visage, aucun texte ne déborde de son panneau, aucune image ne couvre l'écriture.
## Outils locaux
- Remotion (React) ou HyperFrames local : compositions 720×1280, rendu CPU, aucun compte requis.
- GSAP/Three.js/p5 pour effets web rendus en vidéo ; ffmpeg pour incrustations simples et sous-titres.
- Vérifier la licence Remotion selon taille d'équipe/usage avant un usage commercial répété.
## Composition
1. Zones : logo pastille en haut, cartes latérales ou bas, sous-titres pilule au-dessus de la zone interface.
2. Glassmorphism blanc fort si demandé : fond flouté, bord net, texte sombre lisible sur tout clip.
3. Entrées franches et rapides (pop, slide court), sons d'interface discrets synchronisés.
4. Chaque carte apparaît quand la voix nomme l'élément, disparaît avant le plan suivant.
5. Finale : carte offre plein cadre, contact lisible, tenue longue pour capture d'écran.
## Texte
- Mesurer le texte rendu (pas seulement le CSS) : capturer des frames et vérifier les débordements.
- Tailles minimales mobiles : prix et contact lisibles sur un téléphone tenu à bout de bras.
- Vrai logo fourni par le client, recréé net si besoin, jamais un logo inventé approximatif.
## Rendu et contrôle
- Rendre en 720×1280, vérifier fluidité, poids du fichier et synchronisation voix/cartes.
- Extraire des frames aux instants d'apparition de chaque carte pour QA.
## Pièges
- Effets empilés qui rendent la vidéo illisible : un effet dominant par plan.
- Texte généré par le modèle vidéo au lieu du motion design : toujours flou ou faux.
- Panneau « enveloppe » qui masque le produit au moment clé.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Définir les zones : logo haut, cartes, sous-titres hors interface.
2. Composer en 720×1280 dans Remotion ou HyperFrames local.
3. Mesurer le texte rendu sur frames capturées, pas seulement en CSS.
4. Synchroniser chaque carte sur l'instant où la voix la nomme.
5. Vérifier qu'aucun panneau ne couvre visage ni produit au moment clé.
6. Rendre, contrôler fluidité et poids, extraire les frames d'apparition.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : generated-clips-montage-ffmpeg, voiceover-whole-take-sync-clips, video-motion-graphics.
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
