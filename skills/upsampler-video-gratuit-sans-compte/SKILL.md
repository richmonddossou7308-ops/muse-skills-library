# Upsampler — vidéo gratuite sans compte (vérifié 13 déc. 2026, sources officielles)
## Identité prouvée
- Domaine officiel unique : https://upsampler.com — éditeur « Upsampler », Delaware limited liability company (Terms of Service, maj 16 juin 2026 : https://upsampler.com/terms-of-service). Privacy : https://upsampler.com/privacy-policy (maj 18 oct. 2026). Support : support@upsampler.com (page pricing).
- Tout autre domaine (upsampler.io/.ai/.app, clones SEO type skygen.plus/seedance.tv reprenant le nom) = non officiel : ne pas y uploader, ne pas y payer. Vérifier le domaine lettre par lettre avant upload.
- Produit d'origine : upscale image (2024), devenu studio image+vidéo multi-modèles à crédits ; les outils gratuits sont une vitrine séparée du workspace payant.
## Gratuit réel (page officielle https://upsampler.com/free-video-generator-no-signup, lue 13 déc. 2026)
- « No account / No ads / No watermark » : génération T2V et I2V (image PNG/JPG/WEBP optionnelle) sans inscription, sans e-mail, MP4 sans filigrane annoncé.
- 4 modèles gratuits seulement : LTX 2.5 (défaut, audio synchronisé), LTX 2.3 (audio, ~2x moins de quota), Wan 2.2 14B (meilleure qualité, lent, dernière frame possible), Wan 2.2 5B (rapide, ratios personnalisés).
- Durée 2-5 s. Résolution gratuite : 480p-512p paysage/portrait, 640-768 px carré. PAS de 720p natif gratuit (720p-1080p/60 fps = payant). Fps gratuit non publié : mesurer au ffprobe, ne pas inventer.
- Quota : minutes GPU quotidiennes partagées par visiteur, reset quotidien (upscaler : « within 24 hours »). Étalon officiel : ~3 clips par défaut de 2 s en LTX 2.5 par jour. Un clip 5 s LTX 2.5 consomme donc l'essentiel du jour ; prévoir 1 clip utile/jour en 5 s, ou LTX 2.3/Wan 5B pour itérer.
- File/charge : GPU partagés, file possible selon charge ; aucun temps garanti. Si quota épuisé : attendre le reset ou basculer chaîne gratuite — jamais contourner.
- Option officielle : connecter un compte Hugging Face gratuit (1 clic) bascule sur le quota GPU personnel HF et relève la limite. Compte = accord utilisateur requis, jamais créé par l'agent.
## Droits et données
- Page officielle : modèles ouverts sous LTX-2.x Community License et Apache 2.0 (Wan), aucun droit revendiqué sur la sortie, usage commercial annoncé possible, crédit non requis. Réserve : relire la licence LTX-2.x en vigueur avant un gros usage commercial (conditions propres à Lightricks possibles) ; les droits sur l'image uploadée restent ceux de son titulaire.
- Terms : propriété des images générées transférée à l'utilisateur, usage commercial permis (rédaction centrée image ; pour la vidéo s'appuyer aussi sur la FAQ officielle ci-dessus). 18 ans minimum, y compris outils gratuits anonymes.
- Uploads envoyés sur serveurs GPU, filtrés automatiquement avant exécution ; pages outils gratuits : traitement transitoire, expiration automatique, pas de galerie ni d'entraînement annoncés. Privacy : les prestataires IA reçoivent image/prompt/réglages (pas nom/e-mail/paiement), IP et usage collectés, Sentry session replay masqué, pas de vente de données, hébergement US. Ne pas uploader de document sensible/client confidentiel sans accord.
## Payant (à ne pas activer sans accord) — https://upsampler.com/pricing
- Pay as you go 0 $/mois, 4 cents/crédit, 0 crédit offert (achat requis, packs dès 10 $ rapportés) ; Pro 15 $/mois 1000 crédits (1,5c), Premium 30 $ 2300 (1,3c), Business 95 $ 8000 (1,2c). Crédits achetés sans expiration, crédits mensuels non reportés. Licence commerciale + API sur tous les plans payants. Modèles premium (Veo, Kling, Seedance, Wan 3.0, LTX 2.5 plein format…) à crédits/seconde.
## Place dans la chaîne gratuite
- Après Flow/Vids/LoreMotion (720p vertical natif, audio, quotas plus larges) ; en appoint précieux quand ils sont épuisés : 1 clip 5 s/jour sans compte ni filigrane, Wan 14B pour la qualité ou LTX pour l'audio d'ambiance, puis upscale 720p (skill upsampler-upscale-video-gratuit-720p ou pipeline local).
- Avant Movoa si le plan est simple et le quota du jour intact (pas de file ~1 h) ; après Movoa/CogVideoX en ligne si le quota Upsampler est déjà consommé. Ne jamais promettre une série entière sur ce seul quota.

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
