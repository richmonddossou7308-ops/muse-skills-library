---
name: cosyvoice-multilingual-tts
description: CosyVoice/Fun-CosyVoice3 Apache-2.0 multilingual TTS, nine languages including French in 3.0, zero-shot cloning and streaming. Use when presenter narration needs expressive multilingual voice with commercial-friendly license. Not for languages outside the model card or cloning without consent.
---

# CosyVoice Multilingual TTS and Zero-Shot Clone

## Quand l'utiliser
Use when : Voix présentateur expressive multilingue, licence commerciale claire.
Not for : Langue hors carte modèle, ou clonage sans consentement.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Apache-2.0 code et poids Fun-CosyVoice3-0.5B selon carte modèle.
- CosyVoice3 : neuf langues (zh, en, fr, es, ja, ko, it, ru, de) et dialectes chinois ; sortie 24 kHz.
- Aucun chiffre VRAM officiel simple dans README/carte : mesurer, ne pas inventer.

## Étapes concrètes
1. Choisir le checkpoint exact et noter sa carte ; ne pas mélanger les générations 1/2/3.
2. Référence courte propre pour le zero-shot, avec sa transcription si demandée.
3. Générer par segment de souffle, contrôler émotions et débit via les instructions supportées.
4. Corriger prononciations par réécriture phonétique du script si besoin.
5. Normaliser le niveau avant lip-sync.

## Paramètres et réglages documentés
- Streaming basse latence documenté sur la lignée CosyVoice2 (premier paquet environ 150 ms).
- Prompt zero-shot CosyVoice3 avec le préfixe documenté dans les exemples officiels.

## Pièges fréquents
- Confondre les langues CosyVoice2 (zh/en/ja/ko + dialectes) avec celles de la 3.0.
- Annoncer une VRAM non documentée.
- Long paragraphe d'un bloc : prosodie qui s'essouffle.

## Critères qualité avant livraison
- Émotion adaptée au script, pas surjouée.
- Français naturel, pas d'accent parasite fort.
- Silences aux bons endroits.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Écosystème Python lourd ; figer les versions.
- Qualité variable selon la langue : tester le français réel du projet.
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
README FunAudioLLM/CosyVoice et carte Fun-CosyVoice3 lus 2026-12-12.
