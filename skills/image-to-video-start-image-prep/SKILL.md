# Préparer l'image de départ image-to-video
## Principe
- Le modèle vidéo hérite de tout : netteté, cadrage, mains, texte, fond. Une image propre = un clip propre.
## Étapes
1. Choisir une pose animable : sujet dégagé, mains visibles et simples, pas de croisement complexe.
2. Recadrer en 9:16 (720×1280) avec le visage dans le tiers supérieur, marge pour sous-titres en bas.
3. Zone de sécurité : rien d'essentiel dans les 12 % haut/bas (interface TikTok/Reels, sous-titres).
4. Nettoyer le fond si besoin : détourage rembg local (u2netp, CPU) puis fond uni ou décor généré cohérent.
5. Supprimer tout texte incrusté (prix, logo flou) : le modèle le fera fondre ; le texte se pose au montage.
6. Upscaler si l'image est petite : Real-ESRGAN ONNX CPU local par tuiles, ou régénérer plus grand.
7. Vérifier mains, dents, bijoux, étiquettes produit à 200 % : chaque défaut sera amplifié en mouvement.
8. Exporter PNG/JPG net, sRGB, sans bordure ni filigrane ; nommer par plan : `plan-03-start.png`.
## Cohérence série
- Réutiliser exactement la même image de départ pour tous les clips d'un même personnage quand c'est possible.
- Sinon générer les variantes depuis la même référence (même visage, tenue, coiffure) et les valider côte à côte.
- Garder un dossier `refs/` versionné : ne jamais écraser une image de départ déjà validée.
## Cas produit
- Produit entier dans le cadre, étiquette lisible mais sans texte ajouté ; fond contrasté, ombre douce.
- Pour une rotation, partir d'une vue trois-quarts plutôt que de face stricte.
## Pièges
- Image trop serrée : le modèle zoome et coupe la tête. Laisser de l'air autour du sujet.
- Fond bleu/vert résiduel au détourage : visible dès la première frame, refaire le masque.
- Photo réelle d'une personne sans consentement : ne pas animer.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Choisir la photo la plus nette et la pose la plus simple à animer.
2. Recadrer 9:16 avec air autour du sujet et visage dans le tiers supérieur.
3. Nettoyer fond et texte incrusté, détourer si nécessaire, upscaler si trop petit.
4. Inspecter mains, dents, étiquettes et bijoux à 200 % avant génération.
5. Exporter en PNG sRGB nommé par plan et archiver dans le dossier refs versionné.
6. Animer un test de 5 s et vérifier que rien ne fond ni ne mute.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : first-last-frame-bridge-720p, series-character-bible-video, product-ad-ai-clips-real-assets.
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
