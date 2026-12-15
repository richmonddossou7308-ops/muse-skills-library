# Choisir le modèle vidéo IA selon budget et filigrane
## Principe
- Le vrai prix = coût par clip *utilisable* de 5 s en 720p, rerolls inclus, pas le prix affiché par seconde.
- Un palier gratuit filigrané vaut zéro pour une livraison : il sert au test, jamais au produit final.
## État vérifié décembre 2026 (à revérifier avant tout engagement)
- Google Veo 3.1 via Flow : ~50 crédits/jour gratuits, clip Lite 10 crédits, audio natif, SynthID invisible ; API 0,05–0,40 $/s selon palier.
- Google Vids : ~60 s d'IA/mois gratuites sur compte personnel, 720p/1080p, pas de logo visible, SynthID invisible ; quotas déjà changés plusieurs fois en 2026.
- Kling : crédits quotidiens gratuits mais filigrane et non commercial ; payant dès ~7–9 $/mois, fort en mouvement caméra et premier/dernier frame.
- Runway Gen-4 : 125 crédits gratuits uniques (pas mensuels), filigrane gratuit ; Standard ~12–15 $/mois.
- Luma Ray3 : gratuit limité filigrané ; payant ~10–30 $/mois, keyframes et caméra précise.
- Pika : ~80 crédits/mois gratuits 480p filigranés ; effets stylisés, pas le réalisme produit.
- Hailuo/MiniMax : essai gratuit court et filigrané ; Standard ~15 $/mois, bonne physique (cheveux, tissu, eau).
- Ces chiffres bougent sans préavis : relire la page prix officielle le jour du choix et dater la note.
## Méthode de choix
1. Fixer le besoin : nombre de clips de 5 s, audio natif ou voix off séparée, premier/dernier frame, référence personnage.
2. Éliminer tout palier qui filigrane, interdit l'usage commercial visé ou plafonne sous 720p.
3. Calculer : clips × (1 + taux de reroll observé ~0,3) × coût par génération ; comparer au quota gratuit réel.
4. Tester le même plan sur deux modèles avec la même image de départ ; garder celui qui tient visage et produit.
5. Ne payer qu'après accord explicite, pour le palier minimal qui débloque sans filigrane.
## Correspondances rapides
- Dialogue natif synchronisé : Veo/Kling récents. - Caméra dirigée/keyframes : Kling, Luma.
- Édition intégrée et extensions : Runway. - Physique matière : Hailuo. - Effets fun : Pika.
- Zéro budget et sans filigrane : Vids/Flow d'abord, puis chaîne gratuite (hosted-video-free-chain-watermarkfree).
## Pièges
- Crédits « par jour » qui ne se cumulent pas ; crédits uniques présentés comme mensuels.
- Résolution annoncée en upscale, pas en génération native. - Droits commerciaux seulement sur payant.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Lister les plans à produire et leur type : dialogue, produit, caméra, transformation.
2. Pour chaque modèle candidat, noter quota gratuit, filigrane, résolution native et droits.
3. Convertir les crédits en clips de 5 s utilisables, rerolls de 30 % inclus.
4. Écarter tout palier filigrané ou non commercial pour une livraison client.
5. Tester un même plan sur les deux finalistes avec la même image de départ.
6. Dater la décision et les prix relevés : ils expirent vite.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : hosted-video-free-chain-watermarkfree, local-video-models-cpu-reality.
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
