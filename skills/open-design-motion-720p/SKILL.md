---
name: open-design-motion-720p
description: >-
  Use when evaluating or producing motion design with OpenDesign/OpenMotion,
  HTML/CSS/GSAP and HyperFrames, especially vertical 720x1280 or landscape
  1280x720 MP4 without watermark. Route between the desktop app, a local
  coding agent, BYOK, and the already-installed local HyperFrames/Remotion
  pipeline. Do not use for photorealistic image-to-video generation, native
  lip-sync, or paid hosted models without explicit budget approval.
---

# OpenDesign / OpenMotion motion design 720p

## Vérité de routage

OpenDesign est l'espace de design local-first ; OpenMotion est le produit
vidéo associé. Leur moteur motion utile ici est le même principe : un agent
écrit une composition HTML/CSS/GSAP éditable, HyperFrames la rend image par
image dans Chromium, FFmpeg encode le MP4. Le code source reste le livrable
maître : si le rendu échoue, on corrige la composition, on ne repart pas de
zéro.

Ce n'est pas un modèle vidéo gratuit intégré. Trois moteurs possibles :

1. **Agent local déjà connecté** (Claude Code, Codex, Cursor, etc.) : aucun
   compte OpenDesign requis, mais l'abonnement ou l'usage de l'agent s'applique.
2. **BYOK** : clé du fournisseur choisie par l'utilisateur, facturée par ce
   fournisseur. Ne jamais demander la clé dans le chat ; elle se saisit dans
   l'interface ou un coffre sécurisé.
3. **Cloud hébergé** : compte et crédits du service. Ne jamais activer ni payer
   sans accord explicite nommant le plan et le budget.

Sur cette machine Linux, il n'y a pas d'artefact desktop officiel précompilé :
la voie locale prouvée est HyperFrames 0.10.39 + GSAP 3.15.1 + FFmpeg déjà
installés, rendu 720x1280 sans compte et sans filigrane. Remotion 4.0.549
reste l'alternative React quand la composition est déjà en composants.

## Contrat de sortie par défaut

- Vertical social : **720x1280**, 30 fps, H.264, durée exacte demandée.
- Paysage : **1280x720**, 30 fps. Jamais de 1080p par défaut.
- Aucun filigrane, aucun logo d'outil, aucun crédit imposé dans l'image.
- Texte français contenu dans la zone sûre, jamais débordant, lisible en
  lecture muette sur téléphone.
- Voix : piste séparée synchronisée aux apparitions ; ne jamais découper une
  voix mot à mot pour forcer la synchronisation.
- Un son discret pour chaque action visible quand le brief l'exige, sans
  whoosh excessif ; niveau final mesuré, pas deviné.
- Livrer le MP4 **et** la source éditable (HTML/CSS/JS + assets + paramètres).

## Méthode de production

1. **Brief verrouillé** : produit, prix exacts, langue, durée, format, voix,
   appel à l'action. Ne jamais inventer prix, contact, date ou promesse.
2. **Storyboard temporel** : une idée par scène, temps d'entrée/sortie en
   secondes, texte exact à l'écran, asset réel utilisé. Les produits et lieux
   réels viennent de photos réelles, jamais d'une invention présentée comme
   réelle.
3. **Composition déterministe** : timeline GSAP en pause, cherchable image par
   image ; aucun `Date.now()`, aucun hasard non seedé, aucun timer réseau,
   aucune boucle infinie dans le rendu. Tout ce qui est visible est fonction
   du temps de la timeline.
4. **Templates** : partir d'un template seulement si sa licence et ses assets
   sont compatibles avec l'usage ; remplacer marque, textes, prix et médias,
   conserver le rythme seulement s'il sert le brief. Un template « référence
   seulement » se reconstruit, il ne se revend pas tel quel.
5. **Aperçu avant rendu** : captures au début, au milieu et à la fin de
   chaque scène ; vérifier débordement, contraste, visages, mains, logos et
   lisibilité mobile avant l'encodage complet.
6. **Rendu court d'abord** : valider 2 à 5 secondes, mesurer le temps par
   frame, puis lancer la durée complète. HyperFrames local est lent
   (environ 1,4 s/frame mesuré) : compositions courtes et scènes sobres.
7. **Contrôle final mesuré** : `ffprobe` pour codec, largeur, hauteur, fps,
   durée et taille ; extraction de frames aux quatre coins pour prouver
   l'absence de filigrane ; écoute/analyse du niveau audio ; lien direct
   téléchargeable quand l'aperçu du chat peut échouer.

## Choix de l'outil

| Besoin | Voie |
| --- | --- |
| Motion design typographique, produit, prix, glassmorphism | HyperFrames local |
| Composition déjà en React, variantes programmatiques | Remotion local |
| Espace visuel collaboratif, templates OpenMotion | Desktop macOS/Windows |
| Sujet photoréaliste qui bouge, personnage, lieu réel | Image-to-video 5 s, pas HyperFrames |
| Bouche synchronisée à une voix | Outil lip-sync dédié, jamais promis par GSAP |

## Garde-fous

- Aucun script d'installation distant exécuté aveuglément ; lire, épingler
  la version, vérifier la licence, tester sur un projet jetable.
- Aucun compte, aucune clé, aucun paiement créés sans accord explicite.
- Les modèles média hébergés (image, vidéo, voix, musique) restent facturés
  par leurs fournisseurs même si l'application est open source.
- Signaler honnêtement ce qui est prouvé : aperçu, rendu partiel, MP4 final
  mesuré et validation visuelle de l'utilisateur sont quatre états distincts.
