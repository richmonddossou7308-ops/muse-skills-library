---
name: evaluation-dock-windows-payant-widgets-comptes
description: Évaluer un dock/barre des tâches Windows payant et fermé à widgets vivants connectés à des comptes (consommation Claude/ChatGPT, revenus Stripe/Polar, calendrier, mail) comme Lumabar : prix et licence par PC, lecture de la connexion existante vs clé collée, stockage local des secrets, signature Authenticode vs clé de mise à jour, continuité si le produit est vendu, alternatives gratuites libres. Use when the user sends a paid Windows dock/widget-bar product or asks whether to buy one. Not for free open-source overlays (personnalisation-windows-reversible-sans-injection), not for debloat (optimisation-windows-prudente), never buy, create an account, or paste an API key/session cookie to test.
---

# Évaluer un dock Windows payant à widgets de comptes

Skill originale. Contexte déclencheur : Lumabar
(lumabar.xyz), vérifié le 15 déc. 2026 : dock Windows
10/11 fermé, développeur solo (@kenzo_solo), 5,99 USD
une fois (prix de lancement, 15,99 barré), licence à vie
mises à jour incluses, **une clé = un PC**, remboursement
14 jours via Polar, aucun essai gratuit documenté,
100+ widgets annoncés, sans droits admin, barre des
tâches masquée puis restaurée à la fermeture, aucun
compte/serveur/télémétrie annoncés. Versions très
fréquentes (1.2.37 le 14 déc. 2026), produit lancé début
oct. 2026, avis affichés sur le site (4,9/38 notes) —
témoignages choisis par le vendeur, pas un audit.

## Le point décisif : comment le widget lit le compte

Classer chaque widget connecté dans une des trois cases,
et ne jamais les confondre :

1. **Clé en lecture seule créée par l'utilisateur** dans
   le tableau de bord du service, collée dans l'outil :
   acceptable si la portée est réellement limitée,
   révocable, et si le stockage local est documenté
   (chiffrement DPAPI ou équivalent, pas un fichier texte).
   « Stockée sur ce PC » sans détail de chiffrement =
   non prouvé.
2. **Lecture de la connexion existante** (« read your own
   sign-in, read-only ») : l'outil réutilise la session
   déjà ouverte (jetons locaux d'une app CLI, cookies du
   navigateur ou équivalent). C'est la case la plus
   sensible : un jeton de session vaut souvent le compte
   entier, pas une portée lecture seule, et le mécanisme
   exact est rarement documenté. Dans un binaire fermé,
   impossible de vérifier où le jeton transite. Règle :
   ne jamais activer ces tuiles sur un compte important
   sans documentation précise du mécanisme, et préférer
   consulter la consommation dans l'app officielle.
3. **Lien secret collé** (URL iCal privée, webhook) :
   même traitement qu'un mot de passe ; vérifier la
   fréquence de lecture et la révocation côté service.

Questions à poser avant tout achat : mécanisme exact par
service, chiffrement au repos, journaux locaux (un log
peut contenir des titres de fenêtres ou des erreurs avec
jetons), envois de feedback (captures, CPU/RAM, chemins),
et ce qui part lors du contrôle de licence.

## Signature : ne pas confondre les deux

- **Clé de mise à jour de l'éditeur** : prouve que la
  mise à jour vient de la même clé que l'installation
  initiale. Ne prouve ni l'identité, ni l'innocuité.
- **Signature Authenticode Windows** (certificat OV/EV,
  idéalement via SignPath ou équivalent) : réduit les
  alertes SmartScreen et rattache un éditeur vérifié.
- Si seule la première est documentée, traiter le
  binaire comme non prouvé signé Authenticode :
  SmartScreen possible, source officielle uniquement,
  jamais désactiver Defender pour forcer.

## Modèle commercial et continuité

- Achat unique « à vie » d'un développeur solo : la vie
  promise est celle du produit, pas de l'acheteur.
  Vérifier les signaux de continuité : cadence réelle
  des versions, changelog public, produit mis en vente
  (marketplaces de revente de SaaS), dépendance à des
  API tierces non officielles qui peuvent casser à
  chaque changement du fournisseur (limites IA lues via
  session : fragiles par nature).
- Une licence par PC, réactivation même PC : noter ce
  qui se passe en cas de changement de carte mère/PC.
- Remboursement court (14 jours) sans essai gratuit :
  le test réel se fait après paiement ; décider avant
  si le prix vaut ce risque, jamais acheter « pour voir »
  sans accord explicite du propriétaire du compte.
- Prix de lancement barré permanent : comparer au prix
  réellement payé, pas à l'ancre marketing.

## Stabilité d'un remplacement de barre des tâches

- Masquer la barre native sans modifier Windows est le
  modèle le plus sûr ; prouver le retour à l'état
  initial à la fermeture, au crash et après redémarrage.
- Tester : plein écran jeu/vidéo, multi-écrans,
  échelle 125/150 %, touche Windows et menu Démarrer,
  notifications, applications en administrateur,
  après chaque grosse mise à jour Windows.
- Mesurer CPU/GPU au repos : un effet verre « vivant »
  qui redessine en continu coûte batterie et chaleur
  sur un portable modeste ; exiger un mode statique.
- Fonctions qui élargissent la surface : contrôle vocal,
  transfert de fichiers téléphone en Wi-Fi, mot de passe
  Wi-Fi affiché, historique du presse-papiers, nettoyage
  de fichiers temporaires. Activer une par une, ou pas.

## Alternatives gratuites à comparer avant de payer

- Natif Windows 11 : barre des tâches, widgets, Snap,
  PowerToys (Microsoft, open source) pour lanceur et
  utilitaires — zéro risque de compte.
- Rainmeter (GPL v2) : widgets bureau, skins à
  configurer, aucun compte requis pour l'horloge,
  le système et la musique.
- TranslucentTB (GPL-3.0, Microsoft Store) : seulement
  la transparence de la barre, un seul travail.
- Windhawk (GPL-3.0) : mods du shell par injection —
  puissant mais catégorie de risque supérieure, à
  réserver aux mods relus, un à la fois.
- Dock gratuit/open source annoncé (catégorie FluidWin,
  verdict dans son propre chantier) : comparer licence,
  code public et réversibilité, pas seulement l'esthétique.
- Revérifier licence et version de chaque alternative
  au moment de recommander ; ne pas recopier un comparatif.

## Verdict type

Acheter seulement si : le besoin est l'esthétique prête
à l'emploi sans configuration, le prix unique est
accepté en connaissance de cause, les tuiles « lecture
de connexion » restent désactivées sur les comptes
importants, et l'alternative gratuite a été essayée ou
écartée pour une raison précise. Sinon, natif +
Rainmeter/TranslucentTB couvre l'essentiel à 0 F.

## Voisines

- `personnalisation-windows-reversible-sans-injection` :
  overlays gratuits/open source, hooks, sortie d'urgence.
- `optimisation-windows-prudente` : performance/services.
- `liquid-glass-design` : esthétique verre pour sites/apps.
- `securite-vpn-offres-gratuites-verification` : offres
  gratuites trop belles, même réflexe de vérification.
