---
name: openvoice-crosslingual-clone
description: OpenVoice V2 instant tone-color cloning with native French among six languages, MIT for code and weights, base TTS plus converter. Use when a consented voice must speak French or another supported language. Not for cloning without consent or languages outside the base speakers without testing.
---

# OpenVoice V2 Cross-Lingual Voice Clone (MIT, French)

## Quand l'utiliser
Use when : Cloner un timbre consenti et le faire parler français proprement.
Not for : Clonage sans consentement, ou langue non supportée promise sans test.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- MIT code et poids depuis avril 2024, usage commercial libre selon le README.
- Langues natives V2 : anglais, espagnol, français, chinois, japonais, coréen ; base MeloTTS.
- Référence vocale courte et propre ; consentement écrit de la personne.

## Étapes concrètes
1. Enregistrer ou choisir une référence nette, sans musique, une seule voix.
2. Extraire l'embedding de timbre (se_extractor) une fois et le réutiliser.
3. Générer la parole de base dans la langue cible avec MeloTTS, vitesse réglée.
4. Convertir le timbre vers la voix cible ; écouter prononciation et accent.
5. Segmenter le script et homogénéiser niveau et rythme avant animation.

## Paramètres et réglages documentés
- Le découplage base + convertisseur permet le cross-lingual : la référence n'a pas besoin de parler la langue cible.
- Watermark du convertisseur activé par défaut dans le code : le savoir, ne pas le présenter comme un défaut.

## Pièges fréquents
- Référence bruitée ou avec écho : timbre sale partout.
- Promettre toutes les langues : seules six sont natives V2.
- Cloner une voix de client/célébrité sans accord écrit.

## Critères qualité avant livraison
- Timbre reconnaissable sans effet robot.
- Français intelligible, liaisons et chiffres corrects.
- Même voix sur tous les segments.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Prosodie héritée de la base : parfois plate sur les longs textes.
- Dépendances anciennes : installation à figer et tester.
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
README myshell-ai/OpenVoice lu 2026-12-12.
