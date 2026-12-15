---
name: motion-programmatique-vs-ia-pub
description: "Use when: arbitrer pour une pub 720×1280 entre motion design programmatique local (Remotion/HyperFrames/ffmpeg/Blender déjà installés) et génération vidéo IA hébergée, avec temps de rendu mesurés, licences et règles texte/prix exacts. Not for: personnage réaliste parlant, scène filmée, ou direction créative pure (ultramotion)."
---

# Motion programmatique vs IA — arbitrage pub (outils installés, §8 registre)

## Choisir le motion par code quand

- Contenu graphique : produit détouré (rembg), prix FCFA exacts, logo, CTA
  WhatsApp, sous-titres mot à mot synchronisés à la voix. Texte net et exact,
  aucun filigrane, retouche frame-parfaite, zéro crédit.
- L'IA hébergée déforme texte/prix/étiquettes et coûte des crédits ; elle
  gagne pour personnage réaliste, mouvement filmé, décor photoréaliste.
- Hybride fréquent : clip IA court (Flow/Vids/LoreMotion/Movoa sans
  filigrane) + habillage motion code + fluidification RIFE ncnn CPU x2.

## Recettes et temps mesurés (720×1280)

| Outil | Commande / preuve | Temps | Licence |
|---|---|---|---|
| Remotion 4.0.549 | `cd ~/workspace/tools/design-motion/js && npx remotion render src/index.jsx GlassTitle out.mp4 --codec=h264 --crf=20 --concurrency=2`, preuve `proofs-js/remotion-glass-720x1280.mp4` | ~85 s / 3 s à chaud, pub 30 s ≈ 14 min | gratuit individuel/≤3 employés, sinon payant |
| HyperFrames 0.10.39 | env dans `design-motion/js/README.md`, preuve `proofs-js/hyperframes-720x1280.mp4` | 1 min 39 / 2 s | Apache-2.0, sans compte |
| Playwright + GSAP | `design-motion/anim3d/playwright`, capture frames → ffmpeg | ~1,6 s/frame (blur logiciel) | Apache-2.0 |
| Blender Cycles CPU | texte/fond 3D, 8–32 échantillons + denoise | 1–3 min/frame 720p | GPL ; Eevee impossible ici |
| ffmpeg + sharp/resvg/magick | zoompan, xfade, overlay, drawtext | quasi temps réel | LGPL/GPL selon build |

## Chaîne pub type

rembg produit réel → Remotion/HyperFrames (titres ressort, glassmorphism
blanc si demandé, prix, CTA) → voix féminine naturelle synchronisée aux
apparitions, jamais découpée mot à mot → ffmpeg loudnorm, H.264 CRF 20,
720×1280, aucun texte débordant, vérification sur téléphone.

## Grille de décision rapide

- Prix, téléphone, logo, étiquette à lire : motion code, jamais IA seule.
- Produit réel à montrer fidèlement : photo détourée animée en code.
- Personnage, foule, lieu filmé : IA hébergée ou vraie vidéo, habillage code.
- Délai très court et contenu graphique : ffmpeg/Remotion, rendu prévisible.
- Budget crédits nul : motion code + clips gratuits sans filigrane enchaînés.
- Retouches fréquentes (prix, promo) : code, re-rendu sans régénération IA.

## Contrôle qualité livrable

1. Aucun texte ne déborde, aucun élément ne couvre l'écriture.
2. Prix FCFA et WhatsApp relus caractère par caractère contre la source.
3. Voix synchronisée aux apparitions, niveau loudnorm, aucun bégaiement.
4. 720×1280, aucun filigrane, poids de fichier raisonnable pour WhatsApp.
5. Visionnage sur téléphone avant envoi, début et fin inclus.
6. Fluidification éventuelle du fond IA en RIFE ncnn CPU avant habillage.

## Limites à annoncer honnêtement

- Le motion code ne crée ni acteur ni scène réaliste.
- Blender Cycles local est lent : fonds et texte 3D courts seulement.
- Remotion devient payant en entreprise de 4 employés et plus.
- HyperFrames local est lent : réserver aux compositions courtes soignées.

## Checklist avant livraison

- Source, fps d'entrée et fps de sortie notés dans le rapport de rendu.
- Coupes de plan traitées séparément, aucune interpolation à travers un cut.
- Trois frames interpolées inspectées en zoom, artefacts décrits honnêtement.
- Durée finale vérifiée par ffprobe, audio présent et synchronisé.
- Résolution 720p maximum, aucun filigrane, aucun texte déformé ou débordant.
- Temps de rendu et méthode annoncés sans extrapolation présentée comme mesure.
- Fichier final relu sur téléphone ou à défaut frames début/milieu/fin vérifiées.
- Prix, noms et numéros relus contre la source utilisateur, jamais inventés.
- Si la qualité est insuffisante, le dire et proposer la voie supérieure locale.
- Conserver la source intacte ; ne jamais écraser l'original par le rendu.
- Nommer le fichier avec méthode et fps pour retrouver la recette plus tard.
- Archiver la commande exacte utilisée dans le dossier du projet concerné.
