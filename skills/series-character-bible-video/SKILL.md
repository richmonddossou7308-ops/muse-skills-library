# Bible personnage pour série vidéo IA
## Contenu de la bible (un fichier par personnage)
1. Référence visage : 2–3 images validées (face, trois-quarts, profil), même lumière neutre.
2. Traits verrouillés : coiffure, pilosité (ex. rasé de près, jamais de barbe), âge apparent, morphologie.
3. Tenue signature par arc narratif ; changements de tenue = événement scénarisé, pas accident de génération.
4. Accessoires constants et interdits explicites (lunettes, bijoux, tatouages inventés).
5. Formulation prompt canonique du personnage, copiée mot pour mot dans chaque clip.
6. Voix : timbre, langue, débit ; un seul réglage TTS/voix off pour toute la série.
## Production par épisode
1. Storyboard en plans de 5 s ; chaque plan cite l'image de départ issue de la bible.
2. Générer depuis la même image de référence détourée sans fond parasite pour garder la ressemblance.
3. Contrôler chaque clip : visage, pilosité, tenue, mains, décor récurrent.
4. Tout clip où le personnage « devient quelqu'un d'autre » est rejeté, même s'il est beau.
5. Journal d'épisode : prompts, modèles, seeds, clips retenus/rejetés et motif.
## Décors récurrents
- Une image de référence par lieu (salon, boutique, rue) réutilisée comme fond ou image de départ.
- Lieux réels : tracer depuis de vraies photos du lieu, pas inventer un décor générique.
## Consentement et ressemblance
- Personnage inspiré d'une vraie personne : accord écrit ; sinon personnage fictif assumé.
- Ne pas imiter une célébrité ni une voix identifiable sans droit.
## Pièges
- Laisser le modèle « améliorer » le visage clip après clip : dérive cumulative.
- Mélanger les outils sans revalider la ressemblance : chaque modèle réinterprète le visage.
- Oublier les mains et la tenue au contrôle : ce sont les premiers marqueurs de rupture.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Constituer la bible : références visage, traits verrouillés, tenue, interdits, voix.
2. Figer la formulation prompt canonique du personnage, copiée mot pour mot.
3. Storyboardiser l'épisode en plans de 5 s citant les images de la bible.
4. Générer depuis la même référence détourée sans fond parasite.
5. Contrôler chaque clip : visage, pilosité, tenue, mains, décor récurrent.
6. Rejeter tout clip où le personnage devient quelqu'un d'autre, même beau.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : video-refs-continuity, character-consistency, image-to-video-start-image-prep.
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
