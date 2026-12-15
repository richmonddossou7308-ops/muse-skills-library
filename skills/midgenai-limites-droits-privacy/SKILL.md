# MidGenAI — limites, droits et privacy à vérifier avant usage client (13 déc. 2026)
## Sources officielles
- CGU https://www.midgenai.com/terms et privacy https://www.midgenai.com/privacy-policy (maj 5 oct. 2026) ; page vidéo https://www.midgenai.com/text-to-video.
- Droit indien, tribunaux indiens ; éditeur non nommé ; fournisseurs tiers (Google AI, NVIDIA, Hugging Face, Firebase, Supabase, Cloudflare, Cloudinary cités en catégories).
## Ce qui est prouvé / non prouvé
- PROUVÉ sur site : gratuit, sans inscription pour démarrer, sans crédits ni plafond quotidien annoncés, sans filigrane annoncé, clips ≤10 s, ≤1080p annoncé, aucun plan payant trouvé.
- PROUVÉ en CGU §8 : usage commercial des vidéos autorisé (marketing/social/client), output non revendiqué, sous réserve droits tiers + restrictions du fournisseur IA ; unicité/copyright non garantis.
- RÉSERVE : fair-use/files/rate-limiting temporaire mentionnés sur d'autres pages officielles ; contournement interdit (CGU §9). Le « illimité » marketing ne supprime pas ces limites techniques.
- NON PUBLIÉ : modèle vidéo, fps, audio, ratios exacts, taille/format d'upload, durée de rétention précise des temporaires, API. Mesurer au premier clip (ffprobe) et consigner.
## Privacy / uploads
- Prompts et fichiers peuvent partir chez des fournisseurs tiers, avec caches/backups/logs de sécurité ; rétention « aussi longtemps que raisonnablement nécessaire ».
- Compte optionnel = historique et galerie publique seulement si publication choisie : ne pas créer de compte ni publier sans accord explicite.
- Interdits : aucun asset client sensible, aucune personne réelle sans consentement documenté, aucun contenu trompeur/impersonation (CGU §5, §9).
## Checklist avant livrable
1. Export réel inspecté : 4 coins sans filigrane/tag, pas de texte généré fautif.
2. ffprobe : durée, résolution, fps, audio ; ramener à 720x1280, 5 s par clip enchaîné.
3. Droits : prompt original, aucun élément de marque/personne non autorisé ; mentionner la réserve fournisseur si le client exige une garantie.
4. Si rate-limit/file : attendre ou basculer Flow/Vids/LoreMotion/Flyne/Movoa, jamais contourner.
## Règles non négociables (utilisateur)
- 720p livré, 5 s, zéro filigrane, voix off entière, aucun paiement/compte sans accord.
