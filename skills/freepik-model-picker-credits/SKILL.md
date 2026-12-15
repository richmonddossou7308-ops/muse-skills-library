---
name: freepik-model-picker-credits
description: "Use when: choisir un modèle vidéo Freepik/Magnific selon crédits, durée, résolution, audio. Not for: autres plateformes, API sans tarifs propres, choix sans lire le coût affiché."
---

# Choisir un modèle vidéo sur Freepik/Magnific

Vérifié le 13 déc. 2026 : page pricing officielle (coûts) et doc
officielle des modèles vidéo (30+ modèles, plusieurs fournisseurs).
La doc peut accuser un retard sur la page pricing (Seedance 2.5,
Kling 4.0, Wan 3.0, HappyWan, MiniMax H3 vus au pricing) : le sélecteur
de modèles dans le générateur fait foi au moment de générer.

## Familles confirmées officiellement

- Kling : 2.1, 2.5, 2.6 (+ Motion Control), O1, 3.0 (+ Omni, Motion
  Control, 4K), 4.0 (jusqu'à 30 s, multi-keyframes, audio stéréo).
- Google : Veo 3.1 et Veo 3.1 Fast (720p-4K, audio natif, lip-sync),
  Gemini Omni 1.1 (360p-4K, texte/image/vidéo vers vidéo, 6 références).
- Seedance : 1.5 Pro, 2.0, 2.0 Fast, Draft ; 2.5 et 2.5 Flash/Draft au pricing.
- MiniMax : Hailuo 02, Hailuo 2.3 et 2.3 Fast (768p-1080p) ; H3 / H3 Max
  / H3 Max Turbo au pricing.
- Runway : Gen 4, Gen-4.5, Act Two (720p, start frame, seed).
- Wan : 2.2, 2.2 Animate Move, 2.5, 2.6, 2.7 ; Wan 3.0 et HappyWan au pricing.
- PixVerse 5.5 et 6, Grok Imagine Video, Omni Human 1.5 et Veed Fabric 1.0
  (lip-sync), Live Illustrations.
- Luma : cité dans le comparatif officiel du blog Magnific, mais absent
  de la table doc des modèles au 13 déc. 2026 : ne pas le promettre,
  vérifier dans le sélecteur.

## Coûts pricing officiels (exemples, modifiables sans préavis)

- Kling 2.5 720p : 140 crédits / 5 s (Free gens Relax en Plus/Pro).
- MiniMax H3 Max Turbo 768p : 200 crédits / 5 s ; H3 Max 768p : 400 / 5 s ;
  H3 2K : 550 / 5 s.
- Kling 3.0 Pro 1080p : 450 crédits / 5 s.
- Kling 4.0 1080p : 840 crédits / 3 s (990 avec entrée vidéo).
- Wan 3.0 720p : 200 crédits / 2 s ; HappyWan 720p : 280 / 2 s.
- Seedance 2.0 480p : 580 / 4 s ; 2.0 Fast 720p : 940 / 4 s ;
  2 Pro 720p : 1 120 / 4 s ; 2.5 720p : 1 760 / 4 s ; 2.5 1080p : 3 160 / 4 s.
- Gemini Omni 1.1 1080p : 720 crédits / 3 s.
- Google Veo 3.1 4K avec audio : 2 080 crédits / 4 s, le plus cher listé.
- Premium 240 000 crédits/an = environ 109 vidéos Seedance 2.5 720p 5 s
  selon la page pricing : la vidéo haut de gamme vide vite le solde.

## Règles de choix pour pubs 720p verticales 5 s

1. Défaut économique : Kling 2.5 720p (Relax si Plus/Pro, sinon 140 crédits).
2. Personnage parlant / dialogue : Veo 3.1 (audio + lip-sync) en 720p,
   jamais 4K pour une livraison 720p ; vérifier le coût 720p affiché.
3. Produit et mouvement contrôlé : Kling 3.0 / 3.0 Omni (start/end frame)
   ou Hailuo 2.3 (contrôle de trajectoire), en 720p si proposé.
4. Multi-plans en une génération : Kling 3.0/4.0, Wan 2.6/3.0, Seedance 2.x,
   seulement si le montage local ne suffit pas.
5. Brouillon rapide : Hailuo 2.3 Fast, Veo 3.1 Fast, Seedance Draft, 480p.
6. Texte, image ou vidéo en entrée selon le modèle ; image-to-video par
   défaut pour garder le produit et le visage réels de l'utilisateur.
7. Durées usuelles 4-10 s selon modèle (Kling 4.0 jusqu'à 30 s,
   Veed Fabric jusqu'à 300 s) ; fps le plus souvent 24 selon Magnific.
8. Audio natif seulement sur modèles marqués audio ; sinon voix off au montage.

## Procédure avant chaque génération payante

1. Nommer le besoin en une phrase : mouvement, visage, dialogue, durée.
2. Comparer au plus 3 modèles sur coût affiché pour 720p 9:16 5 s.
3. Générer 1 test sur le moins cher plausible, QA visage/mains/texte.
4. Ne monter en gamme que si le test échoue pour une raison nommée.
5. Noter coût réel prélevé ; les coûts officiels peuvent changer à tout moment.

## Sources officielles

- https://www.magnific.com/pricing?origin=pikaso_mcp_tool_limit
- https://www.magnific.com/ai/docs/video-ai-models
- https://www.magnific.com/ai/video-generator
- https://www.magnific.com/blog/best-ai-video-generator-2026/
