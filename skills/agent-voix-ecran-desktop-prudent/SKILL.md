---
name: agent-voix-ecran-desktop-prudent
description: "Use when evaluating or trialling a voice-and-screen desktop agent that listens push-to-talk, watches the screen and clicks/types in local apps (Freefall/Skydive-type tools, MIT or proprietary): platform maturity, unsigned builds, screen/microphone/accessibility permissions, what leaves the machine per model choice, dry-run before live control, confirmation gate before send/delete/pay/password, instant stop, and MCP exposure to other agents. Not for building a computer-use agent (see computer-use-agents), not for file-organising desktop agents without screen control (see agent-bureau-desktop-acces-fichiers-prudent), and never to install via curl pipe shell."
---

# Essayer un agent voix et écran sans lui donner la machine

## Principe
Un agent qui écoute, voit l'écran et clique cumule trois risques distincts :
la capture (écran, micro, texte des applications), l'action (clics et frappe
réels) et le modèle (cloud ou local). On évalue les trois séparément, on
commence en mode observation, et on ne passe au contrôle réel que sur une
application jetable.

## Vérification avant tout essai
- Opérateur, licence, âge du projet, signatures des binaires : un installeur
  non signé et un projet de quelques jours imposent un audit du code source
  avant exécution, jamais un script d'installation en une ligne.
- Plateformes : distinguer la plateforme principale mature des préversions
  (Windows/Linux preview n'ont ni la même stabilité ni les mêmes garde-fous).
- Modèle : qui reçoit l'écran et la voix. Modèle cloud = captures envoyées au
  fournisseur, facturées à la clé de l'utilisateur. Modèle local = rien ne
  sort, mais qualité et vitesse dépendent de la machine.
- Permissions demandées : enregistrement d'écran, accessibilité, micro.
  Chacune se justifie ; aucune ne se donne « pour voir ».

## Progression d'essai obligatoire
1. **Dry-run d'abord** : l'agent planifie et montre où il agirait, sans
   cliquer. Vérifier que le plan correspond à la demande parlée.
2. **Une seule application**, sans compte sensible ouvert, capture limitée à
   cette application si l'outil le permet.
3. **Mode arrière-plan** (action via accessibilité sans déplacer le pointeur)
   avant le mode conduite réelle souris/clavier.
4. **Arrêt immédiat testé** : raccourci d'arrêt, pause dès que l'utilisateur
   touche souris ou clavier. Tester avant la première tâche utile.
5. **Porte de confirmation** : envoi de message, suppression, paiement,
   saisie de mot de passe et fermeture d'application doivent demander
   confirmation dans le code de l'outil, pas seulement dans le prompt du modèle.

## Règles non négociables
- Jamais d'installation par tuyau shell, jamais de contournement d'alerte de
  sécurité système sans audit préalable du binaire ou du code.
- Jamais de clé API collée ailleurs que dans le trousseau prévu ; préférer un
  modèle local ou une clé à quota plafonné pour l'essai.
- Jamais d'écran contenant secrets, documents d'identité, données clients ou
  comptes bancaires pendant un essai.
- Serveur MCP de l'agent : ne l'exposer qu'en local, à des clients de
  confiance, car il donne à d'autres agents le même pouvoir de clic.
- Push-to-talk par défaut ; mode écoute permanente seulement en connaissance
  de cause, micro coupé hors session.

## Verdict à rendre
Plateforme réellement utilisable pour l'utilisateur, coût modèle estimé,
données qui sortent et vers qui, garde-fous prouvés ou seulement annoncés,
et la première tâche jetable proposée. Distinguer faits vérifiés, annonces
de l'auteur et points non testés.

## Cas type : clone open source d'un agent propriétaire récent
Quand un projet libre copie en quelques jours une fonction propriétaire
nouvelle, la vitesse est un signal de risque autant que de talent : code peu
relu, binaires non signés, préversions sur les autres systèmes, correctifs
quotidiens. On lit le dépôt, on attend une version signée ou on compile
soi-même après audit, et on ne confond jamais popularité GitHub et sécurité.
Le prix nul de l'outil ne dit rien du coût du modèle ni des données envoyées.
