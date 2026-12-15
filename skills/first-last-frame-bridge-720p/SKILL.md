# Premier/dernier frame : pont entre deux plans
## Quand l'utiliser
- Transition motivée : produit fermé → ouvert, avant → après, jour → nuit, boucle parfaite.
- Raccord entre deux clips de 5 s : la dernière frame du clip A devient la première du clip B.
## Préparer les deux frames
1. Même cadrage, même focale apparente, même lumière de base : seule l'action/état change.
2. Générer ou retoucher la frame d'arrivée depuis la frame de départ (même personnage, tenue, décor).
3. Format identique 720×1280 (ou 1280×720), aucun texte dans les frames : le modèle le déformerait.
4. Écart raisonnable : un changement d'état, pas un changement de lieu complet en 5 s.
## Prompt de pont
- Décrire le trajet, pas les états : « elle soulève lentement le couvercle, la caméra reste fixe, lumière inchangée ».
- Un seul mouvement de caméra, lent ; les deux frames portent déjà la composition.
- Négatifs sobres : pas de morphing de visage, pas de membres supplémentaires, pas de texte.
## Boucles
- Frame de fin = frame de début régénérée à l'identique ; vérifier la jonction image par image au montage.
- Couper 2–4 frames aux extrémités si le modèle « respire » en début/fin de clip.
## Raccords de série
- Extraire la dernière frame nette du clip retenu : `ffmpeg -sseof -0.1 -i clip.mp4 -frames:v 1 fin.png`.
- L'utiliser comme image de départ du clip suivant ; garder la même tenue et la même position.
- Si la frame extraite est floue, régénérer une image propre depuis elle plutôt que l'animer floue.
## Pièges
- Frames trop différentes : le modèle invente un fondu morphé disgracieux au milieu.
- Caméra qui bouge + sujet qui se transforme : double instabilité, choisir un seul moteur.
- Certains paliers gratuits réservent le dernier frame au payant : vérifier avant de storyboardiser dessus.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Valider les deux frames côte à côte : même cadrage, même lumière, un seul état qui change.
2. Écrire le prompt comme un trajet, pas comme deux descriptions d'états.
3. Choisir une durée de 5 s et un mouvement de caméra unique et lent.
4. Générer, puis inspecter la frame du milieu : c'est là que le morphing se voit.
5. Couper les extrémités molles au montage et vérifier la jonction avec les plans voisins.
6. Pour une boucle, comparer première et dernière frame pixel par pixel en fondu.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : image-to-video-start-image-prep, camera-motion-prompt-grammar, seedance-continuation.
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
