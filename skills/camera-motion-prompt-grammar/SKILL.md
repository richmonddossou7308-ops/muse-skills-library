# Grammaire des mouvements de caméra en prompt vidéo
## Règle d'or
- Un seul mouvement par clip de 5 s, lent, avec direction et point d'arrivée. Deux mouvements = dérive.
## Vocabulaire qui marche
- Fixe : « caméra fixe sur trépied, seul le sujet bouge ».
- Dolly-in / push-in lent : rapprochement régulier, idéal visage et produit.
- Dolly-out / pull-back : révèle le décor, fin de scène.
- Panoramique (pan) gauche/droite : suit ou révèle latéralement, amplitude faible.
- Tilt haut/bas : du produit vers le visage, ou inversement.
- Orbit / arc : rotation partielle autour du sujet (30–60° max en 5 s), produit et tenue.
- Tracking latéral : la caméra accompagne un déplacement, fond qui défile.
- Grue/crane et drone : à réserver aux plans larges, coûteux en cohérence.
- Handheld léger : authenticité UGC, amplitude minuscule sinon nausée et flou.
## Paramètres à écrire
- Vitesse : « très lent, régulier, sans à-coup » ; les modèles accélèrent par défaut.
- Échelle de départ et d'arrivée : « du plan moyen au gros plan visage ».
- Ce qui reste centré : « le produit reste au centre du cadre pendant tout le mouvement ».
## Compatibilités
- Orbit + sujet qui tourne aussi : double rotation illisible, choisir l'un des deux.
- Zoom optique demandé : souvent rendu en dolly déformant ; préférer dolly-in.
- Mouvement rapide + mains/produit détaillé : flou et déformations ; ralentir.
## Enchaînement
- Finir un clip sur un mouvement qui appelle le suivant (pan droite → plan suivant entrant par la gauche).
- Au montage, couper pendant le mouvement pour masquer les raccords entre outils différents.
## Pièges
- « Cinématique » seul ne dirige rien : toujours nommer le mouvement.
- Demander 360° en 5 s : visage et produit se déforment ; viser un arc partiel.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Choisir le mouvement selon l'intention : révéler, rapprocher, suivre, tourner.
2. Écrire direction, vitesse lente et échelle de départ et d'arrivée.
3. Nommer ce qui reste centré pendant tout le mouvement.
4. Éviter les doubles moteurs : caméra qui tourne plus sujet qui tourne.
5. Tester sur un plan et vérifier l'absence d'accélération parasite.
6. Préparer le raccord : le mouvement de sortie appelle le plan suivant.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : text-to-video-shot-spec-5s, first-last-frame-bridge-720p, cinematic-camera-language.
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
