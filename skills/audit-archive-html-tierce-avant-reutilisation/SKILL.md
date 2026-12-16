---
name: audit-archive-html-tierce-avant-reutilisation
description: "Use when: on reçoit un ZIP/HTML tiers (portfolio, template, landing) partagé par Drive, Telegram ou un créateur, à personnaliser ou réutiliser. Couvre quarantaine, listing sans exécution, zip slip, analyse statique scripts/CDN/trackers/formulaires/iframes/eval, droits et identité tierce, poids et adaptation propre. Not for: créer un portfolio de zéro (portfolio-page, interactive-portfolio), ni archives tar système (linux-archive-integrity), ni exécuter le code reçu."
---

# Audit d'archive HTML tierce avant réutilisation

## Principe

Un fichier partagé par un créateur, même avec un message « fais-en le tien »,
reste du code tiers non audité. On ne l'ouvre pas dans un navigateur avec
réseau, on ne lance aucun script, on ne crée aucun compte pour l'obtenir.
Si l'accès exige une connexion, un email ou un contournement, on s'arrête
et on le dit ; on ne devine ni le contenu, ni la licence, ni la qualité.

## Étape 1 — Quarantaine et listing sans exécution

- Télécharger seulement si le fichier est public sans connexion, vers un
  dossier de quarantaine dédié, jamais dans le projet ni dans les fichiers
  utilisateur.
- Lister le contenu sans extraire à l'aveugle : noms, types, tailles,
  nombre de fichiers, taille totale décompressée (bombe ZIP).
- Refuser ou signaler : chemins absolus, `../` (zip slip), liens
  symboliques, exécutables (.exe, .sh, .bat, .ps1, .jar), fichiers cachés,
  doubles extensions, macros Office, archives imbriquées non annoncées.
- Extraire seulement après ce listing, dans la quarantaine, sans droits
  d'exécution.

## Étape 2 — Analyse statique du HTML et des assets

Lire le code comme du texte, jamais l'exécuter :

- Scripts inline et externes : domaines CDN, versions épinglées ou
  flottantes, intégrité SRI présente ou absente, scripts inconnus.
- Appels réseau : fetch/XHR/WebSocket/beacon, endpoints, données envoyées.
- Trackers et analytics : pixels, Google Analytics, Meta, Hotjar, etc.
- Formulaires : destination réelle des envois, champs demandés, honeypots.
- Iframes, embeds, redirections, meta refresh.
- Signaux d'obfuscation : eval, Function, atob de gros blobs, chaînes
  hexadécimales longues, code minifié sans source identifiable.
- Assets : images, vidéos, polices (hébergées ou Google Fonts), icônes ;
  poids total, formats, lazy-load, dimensions déclarées (CLS).
- Mentions d'auteur, licence, crédits, commentaires d'origine du code
  (souvent généré par un outil IA : le dire si c'est écrit).

Verdict sécurité en trois niveaux : propre en lecture statique / réserves
nommées une par une / refus. « Propre en statique » ne veut pas dire
« sûr à exécuter » : un test navigateur éventuel se fait ensuite, hors
comptes connectés, et seulement si la réutilisation est décidée.

## Étape 3 — Droits : ce que le message de partage ne prouve pas

- Un message « personnalise et approprie-toi » est une permission de
  l'auteur pour un point de départ, pas une licence écrite : sans fichier
  LICENSE dans l'archive, ne pas redistribuer le fichier, ne pas le
  revendre, ne pas le publier tel quel.
- L'identité de l'auteur (nom, photo, textes, projets, témoignages,
  chiffres) ne devient jamais celle du réutilisateur : remplacement
  complet, pas de retouche cosmétique.
- Les assets tiers dans l'archive (photos stock, polices, icônes,
  bibliothèques CDN) gardent leurs licences propres, à vérifier une
  par une ; en cas de doute, remplacer par des assets propres ou libres
  documentés.
- Réutilisable sans risque : la structure, la hiérarchie, les idées de
  sections et d'animations, réécrites dans son propre code.
  Incertain à signaler : tout code copié ligne pour ligne sans licence.

## Étape 4 — Qualité et adaptation propre

- Poids mesuré : HTML, CSS, JS, images, polices ; dépendances CDN
  comptées ; un portfolio qui charge plusieurs bibliothèques d'animation
  pour une page doit être allégé avant usage mobile.
- Responsive et accessibilité lus dans le code : breakpoints, débordement
  horizontal probable, cibles tactiles, contraste, focus clavier,
  prefers-reduced-motion, texte alternatif des images.
- Adaptation aux règles du projet : identité et preuves réelles du
  propriétaire, palette et typographie propres, zéro débordement mesuré
  320–1440 px, fluidité et CLS mesurés, lazy-load, formulaires lisibles
  avec retour partout, verdict sur vrai téléphone bas de gamme avant
  publication.
- Reconstruire proprement plutôt que patcher : garder la structure qui
  marche, réécrire le code, supprimer trackers et formulaires tiers,
  héberger les assets localement quand la licence le permet.

## Rapport à produire

Fichier accessible ou non et comment ; contenu exact de l'archive ;
analyse sécurité statique point par point ; droits et limites ;
poids/qualité mesurés ou non mesurables ; plan d'adaptation sans identité
tierce ; ce qui n'a pas été fait (compte, email, paiement, exécution).
