---
name: wav2lip-noncommercial-limits
description: Wav2Lip lip-sync is research/personal/non-commercial only because weights were trained on LRS2; no license file in repo. Use when evaluating Wav2Lip for a client, ad or monetized video and choosing a legal replacement. Not for shipping Wav2Lip output in commercial work.
---

# Wav2Lip: Non-Commercial Limits and Safe Alternatives

## Quand l'utiliser
Use when : Savoir quand Wav2Lip est interdit et par quoi le remplacer légalement.
Not for : Produire une pub, une vidéo monétisée ou un livrable client avec Wav2Lip.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Aucun GPU particulier à signaler ici : c'est une skill de décision licence.
- Le README officiel interdit toute forme d'usage commercial (données LRS2).

## Étapes concrètes
1. Identifier l'usage : personnel/recherche = toléré par le README ; client, pub, monétisation = interdit.
2. Ne pas se rassurer avec un fork : la restriction suit les poids, pas le dépôt.
3. Choisir le remplaçant : MuseTalk (MIT) pour petit GPU, LatentSync pour netteté, InfiniteTalk pour longue durée.
4. Si un ancien livrable utilise Wav2Lip, le régénérer avec une brique libre avant diffusion commerciale.
5. Documenter la brique et sa licence dans le dossier projet.

## Paramètres et réglages documentés
- Aucun paramètre ne rend Wav2Lip commercial : ni résolution, ni GAN, ni hébergement local.
- La voie commerciale des auteurs passe par leur API hébergée payante, pas par ce code.

## Pièges fréquents
- Tutoriels qui recommandent Wav2Lip sans mentionner LRS2.
- Croire qu'ajouter un fichier MIT au fork change les droits sur les poids.
- Confondre gratuit à télécharger et libre d'usage commercial.

## Critères qualité avant livraison
- Licence de chaque brique notée avant production, pas après.
- Aucun livrable client ne contient de sortie Wav2Lip.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Skill de garde-fou : elle ne produit aucune vidéo.
- Les alternatives libres demandent plus de VRAM ou donnent une bouche moins nette.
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
README Rudrabha/Wav2Lip et analyses licences lus 2026-12-12.
