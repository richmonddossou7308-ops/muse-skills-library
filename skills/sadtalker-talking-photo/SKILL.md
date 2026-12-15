---
name: sadtalker-talking-photo
description: SadTalker animates one portrait photo with audio: 256 or 512 face model, still mode, optional GFPGAN enhancer, Apache-2.0. Use when making a presenter from a single consented photo on modest hardware. Not for half-body gestures or state-of-the-art diffusion realism.
---

# SadTalker Talking Photo (Apache-2.0, Low VRAM)

## Quand l'utiliser
Use when : Faire parler une seule photo, tête et expressions, sur matériel modeste.
Not for : Gestuelle bras/mains, longs plans réalistes type diffusion, ou visage sans consentement.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Licence Apache-2.0, restriction non commerciale retirée selon le README ; vérifier les composants tiers listés.
- Modèle visage 256 (rapide, peu de VRAM) ou 512 bêta ; enhancer GFPGAN optionnel et coûteux en temps.
- CPU possible mais très lent ; GPU même modeste fortement recommandé.

## Étapes concrètes
1. Photo frontale nette, visage dégagé, fond simple, consentement si personne réelle.
2. Audio propre segmenté ; tester 10 s en 256 avant tout rendu long.
3. Mode still pour un cadrage corps entier plus stable, preprocess full pour garder l'image entière.
4. Passer en 512 + enhancer gfpgan seulement pour le rendu final validé.
5. Assembler les segments, ajouter fond/scène et sous-titres dans l'éditeur, exporter 720p.

## Paramètres et réglages documentés
- --size 256 par défaut, 512 pour le modèle haute résolution bêta.
- --still stabilise la tête ; sans, plus de mouvement mais plus de dérive.
- --enhancer gfpgan améliore le visage mais domine le temps de rendu.

## Pièges fréquents
- Photo floue ou visage petit dans le cadre : bouche molle.
- Long audio d'un bloc : mémoire et dérive ; segmenter.
- Enhancer sur tout un brouillon : des heures pour rien.

## Critères qualité avant livraison
- Clignements et expressions présents, pas de tête figée.
- Pas de déformation mâchoire/cou en mode full.
- Bouche suit les syllabes sans retard visible.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Projet peu maintenu depuis 2024 : prévoir des frottements de dépendances.
- Réalisme inférieur à Hallo/InfiniteTalk, surtout les dents.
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
README OpenTalker/SadTalker lu 2026-12-12.
