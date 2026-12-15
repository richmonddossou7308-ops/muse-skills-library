---
name: minimax-h3-free-hosted
description: Use when generating MiniMax H3 clips free and watermark-free through hosted lanes (LoreMotion, Movoa) for a user with no GPU, 720p and 5-second clips preferred. Not for local weights, paid API integration, or Hailuo free trial.
---

# MiniMax H3 gratuit hébergé, sans filigrane

## Quand utiliser
- Use when: l'utilisateur veut des clips MiniMax H3 (vidéo + audio natif
  synchronisé) gratuits, sans filigrane, sans GPU local.
- Use when: clips courts image-to-video ou text-to-video enchaînés
  (règle utilisateur : 5 s, 720p vertical 720x1280 par défaut).
- Not for: installation locale des poids (voir minimax-h3-video et
  minimax-h3-cpu-gate), intégration API payante (minimax-hailuo-video),
  prompts cinéma fal (h3-cinematic-prompter).

## Faits datés (vérifiés 12 déc. 2026, sources officielles des hébergeurs)
MiniMax H3 : lancé 31 juil. 2026, poids H3-Base publiés 3 août 2026.
Sortie officielle : 4-15 s, 24 fps, audio stéréo natif 32 kHz,
768p natif local, 2K seulement via H3-Regenerate-2K hébergé.
Le français fait partie des 11 langues de dialogue stables.

## Voies gratuites réelles, par ordre de préférence
1. **LoreMotion (loremotion.com)** — meilleure voie pour le cahier des
   charges 720p/5 s : H3 gratuit illimité avec compte gratuit
   (premier clip sans compte), 720p jusqu'à 5 s ou 480p jusqu'à 15 s,
   audio synchronisé, aucun filigrane, usage commercial annoncé.
   Contrepartie : une courte publicité avant chaque rendu, file
   partagée (720p et 480p >10 s un à la fois si >15 jobs en attente).
   Rendu H3 annoncé ~1 min hors file.
2. **Movoa (movoa.ai)** — H3 gratuit sans plafond quotidien avec compte
   gratuit, mais 480p et 4 s seulement, aucun filigrane, audio natif,
   usage personnel seulement sur le gratuit. Premier clip sans compte.
   File gratuite parfois ~1 h après le premier clip (constaté déc. 2026).
   Payant Starter 14,90 $/mois : 768p jusqu'à 15 s, commercial.
3. **Hailuo AI officiel (hailuoai.video)** — à écarter en gratuit :
   crédits d'essai uniques expirant en 3 jours, téléchargements
   filigranés. Sans filigrane seulement en payant (Standard ~10,50-14,99
   $/mois selon promo, 1 000 crédits, ~143 s de H3 768p).
4. **API MiniMax / fal / Replicate** — payant à la seconde, aucun
   gratuit durable : MiniMax H3 0,08 $/s en 768p, 0,13 $/s en 2K ;
   H3-Lite 0,04 $/s 768p, 0,025 $/s 480p ; fal H3 0,06 $/s 768p.
   Ne jamais créer de compte ni saisir de clé sans accord explicite.
5. **Infinall** : aucun accès H3 documenté publiquement au 12 déc. 2026 ;
   son onglet Video héberge d'autres modèles à crédits. Vérifier dans
   l'app avant de promettre H3 dessus.

Attention aux sites imitant MiniMax (minimaxm.com, minimax-h3.app,
minimaxh3.app, minimax-h3.io...) : ce ne sont pas MiniMax officiel.
Officiels : minimax.io, platform.minimax.io, hailuoai.video,
huggingface.co/MiniMaxAI/MiniMax-H3, github.com/MiniMax-AI/MiniMax-H3.

## Procédure
1. Préparer image de départ 9:16 et prompt par clip de 5 s : une action,
   un mouvement de caméra, dialogue français court entre guillemets,
   ambiance sonore et musique décrites dans le même prompt (H3 génère
   image et son ensemble, pas de doublage après coup).
2. LoreMotion d'abord en 720p/5 s ; si file bloquée ou refus, basculer
   Movoa 480p/4 s puis upscale propre au montage, en le signalant.
3. Ne jamais livrer un clip filigrané ni rogner un filigrane : régénérer
   sur l'autre voie.
4. Vérifier chaque export : durée, résolution, piste audio présente,
   bouche synchronisée sur le dialogue, aucun logo coin bas-droit.
5. Conformer au montage : 720x1280, même fps, voix off gardée entière
   si elle remplace l'audio natif ; ne pas découper mot à mot.
6. Journaliser : voie, heure, file d'attente, échecs et motifs exacts.
   Ne jamais promettre un délai basé sur une file gratuite inconnue.

## Limites honnêtes
- Gratuit hébergé = file, publicité (LoreMotion) ou 480p/4 s (Movoa).
- Aucune voie gratuite ne donne 768p/2K illimité sans contrepartie.
- Les limites changent vite : revérifier la page pricing de
  l'hébergeur le jour même avant de promettre.
- Usage commercial : LoreMotion l'annonce en gratuit, Movoa gratuit =
  personnel seulement ; pour une pub client, préférer LoreMotion ou
  un palier payant validé par l'utilisateur.
