# Biela — builder vidéo en clips de 5 s
## Quand l'utiliser
- Produire une vidéo longue dans un builder hébergé type Biela : pub, série, présentation.
- Découper un script en scènes de 5 s, chacune avec image de départ, prompt et durée cible.
## Méthode
1. Écrire le script complet d'abord, chronométré à voix haute (environ 2,5 mots/s en FR posé).
2. Découper en unités de 5 s : une action, un lieu, un mouvement de caméra par clip.
3. Pour chaque clip : image de départ validée (même personnage, même tenue), prompt court, négatifs sobres.
4. Générer clip par clip ; noter modèle, seed si exposé, durée réelle et défauts dans un journal de production.
5. Rejeter tout clip filigrané, déformé (mains, texte, visage) ou hors continuité ; régénérer ce clip seul.
6. Télécharger chaque clip retenu immédiatement (les quotas et liens expirent), nommer `clip-01.mp4`… dans l'ordre.
7. Monter localement avec ffmpeg : conformer 720×1280, couper les têtes/queues molles, enchaîner sec.
8. Poser la voix off entière par-dessus et synchroniser les images sur la voix, jamais l'inverse mot à mot.
9. Ajouter motion design, sous-titres et sons d'interface dans Remotion/HyperFrames ou ffmpeg.
10. QA frames de chaque clip avant livraison (voir ai-video-qc-frames-contact-sheet).
## Prompt de clip (gabarit)
- Sujet + action unique + décor + lumière + mouvement de caméra + ce qui reste fixe.
- Exemple : « femme debout souriante, présente le produit à deux mains, boutique lumineuse, lent dolly-in, visage et tenue inchangés, aucun texte à l'écran ».
- Ne jamais demander de texte lisible au modèle vidéo : le texte se pose au montage.
## Budget et quotas
- Compter les clips avant de générer : durée cible / 5 = nombre de générations minimum, plus 30 % de rerolls.
- Vérifier le quota restant et le filigrane du palier gratuit avant la première génération, pas après.
- Si le builder bloque (quota, file, échec), passer à l'outil gratuit suivant sans filigrane, même image de départ.
## Pièges
- Clip long unique : dérive du visage et de la tenue ; les clips de 5 s bornent la dérive.
- Changer d'image de départ entre clips d'une même scène : casse la ressemblance.
- Audio natif du builder en langue imprévue : le retirer au montage si une voix off est prévue.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Ouvrir le builder et vérifier le solde de crédits/quota affiché avant toute génération.
2. Créer le projet au format vertical 9:16 et nommer les scènes dans l'ordre du script.
3. Importer les images de départ validées, une par scène, sans les recadrer dans le builder.
4. Coller le prompt de chaque scène depuis le journal, pas de réécriture improvisée.
5. Générer une scène test, contrôler visage/produit/filigrane, puis seulement lancer la série.
6. Télécharger chaque clip retenu dès sa validation et cocher le journal.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : video-gen-model-router-budget, hosted-video-free-chain-watermarkfree, generated-clips-montage-ffmpeg.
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
