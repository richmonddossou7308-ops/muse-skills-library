---
name: hallo2-hallo3-portrait
description: Hallo2 long-duration and Hallo3 diffusion-transformer portrait animation from photo plus audio, MIT code with component license caveats and A100-class testing. Use when premium portrait realism justifies heavy GPU. Not for modest laptops, French-first lip accuracy guarantees, or commercial use without checking InsightFace/CodeFormer terms.
---

# Hallo2/Hallo3 Audio-Driven Portrait (Heavy GPU)

## Quand l'utiliser
Use when : Portrait parlant haut de gamme quand un gros GPU est disponible.
Not for : Portable modeste, promesse de synchro française parfaite, ou commercial sans audit licences.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Code MIT ; composants à vérifier : modèles InsightFace non commerciaux, super-résolution dérivée CodeFormer sous S-Lab License 1.0 (Hallo2).
- Hallo2 testé sur A100 selon README ; pas de chiffre VRAM officiel simple à promettre.
- Hallo original : audio anglais recommandé par la doc (encodeur entraîné anglais) ; prudence pour le français.

## Étapes concrètes
1. Photo carrée frontale, visage occupant une grande part du cadre, rotation faible.
2. Audio clair segmenté ; Hallo2 gère le long par morceaux d'environ 60 s recollés.
3. Régler pose_weight, face_weight, lip_weight sur un extrait avant le rendu complet.
4. Contrôler identité et fond sur les raccords de segments.
5. Exporter 720p après sous-titres et mix.

## Paramètres et réglages documentés
- lip_weight plus haut = bouche plus marquée, au risque d'exagération.
- 40 pas de diffusion typiques : lent, brouillon d'abord.

## Pièges fréquents
- Annoncer une VRAM précise non documentée.
- Ignorer les licences des composants sous prétexte du MIT global.
- Audio français sans test : la bouche peut suivre l'enveloppe sans les bons visèmes.

## Critères qualité avant livraison
- Expression et pose suivent la voix sans saccades.
- Identité stable sur la durée.
- Pas de fondu de fond entre segments.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Très gourmand ; souvent plus simple de louer un GPU ponctuellement avec accord explicite.
- Maintenance et dépendances à charge de l'utilisateur.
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
READMEs fudan-generative-vision hallo2/hallo3 lus 2026-12-12.
