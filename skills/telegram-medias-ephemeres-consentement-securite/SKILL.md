---
name: telegram-medias-ephemeres-consentement-securite
description: "Use when evaluating Saveit or another Telethon userbot, or archiving Telegram timed/self-destructing media that is the user's own or covered by the sender's explicit consent; audit session, API credentials, allowlists, retention and privacy. Not for saving a third party's disappearing media without consent, bypassing Secret Chats, scraping chats, spam, or automating someone else's account."
license: MIT
---

# Médias éphémères Telegram : consentement et sécurité

## Principe directeur

Un minuteur d'autodestruction exprime une attente de disparition. Le fait
qu'un client MTProto puisse techniquement télécharger le fichier ne crée
aucun droit de le conserver. Cette skill ne couvre que deux cas :

1. le média appartient à l'utilisateur du compte ;
2. l'expéditeur a explicitement accepté l'archivage, pour un périmètre et
   une durée déterminés.

Dans tous les autres cas, arrêter le travail. Ne pas contourner un chat
secret, une protection de transfert, une capture interdite ou le minuteur
d'un tiers. La solution propre est de demander à l'expéditeur de renvoyer
le fichier sans minuteur ou de confirmer l'archivage par écrit.

## Porte de décision avant tout outil

Consigner, même brièvement :

- propriétaire du compte et de la session ;
- expéditeur et conversation concernés ;
- consentement explicite : date, formulation, médias couverts ;
- finalité de l'archive et personnes pouvant y accéder ;
- durée de conservation et date de suppression ;
- autorisation ou interdiction de transfert, publication et sauvegarde cloud.

Un consentement vague (« garde ce que je t'envoie ») ne suffit pas pour une
capture automatique permanente. Le renouveler si la conversation, la
finalité ou les destinataires changent. Le retrait du consentement arrête
les nouvelles captures et déclenche la suppression convenue des copies.

## Évaluer un userbot de type Saveit

Vérifier le code réellement installé, pas seulement le README :

- écoute-t-il tous les messages entrants ou seulement une liste
  d'expéditeurs et de conversations autorisés ?
- la sauvegarde automatique est-elle désactivée par défaut ?
- copie-t-il aussi vers « Messages enregistrés », créant une seconde archive ?
- quels identifiants sont écrits dans les journaux et légendes ?
- le lanceur met-il à jour le dépôt et les dépendances sans épinglage ?
- existe-t-il des tests, une version publiée et une licence identifiable ?
- le dépôt contient-il un `.gitignore` couvrant session, secrets et médias ?

Refuser une configuration qui capture toutes les conversations par défaut.
Préférer une action manuelle, conversation par conversation, après contrôle
du consentement. Si l'automatisation est indispensable, limiter par liste
d'autorisation, type de média, taille, période et destination.

## Session et identifiants : niveau compte entier

Un fichier de session Telethon donne accès au compte connecté ; le traiter
comme un mot de passe maître. L'`api_hash` est également secret.

- ne jamais demander ni recevoir session, code de connexion, mot de passe
  2FA, `api_id` ou `api_hash` dans un chat ;
- stocker les secrets hors dépôt, avec permissions minimales ;
- exclure session, fichier d'environnement et téléchargements de Git ;
- activer la validation en deux étapes du compte ;
- vérifier régulièrement les sessions actives et révoquer celles inconnues ;
- ne jamais partager une session entre personnes ou machines non maîtrisées ;
- prévoir la révocation immédiate en cas de copie ou de fuite suspectée.

Éviter les lanceurs qui saisissent les secrets en clair à l'écran, modifient
un fichier d'environnement par substitution fragile, récupèrent du code
distant puis l'exécutent, ou installent des dépendances non épinglées. Lire
le diff avant chaque mise à jour et conserver une version connue.

## Risque compte et plateforme

Un userbot agit comme le compte utilisateur, contrairement à un bot Bot API
séparé. Une restriction peut donc toucher le compte personnel, ses contacts
et son historique. Ne pas utiliser l'automatisation pour spam, collecte de
masse, contournement de limites ou actions au nom d'autrui. Respecter les
délais imposés par Telegram et arrêter en cas d'avertissement. Pour un usage
durable, préférer les fonctions officielles ou un bot séparé lorsque le
besoin ne exige pas un compte utilisateur.

## Conservation responsable

- chiffrer le disque ou le conteneur d'archive ;
- séparer les archives par expéditeur et finalité ;
- retirer les métadonnées seulement si cela ne détruit pas une preuve
  nécessaire et si le consentement le permet ;
- ne pas transférer automatiquement vers un cloud ou un autre compte ;
- journaliser l'action sans recopier le contenu ni exposer d'identifiants ;
- appliquer la date de suppression, y compris aux copies « Messages
  enregistrés », sauvegardes et corbeilles ;
- tester la restauration uniquement sur un média propre ou consenti.

## Réponse à un incident

Si une session, un secret ou une archive a fuité : arrêter le processus,
révoquer la session depuis un appareil officiel, changer le mot de passe 2FA
si nécessaire, identifier les copies créées, prévenir les personnes
concernées et supprimer les fichiers non autorisés. Ne pas relancer l'outil
avant d'avoir compris le vecteur de fuite.

## Critères de réussite

Le travail est acceptable seulement si le consentement ou la propriété est
documenté, le périmètre est minimal, aucune capture tierce non consentie
n'a lieu, les secrets ne quittent pas la machine maîtrisée, la rétention est
appliquée et l'utilisateur peut arrêter puis révoquer l'accès immédiatement.
