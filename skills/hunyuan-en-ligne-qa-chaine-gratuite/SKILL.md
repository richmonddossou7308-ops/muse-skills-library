# Hunyuan en ligne : QA, filigrane, droits et place dans la chaîne gratuite

## Place dans la chaîne (verdict 13 déc. 2026)
- Chaîne gratuite d'abord, dans l'ordre maison : Flow → Google Vids → LoreMotion → Movoa → CogVideoX en ligne → outil vidéo Muse. Hunyuan en ligne n'entre PAS dans la chaîne gratuite : pas de quota vidéo gratuit officiel listé côté international, carte bancaire requise, 0,24 USD/clip 5 s.
- Rôle réaliste : réserve PAYANTE bon marché et prévisible (720p/5 s natifs, exactement le format maison) quand les quotas gratuits sont épuisés et que l'utilisateur approuve un budget chiffré. Jamais en remplacement silencieux d'un outil gratuit.
- Yuanbao et la vitrine aivideo ne sont pas des voies de production pour le Bénin (Chine continentale, usage personnel non commercial pour Yuanbao ; vitrine sans droits énoncés).
- freepikai.net et consorts « illimité » : hors chaîne, non officiels, ne pas recommander.

## Filigrane et droits : ce qui est prouvé / à vérifier
- API intl : paramètre `footnote` = filigrane personnalisé optionnel bas-droite ; ne pas l'envoyer. Aucun filigrane imposé n'est documenté dans le guide API lu, mais ce n'est PAS une garantie : vérifier chaque clip livré coin bas-droite sur frames.
- Conditions TokenHub intl (effet 2026-08-24) : l'utilisateur est responsable de ses entrées et de l'usage des sorties, Tencent ne concède pas de droits de propriété intellectuelle sur le contenu généré ; relire les conditions le jour de l'activation avant une pub client, archiver la version acceptée.
- Licence open-source HunyuanVideo (exclusion UE/UK/Corée du Sud, plafond utilisateurs) = voie LOCALE, ne pas la confondre avec les conditions du service API payant.
- Visage/voix d'une vraie personne : consentement réel requis, quelle que soit la voie.

## QA pas à pas de chaque clip
1. ffprobe : durée ~5 s, 720×1280, fps mesuré, audio présent ou non noté.
2. Frames début/milieu/fin + coin bas-droite zoomé : filigrane, texte déformé, mains, identité.
3. Comparer au storyboard : action unique respectée, produit intact, fond stable.
4. Coût réel (tokens/facture) vs budget approuvé ; rejeter = régénérer seulement si le budget le permet.
5. Archiver : prompt, seed, task_id, coût, conditions acceptées, verdict retenu/rejeté.

## Pièges
- Retirer un filigrane au montage/crop pour le livrer : interdit, écarter l'outil.
- Promettre « droits commerciaux inclus » sans avoir relu les conditions en vigueur.
- Basculer en payant parce qu'un outil gratuit est lent, sans accord chiffré.
- Livrer un clip Yuanbao/vitrine dans une pub client.

## Critères d'acceptation
- Clip sans filigrane vérifié, droits relus et archivés, coût dans le budget approuvé, place dans la chaîne justifiée par écrit.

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
