# Pub produit en clips IA depuis de vraies photos
## Principe
- Vrai produit, vraies photos, vrai prix, vrai contact. L'IA anime, elle n'invente pas l'offre.
## Préparation
1. Photographier ou récupérer le produit entier, net, étiquette lisible, fond propre.
2. Détourer (rembg local) si le fond nuit ; garder une ombre de contact au montage.
3. Préparer une image de départ par produit/plan, 9:16, produit entier dans le cadre.
4. Écrire le texte voix off exact dicté par le vendeur ; le relire mot pour mot avant génération.
## Génération
- Un clip de 5 s par produit ou par argument ; mouvement simple : rotation lente, dolly-in, main qui présente.
- Interdire au modèle tout texte, prix et logo : ils seront posés nets au montage.
- Vérifier que l'étiquette et la forme du produit ne mutent pas pendant le clip.
## Montage et synchro
1. Voix off entière, jamais découpée mot à mot ; placer chaque produit à l'instant où la voix le nomme.
2. Utiliser les timestamps de faster-whisper (local) pour caler les apparitions sans hacher la voix.
3. Prix et contact en motion design lisible, dans les zones de sécurité, sans débordement de panneau.
4. Sons d'action discrets (pop) à chaque apparition, pas de whoosh excessif.
5. Finale : carte offre + contact + appel à l'action, tenue assez longtemps pour être lue et capturée.
## Formats
- 720×1280, durée selon le brief (souvent 30–45 s), fichier léger pour WhatsApp/TikTok.
- Fournir un lien de téléchargement direct en plus de l'aperçu chat.
## Pièges
- Produit régénéré de zéro : forme et étiquette fausses, clients trompés.
- Prix affiché différent du prix dicté : relecture croisée voix/écran obligatoire.
- Main générée qui tient le produit avec six doigts : rejeter ou recadrer sur le produit seul.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Récupérer les vraies photos produit et le texte exact dicté par le vendeur.
2. Relire prix, contact et noms de produits mot pour mot avant génération.
3. Préparer une image de départ par produit, produit entier, fond propre.
4. Animer chaque produit en clip de 5 s, mouvement simple, aucun texte généré.
5. Caler chaque apparition sur l'instant où la voix nomme le produit.
6. Poser prix/contact en motion design et tenir la carte finale assez longtemps.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : image-to-video-start-image-prep, voiceover-whole-take-sync-clips, motion-design-over-ai-clips.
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
