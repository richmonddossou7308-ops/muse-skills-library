---
name: vmake-api-sdk-quota-integration
description: "Use when: évaluer ou préparer l'intégration API HTTP, SDK Python ou CLI officiels Vmake avec compte développeur, clés AK/SK, quota et facturation à l'usage. Not for: créer un compte, saisir des clés, payer, installer sans accord, contourner quota ou filigrane."
---

# Vmake API/SDK — quota et intégration prudente

## Objet et périmètre
- Skill de préparation d'intégration pour les voies développeur officielles de Vmake : API HTTP, SDK Python et CLI.
- Faits vérifiés le 13 décembre 2026 sur vmake.ai officiel : ces trois voies existent, mais elles supposent un compte développeur, une paire de clés AK/SK, un quota consommé à chaque appel et une facturation à l'usage.
- Cette skill prépare l'architecture, les garde-fous et le plan de test ; elle n'installe rien, ne télécharge rien, ne crée aucun compte, ne génère aucune clé et ne paie rien.
- Tout passage à l'acte (compte, clé, installation du SDK, premier appel facturé) exige un accord explicite et séparé de l'utilisateur.
- Ne pas inventer d'endpoint, de nom de méthode, de format de payload ou de tarif API : seuls la documentation officielle lue au moment de l'intégration et le tableau de bord du compte font foi.

## Modèle mental : quatre compteurs, pas un
- Le quota API : nombre d'appels ou d'unités autorisés sur la période du compte développeur.
- Les crédits : consommés selon modèle, durée et résolution, comme dans l'application ; le coût exact se lit avant génération, jamais estimé de mémoire.
- La facturation à l'usage : chaque appel réussi peut coûter, y compris ceux dont le rendu est ensuite jeté.
- Les plafonds de plan : core tools par jour et résolution maximale selon Free/Plus/Pro conditionnent ce que l'API peut raisonnablement produire.
- Un script qui boucle sans compteur peut vider quota et budget en quelques minutes : le garde-fou précède la première boucle.

## Secrets AK/SK : règles non négociables
- La paire AK/SK est un secret d'authentification : elle ne va ni dans le code, ni dans un dépôt, ni dans un message, ni dans un journal de bord.
- Stockage uniquement via le coffre ou le mécanisme de secrets approuvé de l'environnement, jamais en clair dans un fichier du projet.
- Ne jamais demander à l'utilisateur de coller sa SK dans la conversation ; passer par le flux de capture sécurisé prévu.
- Ne jamais afficher, journaliser ou renvoyer une clé, même tronquée, dans un rapport.
- Séparer les clés par environnement quand le service le permet : une clé de test ne doit pas pouvoir facturer la production.
- Prévoir la rotation : si une clé a fuité dans un log, un commit ou une capture, elle est considérée compromise et doit être révoquée côté compte.
- Le code lit les clés depuis l'environnement au démarrage et échoue proprement si elles sont absentes, sans valeur par défaut codée en dur.

## Architecture d'intégration recommandée
- Une couche d'adaptation unique enveloppe API/SDK/CLI : le reste du projet appelle des fonctions métier (« générer vidéo produit »), pas des endpoints bruts.
- Chaque génération est une tâche suivie : identifiant local, paramètres exacts, coût annoncé, statut, résultat, coût réellement débité.
- Idempotence : une relance après timeout ne doit pas relancer une seconde génération facturée sans vérifier le statut de la première.
- File d'attente bornée : concurrence limitée, respect des plafonds quotidiens, pause automatique quand le quota restant passe sous un seuil défini.
- Journal de consommation append-only : date, modèle, durée, résolution, crédits, succès ou échec, fichier produit ; c'est la preuve en cas d'écart de facturation.
- Gestion d'erreurs classée : erreur d'authentification (arrêt immédiat), quota épuisé (arrêt propre), erreur de contenu/modération (pas de relance aveugle), erreur réseau (relance bornée avec délai croissant).
- Aucune relance automatique illimitée : chaque retry est plafonné en nombre et en coût cumulé.

## Budget et quota : garde-fous avant le premier appel
- Fixer un plafond de dépense par lot et par jour, en crédits, avant d'écrire le code d'appel.
- Lire le coût affiché ou documenté pour le réglage exact (modèle, durée, résolution) ; ne pas extrapoler un prix par vidéo.
- Commencer par un seul appel de test sur un produit réel, vérifier le rendu et le débit, puis seulement élargir.
- Intégrer un mode simulation qui journalise les appels prévus sans les émettre, pour valider un catalogue entier à coût zéro.
- Alerter avant épuisement : seuil d'avertissement, puis arrêt net, jamais de dépassement silencieux.
- Rapprocher régulièrement journal local et relevé du compte ; tout écart inexpliqué suspend les lots jusqu'à compréhension.

## Choix de la voie : API, SDK ou CLI
- API HTTP : contrôle maximal, aucune dépendance, mais gestion manuelle de l'authentification, des retries et des formats.
- SDK Python officiel : démarrage plus rapide si le projet est en Python ; vérifier version, licence et maintenance avant installation, et n'installer qu'après accord.
- CLI officielle : utile pour des lots ponctuels et des tests manuels scriptés, moins adaptée à un service permanent.
- Ne pas mélanger les trois voies dans un même pipeline sans raison : une seule voie, une seule journalisation, un seul compteur.
- Quelle que soit la voie, les règles commerciales du plan s'appliquent : automatiser ne transforme pas un usage personnel gratuit en usage commercial licite.

## Conformité et limites
- Respecter CGU, droit commercial du plan, filigrane éventuel et limites de modèles ; l'API n'est pas un contournement.
- Ne pas automatiser de faux engagement, de génération de masse trompeuse ou de contenus imitant une marque tierce.
- Les images produits envoyées à un service hébergé quittent la machine : vérifier ce que les conditions disent de leur conservation avant d'envoyer des visuels clients sensibles.
- Pour des produits dont le motif ou la forme ne doivent pas être déformés (tissus Kanvo/Indigo, pâtisseries), valider la fidélité sur échantillon avant tout lot.
- Aucun prix produit, tarif ou quantité ne doit être injecté dans un prompt ou un gabarit s'il n'a pas été fourni et confirmé.

## Plan de validation avant production
1. Documentation officielle relue et datée : voies disponibles, authentification AK/SK, quota, facturation.
2. Accord explicite obtenu pour compte, clé, installation éventuelle et plafond de dépense.
3. Mode simulation exécuté sur le lot complet, journal relu, coût prévu approuvé.
4. Un appel réel unique, rendu contrôlé image par image, débit rapproché du journal.
5. Petit lot borné, taux de reprises mesuré, coût par vidéo gardée calculé sur données réelles.
6. Seulement ensuite, lot de production avec seuils d'alerte et arrêt automatique actifs.

## Livrable attendu de cette skill
- Une note d'intégration : voie choisie et pourquoi, architecture, gestion AK/SK, garde-fous quota/budget, journalisation.
- La liste exacte des gestes bloqués en attente d'accord : compte développeur, génération de clés, installation, premier appel facturé.
- Aucun secret, aucun endpoint inventé, aucun tarif API supposé dans le livrable.
- Le repli gratuit licite si l'accord ou le budget manque : production locale et chaîne hébergée sans filigrane.
