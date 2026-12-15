# MidGenAI — texte→vidéo gratuit sans crédit annoncé (vérifié 13 déc. 2026)
## Identité
- Domaine officiel : https://www.midgenai.com/ ; page vidéo https://www.midgenai.com/text-to-video.
- Droit applicable : Inde (CGU §18, maj 5 oct. 2026) ; éditeur non nommé juridiquement dans les CGU lues. Nom proche de Midjourney mais sans lien prouvé — ne pas confondre.
- Modèle vidéo non nommé ; privacy cite des fournisseurs tiers possibles (Google AI, NVIDIA, Hugging Face…) sans attribuer le modèle vidéo.
- Suite : texte→image, image→image, texte→vidéo, détourage, TTS. PAS d'image→vidéo : aucune première frame imposée, donc pas de continuité personnage/produit fidèle.
## Offre gratuite réelle (site + CGU, 13 déc. 2026)
- Sans inscription pour démarrer, aucun plan payant trouvé, « no credits, no subscriptions, no daily caps » sur la page vidéo.
- Réserve honnête : d'autres pages officielles parlent de fair-use, files, capacité partagée et rate-limiting temporaire en pic ; CGU interdisent de contourner les rate limits. « Illimité » = pas de compteur annoncé, pas une garantie d'instantanéité.
- Clips jusqu'à 10 s, résolution « up to 1080p » annoncée, MP4, styles (cinematic, anime, 3D…), ratio/durée réglables annoncés sans liste publiée ; fps et audio non promis (prévoir muet + voix off au montage).
- Filigrane : « no watermarks » annoncé partout — vérifier les 4 coins au premier clip et à chaque changement d'interface avant tout livrable.
- Licence : CGU §8 autorise usage personnel et commercial des vidéos (marketing, social, client), sans revendiquer l'output, sous réserve droits tiers et restrictions du fournisseur IA ; pas de garantie de copyright.
- Privacy : prompts/fichiers transmis à des fournisseurs tiers ; temporaires possibles en caches/systèmes tiers ; pas de vente de données annoncée ; compte optionnel (historique/galerie) — ne pas créer sans accord, ne rien publier en galerie.
## Workflow 720p 5 s
1. Prompt anglais précis (skill midgenai-prompt-clip-5s-720p), style cohérent, ratio vertical si proposé, durée 5 s (ou générer ≤10 s et garder les 5 meilleures secondes au montage).
2. Générer sans compte ; si file/rate-limit, attendre ou passer au suivant, jamais contourner.
3. Télécharger immédiatement ; ffprobe durée/résolution/fps/audio ; frames début/milieu/fin + 4 coins (filigrane, texte, mains, visage).
4. Ramener à 720x1280 au montage (downscale si 1080p, jamais livrer 1080p sans demande) ; motion design, sous-titres, voix off entière par-dessus ; aucun prix/contact généré dans le clip.
5. Journaliser date, prompt, style, réglages, mesures, verdict.
## Place dans la chaîne gratuite
Après Flow/Vids/LoreMotion (première frame + audio + 720p natif) et en complément de Flyne : MidGenAI sert aux plans d'ambiance/B-roll texte→vidéo sans personnage récurrent quand les quotas sont épuisés ou que Flyne (2 images imposées, 480p) ne convient pas ; avant Movoa (file ~1 h) si la génération répond vite. Si filigrane apparu, qualité insuffisante ou rate-limit persistant : passer au suivant.
## Règles non négociables (utilisateur)
- Livrable 720p (720x1280 vertical), clips 5 s enchaînés, aucun filigrane livré.
- Consentement réel visage/voix/produit ; aucun upload client sensible (fournisseurs tiers non détaillés).
- Aucun paiement/compte/clé sans accord ; aucun contournement de rate limit.
## Critères d'acceptation
- Mesures ffprobe + frames inspectées ; absence de filigrane prouvée sur l'export réel, pas sur la promesse du site.
