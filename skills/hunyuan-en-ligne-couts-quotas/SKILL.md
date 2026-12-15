# Hunyuan en ligne : coûts, quotas, vérité sur « no token caps »

## Chiffres officiels vérifiés (13 déc. 2026)
- International (doc prix maj 2026-12-04) : Hy-Video-v1.5 720p = 1,60 USD/million de tokens, consommation 30 000 tokens/seconde, soit 0,048 USD/s.
- Clip maison 5 s = 150 000 tokens = 0,24 USD par clip (avant taxes éventuelles selon pays d'enregistrement). Montage 30 s = 6 clips ≈ 1,44 USD ; 60 s = 12 clips ≈ 2,88 USD, hors régénérations rejetées.
- Donc « no token caps » est trompeur : chaque seconde consomme des tokens facturés, le post-payé se règle à l'heure, et le service s'arrête quota épuisé si le post-payé n'est pas activé.
- Pack gratuit INTERNATIONAL (doc maj 2026-12-02, campagne jusqu'au 31 déc. 2026) : 1 million de tokens pour les modèles de LANGAGE (1 an), 100 crédits Hy3D (1 an) ; AUCUN quota vidéo gratuit n'est listé dans cette page officielle. Ne pas promettre de clips gratuits intl sans le voir en console.
- Gel de solde à la réclamation/activation : 30 USD (modèles de langage Hunyuan) / 10 USD (autres langages) selon la doc ; solde ou limite de crédit insuffisant = échec. Carte liée de toute façon requise.
- Chine (doc maj 2026-06-10) : 50 crédits gratuits uniques (1 an, réclamation manuelle, concurrence 1) couvrant les interfaces vidéo ; ancien tarif 1,5 crédit/clip 5 s 720p, crédit ≈1-1,2 yuan ; migration vers TokenHub, ancien HY-Video-1.5 Chine retiré le 30 sept. 2026 au profit de versions facturées au token. Inaccessible sans compte chinois : ne pas budgéter dessus depuis le Bénin.
- Échec de génération : non facturé côté Chine (doc crédits) ; côté intl, vérifier tokenhub_usage et la facture, ne pas supposer.

## Déroulé pas à pas avant tout appel
1. Relire la page prix intl le jour même (les tarifs bougent, promos datées).
2. En console TokenHub, noter quota vidéo affiché, solde, gel éventuel, état post-payé (doit rester OFF sans accord).
3. Budgéter en clips : nombre de plans × 0,24 USD × facteur régénération 1,5-2.
4. Obtenir l'accord explicite sur le montant maximal, générer, comparer facture réelle vs estimation.
5. Arrêter dès le plafond atteint ; ne jamais activer post-payé/auto-recharge en silence.

## Pièges
- Convertir les crédits Chine en promesse Bénin ; mélanger yuans et USD.
- Croire que le million de tokens gratuits langage paie la vidéo : catégories séparées.
- Oublier taxes, gel de solde et pré-autorisation carte dans le « gratuit ».
- Laisser une clé API sans plafond de dépense dans un script en boucle.

## Critères d'acceptation
- Estimation écrite avant génération, coût réel mesuré après, écart expliqué, aucun dépassement sans accord.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM, aucun GPU — le local Hunyuan est impossible, seule la voie en ligne compte ici.
- Ne jamais annoncer « gratuit illimité » / « no token caps » : la facturation officielle est au token.
- Aucun contournement : pas de faux numéro +86, pas de VPN pour passer une restriction territoriale, pas de compte tiers acheté.

## Sources officielles (lues le 13 déc. 2026)
- Démo/vitrine : https://aivideo.hunyuan.tencent.com/ (anglais, modèle 13B d'origine, exemples de prompts ; aucun bouton de génération, prix, quota, filigrane ni droits dans le texte officiel récupéré).
- API internationale : https://www.tencentcloud.com/document/product/1300/83716 (maj 2026-10-16) — hy-video-v1.5, 5 s fixe, 720p fixe.
- Prix international : https://www.tencentcloud.com/document/product/1300/78937 (maj 2026-12-04) — 1,60 USD/million tokens, 30 000 tokens/s en 720p.
- Pack gratuit international : https://www.tencentcloud.com/document/product/1300/80423 (maj 2026-12-02, campagne jusqu'au 31 déc. 2026).
- Compte international : https://www.tencentcloud.com/document/product/378/80429 et inscription https://www.tencentcloud.com/document/product/378/17985 (maj 2026-11-25).
- Chine (à ne pas confondre) : https://cloud.tencent.com/document/product/1616/118994 (maj 2026-06-10, migration TokenHub, 50 crédits gratuits) et https://cloud.tencent.com/product/tokenhub.
- Conditions TokenHub intl : https://www.tencentcloud.com/document/product/301/78869 (effet 2026-08-24).
- Yuanbao : https://yuanbao.tencent.com/chat/ai-creation (interface chinoise).
- NON officiel, ne pas recommander : freepikai.net/en/hunyuan-video-ai (autre groupe, pas Tencent) ; tout site « illimité gratuit » tiers.

## Exemple d'application
- Brief : pub verticale 720×1280, clips de 5 s enchaînés, voix féminine entière ajoutée au montage.
- D'abord épuiser la chaîne gratuite ; Hunyuan seulement si quota gratuit épuisé ET budget approuvé par écrit.
- Un clip test, QA frames, coût réel mesuré, puis décision de série.
- Signaler toute réserve : quota non confirmé en console, carte requise, droits à relire.

## Journal à tenir
- Date, projet, voie (TokenHub intl), modèle hy-video-v1.5, prompt exact, seed, task_id.
- Tokens consommés, coût USD réel, solde/quota restant, verdict retenu/rejeté et raison.
- Comparaison honnête : un clip Hunyuan payant coûte moins qu'un abonnement mensuel inutilisé, mais plus que zéro — la chaîne gratuite reste prioritaire.
- Toute promo datée (campagne pack gratuit jusqu'au 31 déc. 2026) doit être revérifiée avant d'être annoncée à l'utilisateur.
