---
name: nettoyage-disque-visuel-prudent
description: "Analyser visuellement l'espace disque et libérer du stockage sans perte de données, sur Mac (LazyDisk, DaisyDisk, GrandPerspective) comme sous Linux (ncdu, Baobab, dust) : graphique sunburst/treemap, zone de staging avant suppression, différence taille apparente contre espace réellement libéré, clones APFS, snapshots locaux, espace purgeable, caches/logs/déchets développeur. À utiliser quand l'utilisateur veut voir ce qui remplit son disque, évaluer un analyseur visuel gratuit type LazyDisk, ou préparer un nettoyage mesuré. Ne pas utiliser pour le nettoyage Mac général déjà couvert par mac-storage-cleaner et macos-cleaner, ni pour la pression disque Linux système couverte par linux-disk-storage."
---

# Nettoyage disque visuel prudent

Voir d'abord, supprimer ensuite, et ne jamais confondre la taille affichée
d'un fichier avec l'espace que sa suppression rend réellement. Un analyseur
visuel (sunburst, treemap, rose chart) sert à décider ; il ne décide pas à
la place de l'utilisateur.

## Cas de référence : LazyDisk (vérifié le 15 déc. 2026)

- Dépôt officiel `DinonowDev/LazyDisk`, licence MIT, macOS 13+, Swift natif,
  interface en français disponible, releases `.app` Apple Silicon et Intel.
- Graphiques Rose / Sunburst / Treemap avec drill-down, collections
  intelligentes (gros fichiers, vieux fichiers, déchets Xcode, `node_modules`,
  vieux téléchargements), panneau Cleanup (caches, logs, installeurs),
  doublons par SHA256, déchets développeur, objectif d'espace libre,
  export CSV/JSON, CLI headless.
- Point fort rare : le **Collector**, zone de staging où l'on dépose les
  candidats avant suppression, avec le total d'espace **réellement libéré**
  et non la taille apparente.
- Projet jeune : créé en août 2026, 19 étoiles, 2 releases au moment de la
  vérification. Réel et propre sur le papier, mais pas encore éprouvé comme
  DaisyDisk ; le traiter en outil d'analyse d'abord, de suppression ensuite.

## Risques spécifiques à signaler avant tout usage

1. **Suppression permanente** : le Collector de LazyDisk supprime
   définitivement, pas via la Corbeille. Aucun retour en arrière. Pour tout
   ce qui n'est pas un cache régénérable prouvé, préférer la Corbeille
   (réversible) ou une sauvegarde externe vérifiée.
2. **Full Disk Access** : l'analyse complète exige l'accès total au disque
   dans Réglages → Confidentialité et sécurité. Ne l'accorder qu'à l'app
   officielle téléchargée depuis les releases GitHub du dépôt, jamais à un
   miroir « gratuit », et le retirer après usage si l'outil ne sert plus.
3. **Admin Helper privilégié** : helper optionnel installé via SMJobBless
   pour les chemins protégés et les snapshots. Un composant privilégié
   permanent pour un nettoyage ponctuel est disproportionné : ne l'installer
   que si un chemin protégé précis bloque, et le désinstaller après.
4. **Signature et notarisation** : les builds peuvent être non signés ;
   Gatekeeper bloque alors l'ouverture. Le clic droit → Ouvrir et surtout
   `xattr -cr` (retrait de quarantaine) contournent une protection : ne les
   proposer qu'après vérification de la source officielle, jamais en réflexe.
5. **Snapshots APFS locaux** : leur taille par snapshot n'est pas rapportée
   par macOS, les tranches du graphique sont des estimations sur l'espace
   purgeable. Supprimer un snapshot supprime un point de retour Time
   Machine local : ne le faire qu'en connaissance de cause, jamais les
   snapshots système scellés (l'outil ne les propose pas, c'est bien).
6. **Espace purgeable et iCloud** : un fichier iCloud non téléchargé, un
   clone APFS ayant d'autres copies ou un lien dur supplémentaire libèrent
   **zéro octet** à la suppression. Toujours lire le chiffre « libéré »,
   pas la taille apparente, avant de promettre un gain.

## Méthode, du plus sûr au plus risqué

1. **Mesurer** : espace total, libre, purgeable ; noter la date et l'objectif
   chiffré (ex. libérer 20 Go), pas « nettoyer au maximum ».
2. **Analyser sans supprimer** : scan complet, graphique, collections gros
   et vieux fichiers ; exporter la liste CSV/JSON comme journal de départ.
3. **Classer les candidats en trois tiers** :
   - Tier sûr : caches d'apps fermées, logs anciens, installeurs déjà
     installés, déchets développeur régénérables (`.build`, `__pycache__`,
     `node_modules` de projets archivés, DerivedData Xcode).
   - Tier réversible : téléchargements anciens, doublons vérifiés par
     contenu (hash, pas seulement nom/taille), médias déjà sauvegardés
     ailleurs → Corbeille, vidée seulement après quelques jours sans regret.
   - Tier interdit sans accord explicite et sauvegarde : documents uniques,
     bibliothèques Photos/Musique, données d'apps métier, snapshots,
     dossiers système et bundles d'applications.
4. **Staging** : déposer les candidats dans le Collector ou une liste
   équivalente, relire chaque chemin, vérifier le total réellement libéré.
5. **Supprimer par lots** : un tier à la fois, redémarrer les apps concernées,
   vérifier qu'elles fonctionnent, re-mesurer l'espace libre après chaque lot.
6. **Journal daté** : quoi, où, combien libéré, par quel moyen ; c'est la
   preuve en cas de fichier manquant plus tard.

## Équivalents selon la plateforme

- **Mac** : LazyDisk (gratuit, MIT, jeune), DaisyDisk (payant, référence),
  GrandPerspective (gratuit, treemap simple), OmniDiskSweeper (gratuit,
  liste triée). Réglages → Général → Stockage pour les recommandations
  natives avant tout outil tiers.
- **Linux** : `ncdu` (interactif terminal, suppression intégrée à manier
  avec prudence), Baobab / GNOME Disk Usage Analyzer (graphique anneaux),
  `dust` (vue arborescente rapide, lecture seule), `du -xhd1` pour un
  premier tri sans rien installer. Même méthode tiers + staging + journal.
- **Windows** : voir `optimisation-windows-prudente` ; ne pas mélanger
  analyse d'espace et désactivation de services.

## Pièges fréquents

- Promettre « 40 Go libérés » sur des clones APFS ou du purgeable déjà
  compté libre par macOS : le gain réel peut être nul.
- Vider les caches d'une app ouverte : corruption ou régénération immédiate.
- Supprimer les doublons sur le seul nom : deux fichiers homonymes peuvent
  différer ; exiger le hash complet et garder l'exemplaire dans le dossier
  de référence.
- Accorder Full Disk Access à un binaire téléchargé d'un site tiers ou
  retirer la quarantaine sans vérifier la source.
- Installer l'Admin Helper « au cas où » et l'oublier des années.
- Nettoyer avant une sauvegarde : l'ordre est sauvegarde vérifiée, analyse,
  staging, suppression par lots, re-mesure.

## Voisines

`mac-storage-cleaner` et `macos-cleaner` pour le nettoyage Mac général,
`linux-disk-storage` pour la pression disque et les montages Linux,
`optimisation-windows-prudente` pour Windows, `macos-permissions` pour les
autorisations macOS, `scratch-cleanup` pour les dossiers de travail.
