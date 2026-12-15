---
name: dubbed-audio-mix-ducking-lufs
description: "Use when mixing dubbed voice over music/effects with ducking and measured LUFS. Not for music mastering or single voice-over without a bed."
---

# Mixage audio doublé : ducking, loudness LUFS, intelligibilité

## Quand l'utiliser / Ne pas l'utiliser
- Use when : poser voix doublée sur M&E, équilibrer, livrer niveau
  constant pour WhatsApp, TikTok, Instagram, YouTube.
- Not for : mastering musical, podcast sans musique (plus simple).
## Chaîne de mix
1. Voix : passe-haut léger si rumble, dé-esseur si TTS sifflant,
   compression douce pour régulariser, jamais écraser la dynamique.
2. M&E : niveau de base sous la voix, ducking sidechain déclenché par
   la voix, attaque rapide, relâchement 200-400 ms pour éviter pompage.
3. Réverbération courte assortie à la pièce d'origine si voix trop sèche.
4. Bus final : limiteur true peak, mesure loudness intégrée deux passes.
## Cibles mesurables (choisir selon plateforme, rapporter la mesure)
- Réseaux sociaux verticaux : autour de -14 LUFS intégrés, -1 dBTP max,
  repère courant, pas une norme imposée par chaque plateforme.
- Diffusion TV : -23 LUFS EBU R128 si cahier des charges l'exige.
- Écart voix/musique : musique nettement sous la voix pendant répliques,
  remontée naturelle aux pauses et transitions.
## Méthode deux passes loudnorm
- Passe 1 mesurer input_i, input_tp, input_lra, input_thresh.
- Passe 2 appliquer valeurs mesurées, linear si possible.
- Re-mesurer le fichier livré, pas le projet : c'est la preuve.
## Pièges
- Normaliser chaque segment séparément : niveaux qui sautent.
- Ducking trop profond : musique qui respire de façon comique.
- Voix TTS trop brillante sur téléphone : tester petit haut-parleur.
- True peak ignoré : distorsion après recompression plateforme.
## Critères qualité
- Intelligibilité totale sur haut-parleur téléphone à volume moyen.
- LUFS et dBTP mesurés écrits dans le rapport de livraison.
- Aucun pompage, aucun mot masqué par un effet ou une basse.
## Limites honnêtes
- Loudness ne corrige ni mauvaise voix ni M&E fantôme.
- Chaque plateforme renormalise : viser propre, pas plus fort que tous.

## Règles utilisateur non négociables
- Sortie vidéo 720p (720x1280 vertical ou 1280x720 paysage), jamais HD imposée.
- Aucun filigrane accepté : tout outil gratuit qui en incruste un est écarté,
  sauf accord explicite nommant cet outil et ce filigrane.
- La voix originale approuvée reste entière : ne jamais la découper mot à mot
  pour forcer une synchro, cela produit un bégaiement audible. On resynchronise
  l'image, le texte ou les segments entiers sur la voix, pas l'inverse.
- Consentement écrit de chaque personne dont on clone la voix ou dont on
  régénère le visage/bouche, avec périmètre (langues, durée, usage commercial).
  Sans consentement : voix générique licenciée, jamais imitation d'un tiers.
- Ne jamais inventer prix, noms, numéros, dates : les recopier caractère par
  caractère depuis la source approuvée et les vérifier à l'écoute finale.
- Signaler honnêtement GPU, crédits, files d'attente et limites de licence
  avant de lancer, pas après un échec.

## Livrables et traçabilité
- Fichier vidéo 720p final, audio doublé séparé en WAV, script cible approuvé.
- Rapport court : moteur et licence par étage, mesures QC, réserves connues.
- Segments sources et cibles archivés pour correction future sans tout refaire.
- Aucune publication avant validation explicite de la version exacte présentée.

## Faisabilité CPU sur la machine réelle (4 cœurs partagés, 7,8 Go RAM, ~2,1 Go dispo, aucun GPU)
- Règle : un seul modèle lourd à la fois, batch=1, segments courts, fermer le reste ;
  2,1 Go libres sont le vrai plafond, pas les 7,8 Go totaux. Mesurer RAM et temps
  sur pilote 30 s avant tout engagement de délai.
- Mixage ffmpeg CPU : parfaitement réaliste, RAM faible en flux, loudnorm deux passes rapide sur 720p/audio. Aucun GPU requis ; tester quand même sur fichier entier pour le temps d'encodage final.
