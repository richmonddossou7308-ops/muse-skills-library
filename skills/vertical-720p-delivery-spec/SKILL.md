# Spécification de livraison verticale 720p
## Cible par défaut
- 720×1280 (9:16), H.264 High, yuv420p, 30 fps, audio AAC 128–160 kb/s stéréo.
- Jamais 1080p/HD par défaut : 720p est la règle, sauf demande explicite contraire.
- Loudness intégré -14 LUFS, true peak ≤ -1 dBTP, voix intelligible sur haut-parleur de téléphone.
## Encodage
`ffmpeg -i montage.mp4 -vf scale=720:1280 -r 30 -c:v libx264 -profile:v high -crf 20 -preset medium -c:a aac -b:a 128k -movflags +faststart livraison-720p.mp4`
- CRF 19–21 pour la qualité, 22–23 si un plafond de poids est imposé (ex. ≤ 10 Mo).
- faststart pour lecture immédiate en streaming et aperçu mobile.
## Mesures avant annonce
1. `ffprobe` : résolution, fps, durée exacte, codecs.
2. Poids réel du fichier en Mo, comparé au plafond demandé.
3. Loudness mesuré (ffmpeg loudnorm en analyse ou ebur128), pas estimé.
4. Planche contact du fichier livré : début, milieu, finale, cartes et sous-titres.
5. Lecture test sur téléphone si possible ; sinon dire honnêtement que le test téléphone reste à faire.
## Livraison
- Fichier nommé clairement (projet, version, 720p) dans le dossier des livrables.
- Lien de téléchargement direct en plus de l'aperçu chat, qui échoue souvent sur les vidéos.
- Annoncer les réserves réelles : plan Ken Burns, synchro au niveau segment, quota, etc.
- Ne jamais présenter comme validée une version que l'utilisateur n'a pas encore approuvée.
## Pièges
- Upscale 480p → 720p présenté comme natif : le dire et préférer régénérer ou upscaler proprement.
- Fichier énorme pour WhatsApp : recompresser en gardant la lisibilité des textes.
- Métadonnées ou piste sous-titres parasite héritée d'un outil : nettoyer à l'export.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Encoder en 720×1280 H.264 yuv420p 30 fps, AAC, faststart.
2. Choisir le CRF selon qualité visée et plafond de poids imposé.
3. Mesurer durée, résolution, poids et LUFS du fichier livré.
4. Planche contact du fichier final : début, milieu, finale, textes.
5. Nommer clairement projet, version et 720p dans le livrable.
6. Fournir un lien direct et annoncer les réserves réelles.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : generated-clips-montage-ffmpeg, video-finish, ai-video-qc-frames-contact-sheet.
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
