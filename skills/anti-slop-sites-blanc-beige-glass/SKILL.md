---
name: anti-slop-sites-blanc-beige-glass
description: Porte qualité anti-slop pour les sites de [nom] ([boulangerie], concours d'éloquence, Richo, ClientPlus, VendPlus) : blanc et beige clair, glass givré lisible, fluidité mesurée, zéro débordement de texte de 320 à 1440 px, premier écran qui vend, motion interruptible. Orchestre taste-skill, les skills Emil Kowalski et les Web Interface Guidelines de Vercel sans les recopier. Use when building, redesigning or reviewing one of his sites, or when he says a page looks generic, pas fluide, or text overflows.
---

# Anti-slop sites blanc / beige / glass — porte qualité [nom]

Skill originale de synthèse. Elle ne remplace pas les sources, elle les
orchestre et elle impose les critères propres aux sites de [nom].
Principes inspirés de trois dépôts publics sous licence MIT, vérifiés le
15 déc. 2026 : Leonxlnx/taste-skill, emilkowalski/skills et
vercel-labs/web-interface-guidelines. Aucun texte amont n'est recopié ici ;
pour le détail, ouvrir les skills déjà installées citées plus bas.

## Quand l'utiliser

- Création, refonte ou passe d'amélioration d'un site de [nom].
- Revue avant livraison : « ça a l'air générique », « pas fluide »,
  « le texte déborde », « pas au niveau ».
- Pas pour : vidéo, affiche, document scolaire, ou audit formel sans
  modification (dans ce cas, `audit-ai-design-slop`).

## Routage vers les skills installées

- Direction artistique anti-générique, vraie photo, un système, bords
  égaux, contrôle navigateur : `taste-skill` (design-taste-frontend).
  Réserve : ses scripts Node et son hook Stop ne s'exécutent jamais
  aveuglément ; les lire avant, les lancer seulement sur le projet visé.
- Motion juste, easing, durée, origine des popovers : `emil-design-eng`,
  `animate`, `review-animations`, `remove-animations`, `interrupt-ui`.
- Sauts de mise en page et données pires cas : `fix-layout-shift`,
  `break-ui`, `mobile-native`.
- Accessibilité, focus, formulaires, performance : `web-design-guidelines`
  (instantané épinglé, ne pas aller chercher les règles sur le réseau).
- Verre givré : `glassmorphism`. Rejet du générique : `no-ai-design-slop`.

## Critères [nom] non négociables

1. **Blanc et beige clair d'abord.** Fond blanc ou beige très clair,
   glass blanc givré translucide seulement là où il y a quelque chose à
   flouter derrière. Jamais de glass opaque ni de texte illisible sur
   verre. Le sombre, le néon et les dégradés violets par réflexe sont
   du slop, sauf demande explicite du client du site.
2. **Zéro débordement, mesuré.** Aucun texte ne sort de sa carte, de son
   bouton ou de l'écran à 320, 360, 390, 768, 1024 et 1440 px. Tester
   avec les pires données réelles : nom long, prix en F CFA, e-mail
   incassable, description complète jamais tronquée sans moyen de la lire.
3. **Premier écran qui vend.** On comprend quoi, pour qui, à quel prix
   vérifié et quelle action (WhatsApp, inscription, commande) sans
   scroller. Aucun prix, contact, date ou avis inventé : fait non
   vérifié = absent ou signalé, jamais maquillé.
4. **Fluidité prouvée, pas déclarée.** Scroll sans à-coups, animations
   en `transform`/`opacity` seulement, jamais `transition: all`,
   médias lourds en lazy-load (jamais toutes les vidéos qui démarrent),
   images dimensionnées pour éviter tout saut de mise en page.
   Donner des mesures avant/après quand on prétend améliorer.
5. **Motion sobre et interruptible.** Une entrée de hero et un ou deux
   moments par page suffisent pour boutique, traiteur, concours ou
   service. Shaders et WebGL réservés aux pages tech/gaming demandées.
   Toute animation peut être interrompue par un clic ; rien ne bloque
   l'utilisateur. Respecter `prefers-reduced-motion`.
6. **Jamais le grand cercle qui suit le curseur.** Retiré des sites
   [boulangerie] et concours, il ne revient sous aucun prétexte.
7. **Formulaires lisibles.** Texte saisi et texte d'autofill toujours
   visibles (contraste réel, pas seulement au repos), libellés partout,
   erreurs près du champ, bouton d'envoi actif jusqu'au départ de la
   requête, coller jamais bloqué, saisie mobile en 16 px minimum.
8. **Retour partout.** Chaque panneau, fiche, modale et confirmation a
   un chemin de retour évident. Aucune impasse, aucun état vide, erreur
   ou chargement laissé sans design ni prochaine action.
9. **Cibles et focus.** Cibles tactiles d'au moins 44 px sur mobile,
   focus visible au clavier, jamais masqué par un en-tête collant,
   liens de navigation en vrais liens, boutons d'action en vrais boutons.
10. **Parité et verdict téléphone.** Quand le site existe en version
    Muse et version déployée, les deux restent identiques. Le test
    décisif est le téléphone réel de [nom], pas la checklist :
    livrer avec le lien direct et dire ce qui a été mesuré où.

## Signes de slop à retirer d'abord

- Cartes identiques partout, icônes génériques sans libellé, faux
  témoignages, chiffres ronds inventés, texte de remplissage.
- Empilement décoratif : glow + dégradé + glass + bordure + ombre +
  particules qui font tous le même travail.
- Une section qui en annonce une autre à moitié visible sans intention,
  bords gauche/droite inégaux, alignements accidentels.
- Animation sur chaque section, fondu partout, délai sur chaque
  infobulle : retirer avant d'ajouter (`remove-animations`).
- Photo de stock présentée comme le vrai produit, le vrai lieu ou la
  vraie équipe. Vraie photo du client d'abord ; substitut licencié
  seulement signalé comme tel, crédité en pied de page.

## Méthode

1. Lire le brief, les faits vérifiés du projet et le design existant.
   Une thèse visuelle par page, une action principale par écran.
2. Construire ou corriger la plus petite surface qui règle le problème.
3. Rendre aux largeurs listées ci-dessus, inspecter le rendu réel,
   pas seulement le code. Chercher débordement, saut, flou, contraste.
4. Passer la porte : critères 1 à 10, un par un, avec preuve
   (capture, mesure ou ligne de code) pour chaque échec corrigé.
5. Rapporter honnêtement : ce qui est vérifié, ce qui attend le verdict
   téléphone, ce qui reste en réserve. Jamais « vérifié » sans mesure.

## Réserves sécurité

- Ne jamais installer via `npx` ou un script d'installation amont sans
  lecture préalable et accord ; aucun compte, aucun paiement.
- Ne jamais installer `0xwilliamortiz/design-taste` ni lancer un
  `npx ui-taste` non approuvé (réserves déjà connues de la bibliothèque).
- Les scripts de `taste-skill` lancent un navigateur local et peuvent
  aller chercher polices, icônes ou photos sur le réseau : les traiter
  comme du code tiers, les inspecter, et ne les exécuter que sur le
  projet concerné, jamais en hook global silencieux.
