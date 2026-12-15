---
name: builder-brand-kit-applied
description: "Use when: defining or applying a Brand Kit (colors, fonts, logo, tone of voice, imagery rules) inside an AI app builder such as Biela/Lovable/Bolt so every generated page, screen and asset stays on-brand. Not for: designing a logo from scratch (brand-identity), generating a brand-board image (brandkit), or Anthropic brand styling (brand-guidelines)."
---

# Brand Kit appliqué dans un builder d'apps IA

Un Brand Kit de builder n'est pas une planche d'identité : c'est un contrat
machine-lisible que l'agent relit à chaque génération. S'il est vague
(« couleurs chaudes, style moderne »), chaque écran dérive. S'il est chiffré
(hex, tailles, interdits), les générations successives restent cohérentes,
y compris les prompts de suivi rédigés des semaines plus tard.

## Les 7 blocs à remplir avant la première génération
1. **Couleurs** : primaire, secondaire, accent, fond, surface, texte,
   texte atténué, succès, alerte, erreur — en hexadécimal, avec le rôle de
   chacune (« accent = boutons d'action uniquement »).
2. **Typographie** : police titres, police texte, échelle (h1/h2/corps/
   petit), graisses autorisées. Préférer des polices libres (Inter,
   Montserrat, Poppins — SIL OFL) disponibles partout sans licence.
3. **Logo** : fichier source, variantes (couleur, blanc, icône seule),
   zone de protection, taille minimale, fonds interdits. Ne jamais laisser
   le builder redessiner le logo : il doit placer le fichier fourni.
4. **Formes** : rayons de bordure, ombres, bordures, densité d'espacement.
   Ex. « cartes rayon 16 px, ombre douce, glassmorphism blanc dépoli
   uniquement sur les panneaux posés sur photo ».
5. **Ton** : tutoiement ou vouvoiement, longueur des phrases, vocabulaire
   métier, mots interdits, langue (français par défaut au Bénin, avec les
   termes locaux exacts du client).
6. **Imagerie** : photos réelles du client d'abord ; style des images
   générées (lumière, cadrage), interdits (mains déformées, texte dans
   l'image, filigrane), format 720p pour la vidéo.
7. **Interdits explicites** : dégradés arc-en-ciel, texte qui déborde,
   écrans sans retour, prix dans une autre devise, données de démonstration
   présentées comme réelles.

## Gabarit prêt à coller dans le builder
```text
BRAND KIT — à appliquer à TOUTES les générations, sans exception.
Marque : {nom} — {activité} à {ville, pays}.
Couleurs : primaire #...... (en-têtes, boutons principaux),
accent #...... (actions secondaires, prix), fond #......,
surface #FFFFFF, texte #......, texte atténué #......,
succès #......, erreur #.......
Typographie : titres {police} gras, texte {police} ; h1 32-40px,
h2 24px, corps 16px minimum sur mobile.
Logo : utiliser le fichier fourni, variante blanche sur fond sombre,
jamais redessiné, jamais déformé, hauteur 32-40px dans l'en-tête.
Formes : cartes rayon 16px, boutons rayon 999px, ombres douces ;
glassmorphism blanc dépoli seulement si je le demande pour un écran.
Ton : français, {tu/vous}, phrases courtes, vocabulaire de {métier} ;
interdits : {mots}. Prix toujours en FCFA (ex. 15 000 F).
Images : photos réelles fournies d'abord ; images générées sans texte,
sans filigrane, vidéo 720p.
Règles d'écran : zéro texte qui déborde, bouton retour sur chaque
panneau, texte des formulaires lisible, défilement fluide.
Si un écran existant contredit ce kit, corrige-le au lieu d'ajouter
un nouveau style.
```

## Ordre d'application
- Renseigner le Brand Kit du builder (Biela l'inclut dans tous les plans,
  1 marque en Free d'après la page pricing du 12 déc. 2026) **et** coller le
  gabarit dans le premier prompt : le réglage seul est parfois ignoré par
  les agents spécialisés (mobile, jeu) qui ne lisent pas tous les mêmes champs.
- Générer d'abord un écran témoin (accueil) et le valider avant de demander
  les autres écrans ; corriger le kit, pas chaque écran un par un.
- Après chaque génération, comparer : hex respectés, police réelle chargée,
  logo = fichier fourni, ton conforme. Un écart = prompt de correction qui
  cite la ligne du kit violée (voir builder-followup-correction-prompts).
- Versionner le kit dans le dépôt du projet (fichier BRAND-KIT.md) : le
  builder est un outil, le kit doit survivre à un changement d'outil.

## Pièges fréquents
- Deux marques dans un compte Free limité à 1 marque : choisir celle du
  projet en cours, garder l'autre en fichier local.
- Police « premium » non libre : le builder la remplace silencieusement.
- Logo PNG fond blanc posé sur fond coloré : fournir aussi la variante
  transparente et la variante blanche.
- Contraste insuffisant texte atténué sur fond clair : vérifier le ratio
  (4,5:1 minimum pour le corps) avant de figer la palette.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
