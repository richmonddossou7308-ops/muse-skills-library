---
name: infinitetalk-long-dubbing
description: InfiniteTalk sparse-frame audio-driven dubbing and image-to-video, Apache-2.0, 480p/720p, unlimited-length design on Wan2.1-14B. Use when dubbing or animating long presenter segments with head, body and expression sync. Not for small GPUs or quick drafts.
---

# InfiniteTalk Long-Form Dubbing and Avatar (720p)

## Quand l'utiliser
Use when : Doublage et avatar longue durée en 720p avec corps et expressions synchrones.
Not for : Petit GPU, brouillon rapide, ou machine sans place pour de gros poids.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Apache-2.0 selon le dépôt MeiGen-AI ; encodeur audio chinese-wav2vec2-base étiqueté MIT.
- Basé Wan2.1-I2V-14B : poids lourds, aucun chiffre VRAM officiel simple ; quantification et mode low-VRAM documentés.
- Résolutions --size infinitetalk-480 ou infinitetalk-720 ; audio CFG optimal documenté entre 3 et 5.

## Étapes concrètes
1. Choisir image-to-video (photo) ou video-to-video (doublage d'un plan existant).
2. Segmenter en clips d'environ une minute pour garder identité et couleur stables.
3. Régler audio CFG 3-5 ; monter pour resserrer la synchro, surveiller le jitter.
4. Mode streaming et motion_frame selon la doc pour les longues durées.
5. Assembler, sous-titrer, exporter 720p ; contrôler la dérive couleur entre segments.

## Paramètres et réglages documentés
- --num_persistent_param_in_dit 0 pour le mode très basse VRAM documenté.
- Quantification si OOM, au prix de la vitesse/qualité.

## Pièges fréquents
- Promettre une VRAM précise : le dépôt n'en donne pas une simple.
- LoRA d'accélération sur long clip : dérive couleur et perte de ressemblance signalées.
- Une seule génération de dix minutes sans contrôle intermédiaire.

## Critères qualité avant livraison
- Lèvres, tête, posture et expressions alignés sur la voix.
- Identité stable d'un segment à l'autre.
- Pas de changement de teinte peau/fond.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Très lourd : réservé aux machines ou locations GPU adaptées, avec accord avant tout coût.
- Encodeur audio entraîné surtout chinois : tester le français sur extrait.
- Les licences code, poids et données d'entraînement sont trois choses
  différentes : vérifier les trois avant un usage commercial ou client.
- Aucun clonage de visage ou de voix sans consentement explicite de la
  personne ; jamais d'usurpation d'identité.
- Les chiffres GPU/licence ci-dessus viennent des docs publiques lues ;
  revérifier la page officielle avant une production coûteuse.

## Checklist de production
- Brief écrit : objectif, public, langue, durée, format 720p, date de livraison.
- Droits vérifiés : visage, voix, musique, images, textes affichés.
- Script relu à voix haute et chronométré avant synthèse.
- Voix validée en entier avant animation ou lip-sync.
- Premier segment de 5 à 10 s validé avant le lot complet.
- Sous-titres relus en muet, orthographe et chiffres contrôlés.
- Mix écouté au casque et sur haut-parleur de téléphone.
- Export 720p mesuré : durée, résolution, poids, aucun filigrane.
- Licence de chaque brique notée dans le dossier projet.
- Version livrée archivée avec son script et ses réglages exacts.

## Sources publiques lues
README MeiGen-AI/InfiniteTalk lu 2026-12-12.
