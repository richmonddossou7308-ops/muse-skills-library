# Audio natif du modèle ou voix off séparée
## Choisir l'audio natif quand
- Dialogue court d'un personnage à l'écran, langue bien rendue par le modèle, synchro bouche recherchée.
- Ambiance et bruitages intégrés au plan (rue, cuisine, foule) difficiles à recréer.
- Le clip est autonome : pas de voix de marque à garder identique sur toute la série.
## Choisir la voix off séparée quand
- Texte exact imposé (prix, contact, noms) : le natif déforme chiffres et noms propres.
- Voix de marque constante (ex. même voix féminine sur toutes les pubs) et débit maîtrisé.
- Langues locales ou prononciations que le modèle rend mal ; lien/URL à afficher plutôt qu'à prononcer.
- Plusieurs clips de modèles différents : le natif changerait de voix à chaque plan.
## Hybride propre
1. Garder l'ambiance native à bas niveau, retirer ou ne pas générer le dialogue.
2. Poser la voix off entière au-dessus, ducking de l'ambiance sous la voix.
3. Sons d'action ajoutés au montage, discrets et synchronisés.
## Au montage
- Retirer l'audio natif indésirable : `ffmpeg -i clip.mp4 -an -c:v copy clip-muet.mp4`.
- Ne jamais laisser deux voix se chevaucher, même brièvement aux raccords.
- Vérifier la langue réellement générée : les modèles glissent souvent vers l'anglais.
## Consentement
- Voix native imitant une personne réelle identifiable : interdite sans accord.
- Voix TTS de marque : vérifier les droits d'usage commercial du palier utilisé.
## Pièges
- Bouche qui parle sans son correspondant après remplacement audio : choisir des plans où le personnage ne parle pas face caméra, ou assumer le lip-sync natif.
- Ambiance native avec musique intégrée non libre : la retirer pour une pub.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Lister ce que l'audio doit garantir : texte exact, voix constante, langue, ambiance.
2. Tester le dialogue natif sur un clip : langue, chiffres, noms propres.
3. Choisir natif, voix off ou hybride ambiance basse plus voix off.
4. Retirer proprement les pistes indésirables avant montage.
5. Vérifier qu'aucune bouche ne parle sans son correspondant.
6. Contrôler les droits de la voix utilisée pour l'usage commercial visé.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : voiceover-whole-take-sync-clips, video-gen-model-router-budget.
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
