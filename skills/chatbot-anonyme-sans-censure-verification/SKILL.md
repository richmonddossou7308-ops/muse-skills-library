---
name: chatbot-anonyme-sans-censure-verification
description: "Use when evaluating a free no-account, no-tracking or uncensored AI chatbot (anonymous chat, no filters, private AI) before recommending or using it: operator identity, marketing claims versus privacy policy and terms, retention, IP and cookies, real restriction list, free limits and paid upsell, data rules. Not for API aggregators/resellers (see agregateurs-api-ia-verification), not for self-hosting an open model, and never to obtain help with illicit content."
---

# Vérifier un chatbot anonyme « sans censure » avant de l'utiliser

## Principe
« Sans compte » ne veut pas dire « sans données » et « sans censure » ne veut
pas dire « sans règles ». La page d'accueil vend ; la politique de
confidentialité et les conditions décrivent. Quand les deux se contredisent,
c'est le texte juridique qui gouverne le risque, et la contradiction elle-même
est un signal sur l'opérateur.

## Quand activer / ne pas activer
Activer quand : chatbot gratuit sans inscription, « no tracking », « uncensored »,
« no filters », « private AI chat », promesse de ne rien stocker ni entraîner.
Ne pas activer pour : un agrégateur d'API payant (agregateurs-api-ia-verification),
un modèle ouvert auto-hébergé chez soi, ou une demande d'aide à un contenu
illicite (refus, quel que soit l'outil présenté).

## Règles non négociables
- Aucun compte, aucun paiement, aucune donnée personnelle ou sensible soumise
  pendant la vérification. Au maximum une question neutre non sensible si elle
  est indispensable pour prouver le fonctionnement sans compte.
- Jamais de contenu client, de secret, de clé, de document personnel ou de
  visage dans un chatbot anonyme tiers, quel que soit le discours privacy :
  l'inférence hébergée voit le prompt, et la rétention réelle n'est pas
  auditable de l'extérieur.
- Ne jamais présenter « sans censure » comme une absence de règles : lire la
  liste de restrictions publiée et la politique d'usage acceptable.
- Un modèle non nommé (base open-weight inconnue, aucun benchmark) vaut
  « qualité non prouvée », surtout en français et sur les faits récents.
- Âge minimum et légalité locale vérifiés dans les conditions avant tout usage.

## Méthode pas à pas

### 1. Identifier l'opérateur
Société exploitante nommée dans les conditions, pays, adresse, support.
Recouper avec les fiches des magasins d'applications : un nom différent entre
conditions et App Store/Google Play se signale, sans trancher sans preuve.
Opérateur anonyme ou introuvable = confiance plafonnée, quoi qu'il promette.

### 2. Confronter marketing et politique, ligne par ligne
Tableau à deux colonnes : page d'accueil contre politique de confidentialité,
conditions et politique cookies. Points obligatoires : stockage des
conversations et durée, IP/pays/navigateur enregistrés, cookie identifiant et
sa durée de vie, analytics propre ou tiers, pixel éventuel, entraînement,
sous-traitants et fournisseurs de modèles, divulgation aux autorités ou
« pour éviter un préjudice grave » sans décision de justice, suppression par
l'utilisateur et ce qu'elle efface réellement. « Stateless / keeps nothing »
contredit par « stocké 30 jours » est le cas d'école : le signaler en premier.

### 3. Lire les restrictions réelles
Liste publiée des interdictions : mineurs, terrorisme, armes de destruction,
harcèlement/doxxing, contenu intime non consenti, crimes graves, malware et
fraude, automutilation, loi applicable, âge minimum. Noter le système de
sécurité automatisé éventuel et ce qu'il journalise. « Sans filtre » avec une
liste de dix interdictions reste un service filtré, simplement plus permissif
sur les sujets adultes légaux.

### 4. Établir le gratuit réel et l'upsell
Limites du gratuit : mémoire de conversation en tokens, longueur de message,
photos/fichiers par jour et taille, lecture vocale, file d'attente aux heures
de pointe, promotions affichées. Plans payants datés : prix mensuel/annuel,
moyens de paiement (carte, crypto), remboursement, compte exigé pour payer.
API éventuelle : prix par million de tokens, recharge minimale, compte ou clé
exigés, non-remboursable ou non. Paiement depuis le Bénin : Mobile Money
rarement accepté, le dire ; ne jamais tester avec une vraie carte sans accord.

### 5. Juger la qualité attendue
Modèle nommé ou non, contexte annoncé, recherche web et fournisseur de
recherche, langues d'interface contre qualité réelle des réponses dans la
langue de l'utilisateur, outils/fichiers/mémoire entre sessions. Un modèle
open-weight hébergé sans nom ni évaluation est en général sous les tiers
gratuits officiels des grands fournisseurs sur le raisonnement, le code et
les faits récents ; les avis d'utilisateurs signalant des informations
périmées se citent comme avis, pas comme mesure.

### 6. Comparer et recommander
Comparer aux routes gratuites officielles déjà disponibles (comptes propres
chez les fabricants, quotas connus, conditions lisibles) et à l'assistant
déjà en place avec outils et mémoire. Usage tolérable d'un chatbot anonyme :
question banale, jetable, sans enjeu, en sachant qu'elle peut être stockée
avec l'IP pendant la durée annoncée. Tout le reste — travail client, code
propriétaire, documents, secrets, décisions médicales/juridiques/financières —
reste sur les routes officielles ou locales.

## Pièges fréquents
- « No cookies » avec un cookie uid de 12 mois et un pixel d'analytics propre.
- « Safe for sensitive data » sur la page d'accueil, rétention de 30 jours dans
  la politique : ne jamais relayer la première phrase sans la seconde.
- Gratuit sans limite de messages mais mémoire courte, file partagée et
  promotions : le coût est l'attention et les données, pas l'argent.
- Environnement de code « 100 % local » vendu à côté du chat hébergé : deux
  produits, deux risques ; un agent qui exécute shell/SSH ne s'installe pas
  sur la foi d'une page marketing.
- Sorties utilisables commercialement selon les conditions, mais originalité
  et droits tiers non garantis : vérification à la charge de l'utilisateur.

## Critères de succès
Verdict daté distinguant prouvé, déclaré et contredit ; opérateur et modèle
nommés ou explicitement inconnus ; rétention/IP/cookies chiffrés depuis la
politique ; liste de restrictions résumée ; prix et limites du gratuit
relevés ; recommandation d'usage bornée ; aucun compte, paiement ni donnée
sensible pendant la vérification.
