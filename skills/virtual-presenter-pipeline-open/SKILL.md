---
name: virtual-presenter-pipeline-open
description: End-to-end open pipeline replacing HeyGen/Synthesia: script to voice to animated presenter to scene, subtitles and 720p export without watermark. Use when building a presenter video from a script with free/open tools. Not for paid SaaS avatar libraries or impersonating a real person without consent.
---

# Virtual Presenter Pipeline (Open, Watermark-Free)

## Quand l'utiliser
Use when : Un présentateur virtuel complet sans abonnement ni filigrane, de l'écriture à l'export 720p.
Not for : Un service cloud clé en main, un avatar stock propriétaire, ou l'usurpation d'identité d'un tiers.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- Consentement écrit de la personne dont on utilise visage et voix ; sinon personnage fictif original.
- GPU selon la brique d'animation choisie (voir skills MuseTalk, SadTalker, InfiniteTalk) ; CPU seul = très lent.
- ffmpeg pour l'assemblage, les sous-titres et le contrôle final ; aucun compte ni clé API requis pour la voie locale.

## Étapes concrètes
1. Verrouiller le brief : audience, langue, durée cible, format 720x1280 ou 1280x720, ton.
2. Écrire le script en phrases courtes prononçables, une idée par phrase, chiffres écrits en toutes lettres.
3. Générer la voix (CosyVoice, OpenVoice, Kokoro déjà présent) et écouter en entier avant toute animation.
4. Choisir l'animation selon le matériel : photo seule = SadTalker/EchoMimic ; vidéo existante = MuseTalk/LatentSync ; longue durée = InfiniteTalk.
5. Composer la scène : fond propre, présentateur décalé si des visuels doivent apparaître, zones sûres pour les sous-titres.
6. Ajouter sous-titres synchronisés mot à mot ou par groupe de souffle, jamais couvrant la bouche.
7. Mixer : voix devant, musique basse et duckée, aucun effet de transition agressif.
8. Exporter 720p, vérifier durée, résolution, poids, absence de filigrane et synchro bouche sur trois passages.

## Paramètres et réglages documentés
- 720p toujours (règle utilisateur) ; ne pas upscaler un visage 256px en prétendant du HD.
- Segments de voix de 5 à 15 s pour les modèles d'animation sensibles à la dérive.
- Niveau voix homogène d'un segment à l'autre ; mesurer avant assemblage.

## Pièges fréquents
- Animer avant de valider la voix : on refait tout si la voix change.
- Photo de profil, lunettes de soleil, bouche cachée : échec des détecteurs de visage.
- Fond chargé derrière la tête : artefacts de détourage et de stitching.
- Présenter un gratuit filigrané (HeyGen Free : 3 vidéos/mois, 1 min, filigrane) comme solution finale.

## Critères qualité avant livraison
- Bouche fermée pendant les silences, ouverte seulement sur la parole.
- Regard caméra stable, pas de dérive d'identité entre segments.
- Sous-titres lisibles en muet, aucun texte coupé aux bords.
- Aucun filigrane, aucune marque d'outil à l'écran.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Pas de bibliothèque d'avatars stock ni de templates propriétaires : tout le décor est à construire.
- Qualité gestuelle inférieure aux SaaS payants sur les longs plans ; préférer plans courts et inserts.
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
Docs publiques HeyGen pricing (free filigrané) et READMEs des briques citées, lues 2026-12-12.
