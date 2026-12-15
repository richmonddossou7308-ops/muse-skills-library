---
name: echomimic-halfbody-presenter
description: EchoMimic V2/V3 audio-driven half-body animation with hands and gestures, Apache-2.0, V3 Flash around 12 GB VRAM. Use when a presenter needs torso, arms and hand movement, not just a talking head. Not for small GPUs or fully automatic gestures without pose guidance in V2.
---

# EchoMimic Half-Body Presenter (Apache-2.0)

## Quand l'utiliser
Use when : Un présentateur mi-corps avec mains et gestuelle, pas seulement une tête.
Not for : Petit GPU, ou gestuelle 100 % automatique sans guidage sur V2.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Apache-2.0 code et poids V2 ; vérifier la carte du checkpoint exact utilisé.
- V2 testée sur V100 16 GB / RTX 4090D 24 GB / A100 80 GB selon README ; V3 Flash annoncée 12 GB, 8 pas, jusqu'à 768x768.
- V2 demande une séquence de poses de mains prédéfinie : ce n'est pas de la gestuelle libre.

## Étapes concrètes
1. Photo mi-corps nette, mains visibles et séparées du torse si possible.
2. Audio propre segmenté en plans courts.
3. Préparer ou choisir la piste de poses de mains (V2) alignée sur les accents du script.
4. Tester un segment, vérifier mains et doigts avant le lot.
5. Composer fond et sous-titres, exporter 720p.

## Paramètres et réglages documentés
- Résolution cible 768x768 sur V3 Flash ; ne pas forcer au-delà sans VRAM.
- Plans courts : la mémoire grimpe avec la durée, surtout V2.

## Pièges fréquents
- Mains qui fusionnent ou doigts surnuméraires : raccourcir le plan ou recadrer plus serré.
- Promettre des gestes générés par le seul audio en V2 : faux, poses requises.
- Longue vidéo d'un bloc sur 16-24 GB : OOM rapporté par les utilisateurs.

## Critères qualité avant livraison
- Mains lisibles, pas de fusion avec le visage.
- Gestes synchrones des accents, pas en retard.
- Bouche et expression cohérentes avec la voix.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Rendu diffusion lent ; prévoir des brouillons basse résolution.
- Qualité mains variable selon la photo source.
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
READMEs antgroup/echomimic_v2 et echomimic_v3 lus 2026-12-12.
