---
name: builder-preview-sharing-client-review
description: "Use when: sharing an AI builder preview URL with a client for review, protecting it, collecting structured feedback and freezing the validated version. Not for: public launch, SEO, or sending production credentials to a client."
---

# Builder IA — partage de preview et validation client

Partager une preview, c'est montrer un chantier : utile pour valider tôt, dangereux si le
  client prend l'URL temporaire pour le site final, la partage publiquement ou valide une
  version qui bouge encore. On cadre le partage comme une livraison intermédiaire.

Contexte maison : utilisateur au Bénin, sites fluides premium, zéro débordement de texte,
  retour visible partout, prix en FCFA, paiements SASPay/Flutterwave (pas Stripe en direct
  au Bénin), vidéos 720p sans filigrane. Outils de référence : Vercel connecté, Neon,
  SASPay, GitHub, Codacy local (registre ~/workspace/tools/REGISTRE-OUTILS.md). Méthode
  originale d'après la documentation publique des builders ; aucun contenu propriétaire
  copié.

Prix honnêtes (Biela, vérifié 12 déc. 2026) : Free = aucun déploiement, 1M tokens une
  fois, 1 h de workspace ; déploiement payant dès LaunchPad 29 $/mois. Ne jamais promettre
  l'inverse à un client.

## Préparer le lien

- Vérifier ce que voit un visiteur non connecté : certaines previews exigent le compte
  builder, d'autres sont publiques par lien.

- Si le contenu est sensible (prix non annoncés, données client), activer la protection par
  mot de passe si le builder/Vercel le propose, sinon ne pas partager.

- Nommer la version : « preview v3 du 12 déc. » dans le message d'envoi, avec la liste de ce
  qui est à valider et ce qui ne l'est pas encore.

## Recueillir les retours

- Demander des retours localisés : page + capture + texte exact souhaité. « C'est pas beau »
  n'est pas actionnable.

- Regrouper les retours en une liste numérotée, confirmer les corrections de noms/prix mot
  pour mot avant de rebuild.

- Un seul canal de validation : la personne qui dit « c'est bon » est nommée dès le départ.

## Geler la version validée

- À la validation : checkpoint Git tagué (valide-client-AAAA-MM-JJ), capture des pages clés,
  export du code en sauvegarde.

- Toute modification après validation repart d'une nouvelle version de preview, jamais d'un
  écrasement silencieux du lien validé.

- Rappeler par écrit que l'URL preview est temporaire et que l'adresse définitive sera le
  domaine du client.

## Exemple concret

Exemple : preview du site Noël Solidarité partagée au comité : message listant 5 points à
  valider, version datée, retour structuré, tag Git à l'approbation, puis seulement
  déploiement public.

## Pièges à éviter

- Envoyer le lien preview sans contexte : le client le diffuse comme site officiel.

- Modifier la preview pendant que le client la relit : il valide une version qui n'existe
  plus.

- Partager une preview contenant des données réelles de test (commandes, numéros) sans
  protection.

## Critères d'acceptation

- [ ] Lien testé en navigation privée ; périmètre de validation écrit.

- [ ] Retours numérotés et confirmés avant correction.

- [ ] Version validée taguée et exportée en sauvegarde.

## Règle de clôture

Ne déclarer le travail terminé qu'après vérification réelle (preview ou domaine, mobile
  d'abord) et preuve consignée : commit, URL, date. Une annonce de l'interface builder ne
  vaut pas vérification.

