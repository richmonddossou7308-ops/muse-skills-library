---
name: builder-env-vars-secrets-hygiene
description: "Use when: declaring, scoping and rotating env vars and secrets inside an AI builder and Vercel without leaking them to the browser, Git or prompts. Not for: enterprise secret-manager selection or auditing an unrelated repo."
---

# Builder IA — variables d'environnement et secrets

Les builders demandent des clés partout : base de données, paiement, e-mail, IA. L'agent,
  lui, adore écrire les valeurs en dur dans le code « pour que ça marche ». Un secret dans
  Git ou dans le navigateur est un secret public. Cette skill fixe les règles de
  déclaration, de portée et de rotation.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Déclarer proprement

- Chaque variable : nom explicite, environnement (dev/staging/prod), côté serveur ou
  navigateur, propriétaire, date de création.

- Côté navigateur seulement ce qui est public par nature ; tout préfixe type NEXT_PUBLIC_
  rend la valeur visible par tous les visiteurs.

- Fichier d'exemple versionné avec les noms et des valeurs factices évidentes ; jamais le
  vrai .env dans Git.

## Ne jamais exposer

- Interdire à l'agent de coller une vraie clé dans un prompt, un commit, une capture ou un
  message client.

- Vérifier les diffs avant push : recherche de motifs de clés, et Codacy local en filet de
  sécurité.

- Les clés de production ne vivent pas dans le workspace builder : seulement des clés de
  test à faible pouvoir.

## Rotation et incident

- Clé soupçonnée exposée = rotation immédiate chez le fournisseur, puis mise à jour
  Vercel/builder, puis vérification ; l'ordre compte, révoquer d'abord.

- Rotation planifiée à chaque départ de collaborateur et à chaque migration hors builder.

- Journal des rotations sans les valeurs : quoi, quand, par qui.

## Exemple concret

Exemple : l'agent écrit la clé SASPay live dans un composant navigateur pour « débloquer »
  le checkout. Détection au diff, clé révoquée et régénérée, appel déplacé côté serveur,
  variable serveur uniquement, incident consigné.

## Pièges à éviter

- Mettre une clé secrète en variable publique parce que l'erreur disparaît.

- Partager le .env par WhatsApp ou e-mail au client.

- Croire qu'effacer le commit suffit après exposition : la clé reste dans l'historique,
  seule la rotation protège.

## Critères d'acceptation

- [ ] Inventaire des variables sans valeurs, portées correctes.

- [ ] Aucun secret dans Git, navigateur, prompts ou captures.

- [ ] Procédure de rotation connue et déjà exercée une fois.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

