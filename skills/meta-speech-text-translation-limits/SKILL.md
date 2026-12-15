---
name: meta-speech-text-translation-limits
description: SeamlessM4T v2 speech/text translation around 100 languages and NLLB-200 text translation in 200 languages, both CC-BY-NC weights. Use when prototyping multilingual dubbing or subtitle translation and checking commercial rights. Not for commercial products with these weights or certified translation.
---

# SeamlessM4T and NLLB-200: Power With Non-Commercial Limits

## Quand l'utiliser
Use when : Prototyper traduction parole/texte très multilingue en connaissant la limite NC.
Not for : Produit commercial avec ces poids, ou traduction certifiée/médicale/juridique.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- SeamlessM4T v2 : 101 langues entrée parole, 96 texte, 35 sortie parole ; poids CC-BY-NC-4.0, SeamlessExpressive sous licence Meta séparée.
- NLLB-200 : 200 langues, phrase par phrase, CC-BY-NC, modèle de recherche non prévu pour production selon sa carte.
- GPU capable recommandé pour Seamless large 2.3B ; aucun chiffre VRAM promis ici.

## Étapes concrètes
1. Prototype : Seamless pour parole-à-parole rapide, NLLB pour brouillon de sous-titres langues rares.
2. Commercial : basculer vers Whisper + traduction relue + voix libre, ou licence séparée.
3. Toujours relire : noms propres, négations, chiffres, unités.
4. Segmenter par phrase pour NLLB, pas de document entier d'un bloc.

## Paramètres et réglages documentés
- Codes langue à trois lettres Seamless et codes Flores NLLB : vérifier le code exact de la langue cible.
- Sortie parole Seamless limitée à 35 langues, pas 101.

## Pièges fréquents
- Annoncer 100 langues parlées en sortie : faux.
- Utiliser NLLB pour un contrat ou un mode d'emploi critique sans relecture.
- Oublier l'attribution et le NC dans un livrable.

## Critères qualité avant livraison
- Sens vérifié par relecture humaine sur les passages sensibles.
- Glossaire respecté d'un segment à l'autre.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Qualité en chute sur langues peu dotées malgré la couverture annoncée.
- Pas de diarisation native Seamless : multi-locuteurs à traiter ailleurs.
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
Cartes facebook/seamless-m4t-v2-large et nllb-200 lues 2026-12-12.
