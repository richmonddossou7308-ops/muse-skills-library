---
name: musetalk-lipsync
description: MuseTalk real-time lip synchronization of an existing photo or video to new audio, MIT code, about 4 GB VRAM in fp16. Use when re-syncing a presenter's mouth to a French voiceover on modest GPU. Not for generating head/body motion from a still photo or commercial use without checking bundled dependency licenses.
---

# MuseTalk Lip-Sync (MIT, Low VRAM)

## Quand l'utiliser
Use when : Resynchroniser une bouche existante sur une nouvelle voix, vite et sur petit GPU.
Not for : Créer les mouvements de tête/corps depuis une photo fixe, ou un avatar complet.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- GPU NVIDIA ; minimum documenté 4 GB VRAM en fp16 (RTX 3050 Ti testée par l'équipe, environ 5 min pour 8 s à ce niveau).
- Temps réel 30 fps+ seulement sur V100 : ne pas promettre le temps réel sur portable.
- Licence code MIT ; vérifier les licences des dépendances groupées (VAE, Whisper, détecteurs) avant usage commercial.

## Étapes concrètes
1. Préparer une vidéo source nette, visage bien visible, idéalement 25 fps comme l'entraînement.
2. Préparer l'audio cible propre, sans musique, niveau homogène.
3. Lancer l'inférence MuseTalk 1.5 sur des segments courts et contrôler le premier segment avant le lot.
4. Vérifier bouche fermée sur les silences ; si elle bouge sans parole, raccourcir et nettoyer l'audio.
5. Recomposer dans le cadre 720p d'origine, sans upscaler agressivement la zone visage 256x256.

## Paramètres et réglages documentés
- Zone visage de travail 256x256 : la netteté bouche plafonne, prévoir le cadrage en conséquence.
- fp16 pour tenir sur 4 GB, au prix de la vitesse.
- Audio sans réverbération : la synchro suit l'enveloppe vocale.

## Pièges fréquents
- Photo fixe : seule la bouche bouge, le reste reste figé, effet marionnette.
- Promettre 30 fps sur un GPU portable : faux, c'est le chiffre V100.
- Visage de profil ou partiellement caché : détection instable.

## Critères qualité avant livraison
- Fermetures de bouche nettes sur p/b/m.
- Pas de scintillement des dents ni de contour de mâchoire.
- Identité et fond inchangés hors zone bouche.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Synchro labiale parfois moins précise que les modèles de diffusion lourds.
- Ne génère ni gestuelle ni expressions nouvelles.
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
README TMElyralab/MuseTalk et comparatifs licences lus 2026-12-12.
