---
name: routeur-animations-wow-web-budgets
description: "Use when: [nom] demande des animations waouh, 3D ou effets incroyables pour un site/app et il faut choisir le bon effet (magnetic, tilt 3D, parallax, mesh gradient, aurora, marquee, spotlight, border-beam, bento animé, kinetic, scroll) avec budget performance mobile. Not for: implémenter GSAP/Three.js en détail (skills gsap-*/threejs-*), ou vidéo motion design."
---

# Routeur animations waouh web — le bon effet, au bon budget

## Principe
Un effet signature par page, pas dix. Le waouh vient de la précision (timing, easing, retenue), pas de l'accumulation. Toute animation se justifie : guider l'œil, confirmer une action, ou incarner la marque. Sinon elle coûte de la fluidité.

## Catalogue par effet et coût mobile
Coût faible (CSS transform/opacity, sûr Android bas de gamme) :
- **Reveal au scroll** (IntersectionObserver, translateY+opacity, stagger 60-90ms) — base de tout.
- **Marquee** logos/avis, pause au survol/tactile, vitesse lente.
- **Mesh gradient / aurora CSS** : blobs flous animés lentement en transform, jamais en background-position plein écran.
- **Border-beam / spotlight card** : halo qui suit le pointeur via variables CSS, désactivé au tactile.
- **Bento animé** : cellules qui se révèlent en cascade, micro-vidéo ou compteur dans une cellule.
- **Compteurs animés** sur chiffres réels uniquement, jamais inventés.
- **Thème animé** : transition de variables CSS 300-500ms, respect reduced-motion.

Coût moyen (JS léger, mesurer) :
- **Bouton magnétique** : attraction 6-10px max vers le curseur, ressort doux, desktop seulement ; au tactile, bouton normal. Jamais sur CTA WhatsApp/achat au point de le déplacer hors du doigt.
- **Carte tilt 3D** : rotation ≤8°, reflet spéculaire léger, perspective 900px ; désactiver si gyroscope absent ou reduced-motion.
- **Parallax** : couches en transform, facteur ≤0.15, jamais sur le texte de prix.
- **Kinetic typography** : titre découpé en mots/lignes, montée masquée, une fois, pas en boucle.
- **Page/View Transitions** : fondu + élément partagé, fallback instantané.

Coût élevé (réserver hero/vitrine, fallback obligatoire) :
- **3D WebGL/Three.js** : scène légère, poster 2D d'abord, chargement différé, pause hors écran, DPR plafonné à 1.5 mobile.
- **Shader plein écran / particules GPU** : résolution réduite, arrêt si fps < seuil mesuré.
- **Réfraction verre réelle** : voir refraction-verre-cross-browser-webgl.

## Budgets [nom]
- JS motion : ≤55 Ko gzip page de vente, ≤70 Ko page vitrine.
- 60fps visé, mesuré sur téléphone réel bas de gamme ; si ça rame, on réduit l'effet, pas le contenu.
- `prefers-reduced-motion` : état final immédiat, contenu complet.
- Sans JS ou JS lent : page lisible et vendable quand même.
- CTA WhatsApp/achat/inscription : jamais retardé, jamais morphé, toujours visible et tappable ≥44px.
- Zéro débordement 320-1440px ; pas de grand cercle curseur ; pas de dégradé violet par défaut.
- Light web 3D n'est pas Blender : ne jamais le présenter comme tel.

## Routage rapide
Vente → reveal + marquee + compteur réel. Vitrine marque → aurora/mesh + kinetic + tilt. Produit premium → 3D légère ou crystal décoratif. App/dashboard → transitions + thème animé + spotlight. Concours/éducation → clay + reveal + confettis ponctuels à la réussite.

## Easing et timings de référence
- Entrée d'élément : 450-650ms, cubic-bezier(.22,1,.36,1), distance 16-24px.
- Micro-interaction bouton : 160-220ms, retour élastique léger seulement hors CTA critique.
- Stagger cartes : 60-90ms, plafond 8 éléments puis groupe suivant au scroll.
- Hero : une chorégraphie de 900ms maximum, contenu lisible avant la fin.
- Boucles ambiantes : ≥12s, amplitude faible, pause hors écran.
- Sorties : 200-300ms, plus rapides que les entrées.

## Anti-patterns waouh ratés
- Tout bouge en permanence : l'œil ne sait plus où acheter.
- Parallax sur chaque section : nausée et jank mobile.
- Texte qui se décode lettre à lettre sur un prix ou un numéro.
- Curseur custom géant, traînées de particules au doigt.
- Préchargeur long qui cache le premier écran vendeur.
- 3D qui tourne sans rapport avec le produit vendu.

## Vérification
1. Captures avant/pendant/après, premier écran utile sans attendre l'animation.
2. Fps scroll mesuré téléphone réel, effet signature actif.
3. Reduced-motion : tout visible immédiatement.
4. Sans JS : contenu complet, liens fonctionnels.
5. Poids JS motion mesuré gzip contre budget.
