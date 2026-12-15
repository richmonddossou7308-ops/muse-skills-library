---
name: builder-stack-choice-by-app-type
description: "Use when: choisir la stack d'une app à générer (vitrine, boutique, SaaS, réservation, concours, jeu, mobile) avec nos outils Next.js, Vercel, Neon et SASPay/Flutterwave, en tenant compte du Bénin. Not for: migrer une app existante ni comparer des frameworks en profondeur."
---

# Builder IA — choix de stack selon le type d'app

La bonne stack est celle qui livre le parcours V1 avec le moins de pièces mobiles et des coûts connus. Prix et quotas des hébergeurs changent : vérifier les pages officielles avant d'engager l'utilisateur ; aucun paiement sans son accord.

## Matrice de choix

| Type d'app | Stack par défaut | Pourquoi |
|---|---|---|
| Vitrine / landing | Next.js statique sur Vercel | rapide, gratuit à faible trafic, SEO |
| Boutique commande WhatsApp | Next.js + catalogue en données + lien WhatsApp | pas de paiement en ligne à sécuriser en V1 |
| Boutique paiement en ligne Bénin | Next.js + Neon + SASPay ou Flutterwave | Mobile Money ; Stripe n'accepte pas le Bénin en direct |
| Inscription + paiement (concours) | Next.js + Neon PostgreSQL + SASPay | reçus, admin, données persistées |
| SaaS / tableau de bord | Next.js + Neon + auth par rôles | données relationnelles, droits fins |
| Réservation | Next.js + Neon (créneaux transactionnels) | éviter les doubles réservations |
| Jeu navigateur | HTML5/Canvas ou moteur web léger, sauvegarde locale | pas de backend tant que pas de classement |
| Mobile | d'abord web mobile impeccable ; natif seulement si hors-ligne/capteurs indispensables | un seul code à maintenir |

## Critères de décision

1. **Données** : rien à persister = statique ; relations et rôles = PostgreSQL (Neon) ; fichiers = stockage objet, pas la base.
2. **Paiement** : FCFA et Mobile Money d'abord ; vérifier l'éligibilité pays de tout prestataire avant de le promettre.
3. **Coût total** : hébergement, base, domaine, crédits builder ; annoncer le gratuit, ses quotas et le prix du palier suivant.
4. **Maintenance** : qui met à jour prix et contenus sans développeur ? Prévoir l'admin dès la V1 si la réponse est « le client ».
5. **Sortie** : code exportable et hébergeable ailleurs ; méfiance envers tout builder sans export du code.

## Règles durables de l'utilisateur

- Sites fluides premium, zéro débordement de texte, bouton retour partout, texte des formulaires lisible (y compris autofill).
- Prix en FCFA, jamais convertis en silence ; frais de Mobile Money affichés avant paiement.
- Vidéo embarquée en 720p, aucun filigrane ; médias paresseux pour ne pas ralentir le premier écran.
- Qualité avant déploiement : analyse locale gratuite Codacy possible (voir codacy-local-analysis), sans compte.

## Anti-choix fréquents

- Base de données pour une vitrine ; comptes utilisateurs pour un catalogue public ; app native pour un formulaire.
- Prestataire de paiement inéligible au Bénin découvert après génération : vérifier avant, toujours.

## Critères de réussite

- Stack justifiée par le type d'app, les données et le paiement, avec coûts et quotas annoncés honnêtement.
- Aucune pièce ajoutée « au cas où » avant que le parcours V1 l'exige.

## Application concrète pas à pas

1. Relire le brief validé et isoler ce qui concerne le choix de stack ; tout le reste est hors périmètre pour cette étape.
2. Écrire l'état de départ en trois lignes : ce qui existe, ce qui est prouvé, ce qui est seulement supposé.
3. Appliquer la méthode ci-dessus à la tranche en cours uniquement, pas à toute l'application d'un coup.
4. Produire une preuve vérifiable : capture sur téléphone, lien de préversion, résultat de test ou fichier de décision daté.
5. Comparer le résultat au critère de fin annoncé avant de commencer ; écart constaté = correctif nommé, pas impression générale.
6. Consigner la décision prise, sa raison et son effet sur les tranches suivantes dans le journal du projet.
7. Mettre à jour la file de suivis : retirer ce qui est réglé, ajouter ce qui a été découvert, reprioriser le reste.
8. Ne passer à la tranche suivante qu'après validation ou, si le travail est réversible, après consignation explicite de l'hypothèse.

## Erreurs fréquentes à éviter

- Traiter le choix de stack de mémoire, sans trace écrite relisible par l'utilisateur ou par un autre agent.
- Mélanger faits vérifiés, prix confirmés et valeurs d'exemple dans le même écran ou le même document.
- Annoncer « terminé » sur la base du résumé du builder, sans ouvrir l'application réelle.
- Corriger un symptôme visible en cassant une règle déjà validée (prix FCFA, rôles, parcours principal).
- Ajouter une fonction non demandée pendant qu'on règle un point précis du périmètre.
- Oublier le téléphone : la majorité des utilisateurs au Bénin arrivent en mobile, souvent avec une connexion lente.

## Rapport de fin d'étape

```text
Étape : le choix de stack
Fait et prouvé : <résultat + preuve>
Fait non prouvé : <ce qui reste à vérifier et comment>
Décisions consignées : <liste courte datée>
Bloqué : <cause exacte, ou « rien »>
Prochaine tranche proposée : <une seule, avec son critère de fin>
```

Ce rapport tient en dix lignes maximum ; il remplace les longs résumés qui noient les décisions importantes.

## Voir aussi

- builder-prompt-brief-six-points, builder-architecture-map-before-generation, builder-one-change-per-message, builder-mvp-slicing-iterations (même vague, à combiner selon l'étape).
- biela-dev-app-builder pour le SaaS hébergé Biela.dev (compte et tokens, pas d'installation locale) ; app-builder et multi-agent-patterns pour l'orchestration générique déjà présente.
