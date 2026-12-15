# Upsampler — vigilance (vérifié 13 déc. 2026, sources officielles uniquement)
## Sources à relire le jour même
- Gratuit vidéo : https://upsampler.com/free-video-generator-no-signup
- Outils gratuits (91, dont 71 IA quota quotidien, 20 navigateur illimités) : https://upsampler.com/free-tools
- Pricing : https://upsampler.com/pricing — Terms (16 juin 2026) : https://upsampler.com/terms-of-service — Privacy (18 oct. 2026) : https://upsampler.com/privacy-policy
## Corrections aux affirmations qui circulent
- « Wan 2.2 14B/5B + LTX 2.5 gratuits sans inscription » : VRAI, plus LTX 2.3, sur upsampler.com uniquement.
- « Gratuit » ≠ illimité : minutes GPU quotidiennes partagées, ~3 clips 2 s LTX 2.5/jour ; charge/file variables ; 480-512p, 2-5 s, fps gratuit non publié.
- « Commercial autorisé » : annoncé par la FAQ officielle (LTX-2.x Community License, Apache 2.0, aucun droit revendiqué, crédit non requis) ; mais relire la licence LTX-2.x avant gros volume commercial et garder les droits sur les entrées. Certains comparateurs tiers disent l'inverse en confondant avec la licence commerciale des plans payants : trancher par la page officielle du jour + licence modèle.
- Compte Hugging Face optionnel pour plus de quota : officiel, mais compte = accord utilisateur ; jamais obligatoire pour le premier clip.
## Données et sécurité
- Uploads sur GPU distants, filtre automatique avant exécution, traitement transitoire/expiration annoncés sur les pages outils ; prestataires IA reçoivent image/prompt/réglages sans identité/paiement ; IP/usage loggés, Sentry replay masqué, pas de vente de données, hébergement US (Privacy).
- Terms : 18+, accès automatisé/bot/script interdit hors API, contenus explicites/mineurs/usurpation interdits, licence limitée d'hébergement des uploads pour fournir le service, propriété des sorties à l'utilisateur.
- Phishing : seul upsampler.com est officiel (Delaware LLC, support@upsampler.com). Clones SEO reprenant « Upsampler » sur d'autres domaines : aucun upload, aucun paiement, aucune connexion Google/HF depuis ces pages.
- Paiement : jamais sans accord explicite ; PAYG 4c/crédit sans crédit offert, Pro 15 $/1000, Premium 30 $/2300, Business 95 $/8000 ; remboursements encadrés (7 j abonnement peu utilisé, 30 j crédits non utilisés).
## Décision type
- Clip d'appoint 5 s sans filigrane, quota du jour intact : GO gratuit, upscale 720p ensuite.
- Série longue, délai serré, 720p natif exigé : chaîne Flow/Vids/LoreMotion d'abord, Upsampler en renfort d'1 clip/jour.
- Demande de paiement/compte/contournement : STOP, accord utilisateur ou bascule outil gratuit suivant.

## Règles non négociables (utilisateur, Bénin)
- Sortie livrable 720p vertical 720x1280, clips image-to-video de 5 s enchaînés ; jamais 1080p sauf demande explicite (downscale si l'upscale rend ~1080p).
- Aucun filigrane visible livré ; si un filigrane apparaît à l'export réel, écarter le clip, ne pas rogner un logo.
- Aucun paiement, aucun compte (Upsampler ou Hugging Face), aucune clé sans accord explicite de l'utilisateur.
- Aucun contournement : pas de multi-comptes, rotation IP/VPN pour quota, script/bot/scraping (les Terms Upsampler interdisent l'accès automatisé hors API), pas de fausse identité.
- Consentement réel pour visage/voix/produit d'une vraie personne ; pas d'usurpation, pas de contenu explicite ni impliquant des mineurs (interdits Upsampler, filtre automatique).
- Voix off gardée entière, jamais découpée mot à mot ; l'audio natif LTX ne remplace pas la voix off validée sans écoute.
- Annoncer honnêtement : natif 480-512p upscalé ≠ 720p natif ; quota consommé ; ce qui est mesuré vs estimé.
## Vérification avant annonce
- ffprobe : durée, résolution, fps, audio présent/absent, poids. Frames extraites inspectées (visage, mains, texte, 4 coins filigrane).
- Relire la page officielle le jour même : modèles, quota et prix changent vite. Dater tout chiffre.
