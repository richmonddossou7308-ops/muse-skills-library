---
name: builder-persistent-workspace-lifecycle
description: "Use when: structuring, resuming, hibernating or auditing the persistent cloud workspace of an AI app builder (Biela/Lovable/Bolt type): project layout, dev server, database, env vars, disk and awake-hours quotas. Not for: local monorepo layout, generic cloud VMs, or writing app features."
---

# Builder IA — cycle de vie du workspace persistant

Un builder IA hébergé donne à chaque projet une machine cloud persistante : disque, dev
  server réel, base de données, variables d'environnement. Persistant ne veut pas dire
  éternel ni gratuit : chez Biela, le workspace gratuit est de 1 h une seule fois en Free,
  puis 3 h/mois (LaunchPad 29 $/mois), 5 h (Creator Plus 59 $), 10 h (Builder Pro 199 $) ;
  au-delà, le temps de fonctionnement consomme environ 54K tokens/heure. Cette skill
  traite le workspace comme un actif à gérer, pas comme un brouillon.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Cartographier avant de toucher

- Lister : racine du projet, framework détecté, commande de dev, port, dossier de build,
  gestionnaire de paquets (lockfile présent ?), base connectée, variables définies (noms
  seulement, jamais les valeurs).

- Noter l'état Git : branche courante, commits non poussés, fichiers modifiés par l'agent
  depuis la dernière sauvegarde.

- Photographier la structure dans un fichier NOTES-PROJET.md versionné : stack, commandes,
  URLs preview/prod, où vivent les données.

## Structure qui survit aux agents

- Garder une arborescence conventionnelle du framework (app/, components/, lib/, public/) :
  les agents IA naviguent mieux dans du standard que dans du sur-mesure.

- Un seul lockfile, un seul gestionnaire de paquets ; interdire à l'agent d'en ajouter un
  second.

- Fichiers générés (build, cache) hors Git via .gitignore dès le premier jour ; les médias
  lourds hors workspace (stockage objet), le disque builder est petit (1 à 50 GB selon
  plan Biela).

- README avec : installer, lancer, tester, déployer, variables requises. C'est le contrat de
  reprise.

## Dev server et reprise

- Après hibernation, vérifier dans l'ordre : le serveur redémarre, la preview répond, la
  base répond, les variables sont toujours là, Git est propre.

- Si le port change à la reprise, mettre à jour les URLs de callback (auth, webhooks
  paiement) qui pointaient sur l'ancien port.

- Ne jamais laisser un travail non commité dormir : save/push avant de fermer l'onglet,
  l'hibernation peut purger l'état non sauvegardé selon le builder.

## Quota d'heures éveillées

- Regrouper les sessions : préparer les prompts hors ligne, ouvrir le workspace pour
  exécuter, fermer quand ça tourne.

- Couper les processus de fond inutiles (watchers doublés, second dev server oublié).

- Suivre la consommation hebdomadaire ; si le projet dépasse durablement le quota, c'est un
  signal de migration production, pas d'upgrade aveugle.

## Exemple concret

Exemple : boutique [boulangerie] prototypée dans un builder. NOTES-PROJET.md indique Next.js,
  port 3000, base Neon de test, 6 variables (noms), branche main propre. Reprise après 3
  jours : preview OK en 2 minutes parce que rien n'était resté non commité.

## Pièges à éviter

- Croire que « persistant » = sauvegardé : sans push Git, un reset workspace peut tout
  emporter.

- Stocker les seules copies des images produits dans le workspace au lieu d'un dépôt Git ou
  d'un stockage externe.

- Laisser l'agent réinstaller les dépendances à chaque session faute de lockfile commité.

## Critères d'acceptation

- [ ] NOTES-PROJET.md à jour et commité ; reprise testée après hibernation.

- [ ] Git propre ou écart explicitement listé ; aucun secret dans les notes.

- [ ] Consommation d'heures connue et compatible avec le plan.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

