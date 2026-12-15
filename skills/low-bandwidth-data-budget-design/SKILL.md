---
name: low-bandwidth-data-budget-design
description: >
  Use when designing a site, PWA or app for users who pay per megabyte: per-screen data budgets, image sizing and formats, Save-Data and Network Information signals, font subsetting, 2G/3G throttling tests, text-first fallbacks. Not for general performance tuning on fast networks.
---

# Budgets data : concevoir pour une connexion payée au mégaoctet

## Le principe
Au Bénin, la data se paie et se rationne. Une page de 4 Mo n'est pas
« un peu lourde » : c'est de l'argent du client dépensé avant même de voir
le prix du produit. On fixe donc un budget par écran, comme un budget argent.

## Budgets de départ à adapter
- Page d'accueil / liste produits : viser 300-500 Ko transférés au premier
  affichage, images comprises, sur mobile.
- Fiche produit : une image principale optimisée, le reste en différé.
- Application installable : téléchargement initial assumé et affiché ;
  chaque mise à jour compte aussi dans le budget de l'utilisateur.
Mesurer en transfert réel (compressé, cache froid), pas en taille de fichiers
source ; les outils réseau du navigateur donnent le chiffre honnête.

## Images : le poste n°1
1. Dimensionner à l'affichage réel : une vignette de 360 px de large n'a pas
   besoin d'une photo de 3000 px ; générer plusieurs tailles et laisser
   `srcset`/`sizes` choisir.
2. WebP (ou AVIF si la chaîne le permet) pour les photos, qualité 70-80
   souvent indiscernable à l'écran du téléphone ; SVG pour logos et icônes.
3. Chargement paresseux sous la ligne de flottaison, dimensions réservées
   pour éviter les sauts de mise en page.
4. Jamais de vidéo en lecture automatique avec son et données ; vignette +
   lecture au clic, avec le poids annoncé si la vidéo est longue.

## Code et polices
- JavaScript : découper par route, différer l'non critique ; un framework
  entier pour une page vitrine est un impôt data permanent.
- Polices : une famille, deux graisses, sous-ensemble latin avec accents
  français ; `font-display: swap` pour lire le texte avant la police.
- Compression Brotli/gzip activée et vérifiée sur HTML/CSS/JS ; en-têtes de
  cache longs sur les assets fingerprintés pour ne pas repayer chaque visite.

## Signaux d'économie de data
- En-tête `Save-Data: on` et `navigator.connection.saveData` : servir alors
  des images plus petites, couper les animations lourdes et les préchargements.
- Network Information API (`effectiveType` 2g/3g/4g) : adapter la qualité,
  sans bloquer l'accès ; le signal est indicatif, pas une vérité.
- Mode hors ligne ou cache PWA : la deuxième visite ne doit presque rien
  coûter ; c'est un argument commercial explicite pour l'installation.

## Tester comme l'utilisateur
1. Limitation réseau 3G lente puis 2G dans les outils de développement ;
   chronométrer le premier contenu utile, pas seulement la fin de chargement.
2. Appareil entrée de gamme réel, cache froid, données mobiles si possible.
3. Couper le réseau après le premier chargement : ce qui reste utilisable
   définit la qualité réelle de l'expérience.

## Contenu d'abord
- Le prix, le numéro, le bouton d'action en texte HTML immédiat ; les images
  et effets arrivent ensuite et ne doivent jamais les masquer.
- Alternatives texte pour les informations portées par les images
  (promotions en image illisibles et lourdes : les écrire en texte).
- PDF lourds : annoncer le poids avant le clic (« Catalogue PDF, 2,4 Mo »).

## Critères de validation
- Budget par écran écrit, mesuré cache froid, respecté ou écart justifié.
- Aucune image servie plus grande que son affichage mobile.
- Page utilisable en 3G lente et lisible avant la fin des images.
- Deuxième visite quasi gratuite grâce au cache.
