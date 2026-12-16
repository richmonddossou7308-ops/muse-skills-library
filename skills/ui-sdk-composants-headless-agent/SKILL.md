---
name: ui-sdk-composants-headless-agent
description: Évaluer et utiliser prudemment UI SDK de Vercel Labs (vercel-labs/ui, comportements headless et composants non stylés pour agents) sur les sites et apps de [nom], sans confondre comportement accessible et design fini. Use when a guide, reel or resource promises beautiful Claude apps via UI SDK lines in CLAUDE.md, or when choosing between UI SDK, shadcn/ui, Radix and Base UI. Not for copying a third-party design, installing a gated prompt pack, or replacing the anti-slop quality gate.
---

# UI SDK headless pour agents — usage prudent chez [nom]

Skill originale de synthèse, vérifiée le 15 déc. 2026 sur la page
CodeLynx « look » et les sources publiques du projet. Aucun texte amont
n'est recopié ; les lignes CLAUDE.md de la ressource, derrière
« Recevoir gratuitement », n'ont pas été récupérées et ne doivent pas
être inventées.

## Ce que c'est réellement

- UI SDK (`vercel-labs/ui`, par shadcn et Shu Ding chez Vercel Labs)
  est une bibliothèque TypeScript de **comportements** d'interface :
  focus itinérant, typeahead, popups, sélection, drag-and-drop,
  virtualisation, attributs ARIA. Licence Apache-2.0.
- Elle fournit aussi des composants de départ **non stylés**
  (55 annoncés côté React : menu, dialogue, select, calendrier,
  OTP, color picker, arbre…). Non stylé veut dire : le look vient
  entièrement des tokens et du CSS du projet, pas du SDK.
- Adaptateurs React (React 19+ requis), Vue, Svelte, Solid et Web
  Components sur un même noyau. **Bêta publique** : versions
  `0.1.0-beta.x`, API et comportements peuvent changer avant la
  version stable ; épingler la version exacte dans le projet.
- Un pont agent permet à un agent de lire l'état des composants et
  d'agir dessus. C'est une surface d'accès : ne jamais y exposer
  champs sensibles, données clients ou actions destructrices sans
  contrôle serveur et confirmation humaine.

## Le piège des ressources « look »

- « Tes apps enfin belles » est un titre de reel, pas un résultat :
  interdire à l'agent de recoder ses menus améliore la cohérence et
  l'accessibilité clavier, mais une app peut rester générique,
  débordante et lente avec de bons composants.
- Une ressource gratuite derrière email qui renvoie vers Claude Code
  suppose un abonnement Claude payant ; Claude Desktop « install
  as app » est une bêta Mac/Windows. Rien de tout cela n'est requis
  pour appliquer le principe ici.
- Ne jamais coller des lignes CLAUDE.md tierces non lues : une
  consigne permanente peut imposer un CDN, un registre de composants
  ou des scripts. Lire, adapter, garder court.

## Décision pour les sites de [nom]

1. Sites existants ([boulangerie], concours, VendPlus, ClientPlus,
   Richo) : ne pas migrer vers une bêta pour un effet de mode.
   shadcn/ui, Radix ou Base UI stables couvrent menus, dialogues et
   selects ; la skill `shadcn` est déjà installée.
2. Nouveau projet React 19 ou composant absent des bibliothèques
   stables (color picker, arbre, OTP, calendrier à plages) :
   UI SDK devient candidat, version épinglée, un composant à la
   fois, repli si l'API casse.
3. Le design reste gouverné par
   `anti-slop-sites-blanc-beige-glass` : blanc/beige, glass lisible,
   zéro dégradé violet par défaut, zéro débordement 320–1440 px,
   fluidité mesurée, lazy-load, anti-CLS, motion interruptible,
   cibles 44 px, formulaires lisibles, retour partout, jamais le
   grand cercle curseur. GSAP/Lenis/React Bits selon le verdict
   motion : un seul effet signature, budget poids mesuré.
4. Registres de composants tiers construits sur UI SDK : même
   prudence que React Bits, audit unitaire du code copié, licence,
   poids et `prefers-reduced-motion` avant acceptation ; aucun
   `npx` aveugle qui écrit dans le projet.

## Vérification avant livraison

- Clavier seul : Tab, flèches, Échap, Entrée, focus visible et
  retour du focus après fermeture.
- Lecteur d'écran : noms, états et erreurs annoncés, pas seulement
  présents dans le DOM.
- Mobile bas de gamme : poids JS ajouté mesuré, pas de CLS à
  l'ouverture des popups, bottom-sheets et zones à scroll interne
  testées au tactile.
- Pont agent désactivé ou borné en production commerciale tant que
  son périmètre n'est pas audité ; l'autorisation reste côté
  serveur, jamais dans l'état d'un composant.
- Verdict final sur vrai téléphone, comme pour tout site [nom].
