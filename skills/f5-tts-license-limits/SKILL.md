---
name: f5-tts-license-limits
description: F5-TTS zero-shot cloning with MIT code but CC-BY-NC-4.0 official weights trained on Emilia, English/Chinese base. Use when evaluating F5-TTS for ads or client narration and choosing a commercial-safe voice. Not for commercial output with official checkpoints.
---

# F5-TTS Voice Cloning: Code MIT, Weights Non-Commercial

## Quand l'utiliser
Use when : Utiliser F5-TTS sans violer la licence de ses poids officiels.
Not for : Pub ou livrable client avec les checkpoints officiels CC-BY-NC.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Code MIT ; poids officiels CC-BY-NC-4.0 à cause des données Emilia, écrit dans le README.
- Base officielle anglais/chinois ; autres langues = checkpoints communautaires aux licences variées, à vérifier un par un.
- Référence courte plus sa transcription ; consentement de la voix.

## Étapes concrètes
1. Classer l'usage : personnel/recherche ou commercial.
2. Commercial : écarter les poids officiels, choisir OpenVoice/CosyVoice/Kokoro ou un checkpoint communautaire à licence permissive vérifiée.
3. Noter le checkpoint exact et sa licence dans le dossier projet.
4. Tester la prononciation française seulement si le checkpoint la revendique.

## Paramètres et réglages documentés
- Aucun réglage ne transforme CC-BY-NC en droit commercial.
- Le nom F5-TTS ne dit pas la licence : c'est le checkpoint qui compte.

## Pièges fréquents
- Lire MIT sur GitHub et conclure libre pour client.
- Checkpoint communautaire français supposé libre sans lire sa carte.

## Critères qualité avant livraison
- Licence du checkpoint exact documentée avant production.
- Aucune voix client générée avec poids NC.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Skill de décision ; la qualité F5-TTS reste utile en recherche.
- Les alternatives libres peuvent sonner différemment : revalider la voix.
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
README SWivid/F5-TTS lu 2026-12-12.
