---
name: liveportrait-driving-video
description: LivePortrait transfers expression, head pose and eye motion from a driving video onto a portrait, MIT code with non-commercial InsightFace models. Use when a real performance should drive a fictional or consented presenter face. Not for audio-only lip-sync or commercial use without replacing InsightFace detection.
---

# LivePortrait Driving-Video Animation

## Quand l'utiliser
Use when : Transférer une vraie performance filmée sur un portrait présentateur.
Not for : Lip-sync depuis le seul audio, ou commercial sans traiter la licence InsightFace.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Code MIT ; modèles InsightFace groupés réservés à la recherche non commerciale : les remplacer pour du commercial.
- Une vidéo de conduite : visage frontal, expression neutre au départ, cadrage tête.
- GPU recommandé ; Apple Silicon possible mais beaucoup plus lent selon les retours publics.

## Étapes concrètes
1. Filmer ou choisir la performance : regard caméra, gestes sobres, lumière régulière.
2. Préparer le portrait source net, même angle approximatif que la conduite.
3. Lancer l'inférence, contrôler le raccord cou/épaules (module de stitching).
4. Régler retargeting yeux/lèvres si le regard dérive.
5. Monter avec la voix correspondante et les sous-titres, exporter 720p.

## Paramètres et réglages documentés
- Entrée visage 256x256 en interne ; source plus grande ne crée pas de détail bouche.
- Première frame neutre et frontale : condition de stabilité documentée par les retours d'usage.

## Pièges fréquents
- Conduite de profil extrême : déformations.
- Oublier que la performance d'origine reste reconnaissable : droits du performeur.
- Présenter comme lip-sync audio : il faut une vidéo, pas un wav.

## Critères qualité avant livraison
- Pas de couture visible au cou.
- Yeux vivants, clignements transférés.
- Identité du portrait préservée.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Ne crée pas la voix ni le texte : brique d'animation seulement.
- Licence des détecteurs à traiter avant tout client.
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
README KlingAIResearch/LivePortrait et licence lus 2026-12-12.
