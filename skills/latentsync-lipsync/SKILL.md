---
name: latentsync-lipsync
description: LatentSync audio-conditioned latent diffusion lip-sync: 1.5 needs 8 GB VRAM, 1.6 at 512px needs 18 GB, Apache-2.0 code with OpenRAIL++ weights. Use when mouth sharpness matters more than speed on an existing video. Not for low-VRAM laptops or unrestricted commercial use of the weights.
---

# LatentSync Lip-Sync (ByteDance, Diffusion)

## Quand l'utiliser
Use when : Bouche plus nette que MuseTalk sur vidéo existante, si le GPU suit.
Not for : Petit GPU, temps réel, ou usage commercial sans lire la licence des poids.

## Contexte utilisateur
Utilisateur au Bénin, travail en français, export 720p, aucun filigrane accepté,
gratuit/open source préféré. Tout service payant, compte, crédit ou GPU doit
être signalé avant usage, jamais engagé sans accord explicite.

## Prérequis réels
- LatentSync 1.5 : 8 GB VRAM minimum ; 1.6 (512x512) : 18 GB minimum, chiffres README ByteDance.
- Code Apache-2.0 ; poids 1.6 étiquetés OpenRAIL++ avec restrictions d'usage : lire avant client.
- Détecteur de visage InsightFace dans la chaîne : vérifier ses conditions pour le commercial.

## Étapes concrètes
1. Choisir 1.5 sur GPU 8-12 GB, 1.6 seulement à partir de 18 GB.
2. Nettoyer l'audio cible ; segmenter par réplique.
3. Régler les pas de diffusion dans la plage documentée (plus de pas = plus propre, plus lent).
4. Guidance modérée : trop haute = lèvres serrées mais jitter ; tester sur 5 s.
5. Contrôler dents et lèvres en zoom avant de lancer la vidéo entière.

## Paramètres et réglages documentés
- 1.6 entraînée en 512x512 pour réduire le flou dents/lèvres de la 1.5.
- Pas de chiffre de vitesse officiel : mesurer sur sa machine, ne pas annoncer de délai sans test.

## Pièges fréquents
- Lancer la 1.6 sur 12 GB : OOM ou swap interminable.
- Confondre licence du code et licence des poids.
- Longs plans sans segmentation : dérive temporelle.

## Critères qualité avant livraison
- Dents stables, pas de double contour de lèvres.
- Cohérence temporelle sans papillotement.
- Silences bouche fermée.
- Durée, résolution 720p et poids du fichier mesurés et annoncés.
- Écoute complète au casque et visionnage en muet avec sous-titres.
- Aucun filigrane, aucun logo d'outil, aucun texte coupé.

## Limites honnêtes
- Lent : diffusion itérative, pas de temps réel.
- Zone visage plafonnée à 512px même en 1.6.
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
README bytedance/LatentSync lu 2026-12-12.
