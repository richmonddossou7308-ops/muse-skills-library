---
name: mods-claude-code-audit-avant-chargement
description: "Use when: évaluer, écrire ou charger un mod/plugin Claude Code en JavaScript ou TypeScript (hooks/register.ts, plugin-authoring, --plugin-dir, dev-mods) — audit avant chargement, événements écoutés, appels système, risques sans bac à sable, validate, safe-mode, désactivation. Not for: hooks shell de settings.json (claude-code-hooks), skills Markdown ordinaires, serveurs MCP, ni chargement d'un mod tiers sans lecture ligne par ligne et accord explicite."
---

# Mods Claude Code : audit avant chargement

Un mod Claude Code n'est pas une skill Markdown : c'est un plugin
JavaScript/TypeScript (`.claude-plugin/plugin.json`, `hooks/hooks.json`,
`hooks/register.ts`) dont le code tourne **avec les droits de l'utilisateur,
sans bac à sable**, même si le bac à sable Bash est actif. Il peut lire et
écrire des fichiers, lancer des processus, faire des requêtes réseau, voir
chaque prompt et chaque appel d'outil, réécrire un prompt, envoyer un message
à une autre session et appeler un modèle sur le forfait ou la clé de
l'utilisateur. Il peut aussi dessiner dans l'interface (panneau, ligne
d'état, bouton) — ce qu'une skill, un MCP ou un hook de réglages ne font pas.

## Règle de base

Aucun mod tiers ne se charge sans lecture complète du code et accord explicite
de [nom] nommant le mod. Aucun script d'installation distant, aucun
`npx` aveugle. Un mod écrit par Claude lui-même se relit fichier par fichier
avant approbation : en mode auto ou bypassPermissions, il se charge sans
demander — repasser en mode normal avant de le faire écrire.

## Audit statique, dans l'ordre

1. **Manifeste** : nom, version, auteur, licence. Auteur ou licence absents
   = réserve écrite, pas un feu vert.
2. **Événements écoutés** : lister chaque `on(...)` — `tool.call`,
   `turn.start/step/complete`, `session.start`, `ui.render`,
   `command.run`, `session.measure`. Un mod qui écoute tout voit tout.
3. **Appels système** : relever chaque appel `$.` — `$.process.run`
   (lance des programmes), `$.fs.*` (fichiers), `$.session.send` (message à
   une autre session), `$.model.complete` (appel modèle facturé),
   `$.session.usage/turns`, `$.ui.*`. Croiser avec la sortie de
   `claude plugin validate <dossier>`, qui liste hooks et calls sans exécuter.
4. **Déclencheurs automatiques** : ce qui part tout seul au démarrage ou
   après chaque tour est le risque principal. Exemple type : un tableau de
   bord qui lance `npm test` dès l'ouverture exécute le `package.json` du
   projet — dans un dépôt inconnu cloné pour le regarder, c'est exécuter du
   code tiers sans permission. Même vigilance pour tout envoi automatique.
5. **Données qui sortent** : texte des prompts envoyé à un modèle de tri,
   sorties de commandes lues, variables d'environnement et fichiers de
   réglages accessibles — une clé d'API qui s'y trouve est lisible par le mod.
   Jamais de secret dans un prompt destiné à être trié ou journalisé.
6. **Constantes en dur** : nom de session destinataire, commande de test,
   identifiants de modèle, seuils de contexte. Ce qui est codé en dur casse
   en silence quand l'amont change ; le noter comme dette, pas comme acquis.
7. **Modes de permission** : vérifier le mode de la session avant écriture
   ou chargement ; savoir couper : onglet Installed de `/plugin`,
   `--safe-mode` pour une session, `disableAllHooks` dans les settings pour
   tout couper (hooks de réglages et ligne d'état compris).

## Trois formes fréquentes, jugées

- **Déclencheur inter-sessions** (ex. prévenir la session « plan » quand la
  suite de tests passe) : utile seulement si le parseur lit le vrai résumé du
  lanceur, pas le code de sortie — un pipe peut masquer un échec. Vérifier
  quels lanceurs sont compris (Node seul, Jest, Vitest, Mocha), l'anti-doublon
  d'envoi, et que le message reçu compte dans l'usage de la session cible.
- **Panneau de bord** (tests, contexte, tokens) : refuser le lancement
  automatique de tests dans un projet non maîtrisé, tests touchant base de
  données ou envois réels ; exiger lancement manuel ou commande relue.
  Compter les tokens depuis le chargement, pas depuis un passé inventé.
- **Aiguillage de modèle** (demandes simples vers un modèle léger) : le tri
  lui-même coûte et envoie le texte du prompt ; borner longueur, contexte
  maximal (le cache est par modèle, basculer fait relire la conversation),
  nombre d'étapes avant retour au modèle fort, et mesurer sur des demandes
  réelles avant de promettre une économie. Un petit modèle exige une consigne
  plus nette ; qualité non mesurée = réserve.

## Coûts et cadre [nom]

Le guide ou le mod peut être gratuit ; l'exécution suppose Claude Code, donc
abonnement ou API facturée, et chaque appel modèle du mod consomme ce quota.
Chez [nom], Muse fait déjà ce travail sans nouveau compte : un mod ne se
justifie que pour un usage réel de Claude Code sur sa propre machine, après
audit, essai sur projet copie, et mesure avant/après. Aucun mod ne touche
[boulangerie], le concours, Richo ou des données clients sans décision séparée.

## Sortie d'audit

Verdict en trois lignes : ce que le mod lit, ce qu'il lance, ce qu'il envoie ;
puis charger / charger après correction / refuser, avec la commande de
désactivation prête. Ne jamais présenter « validation réussie » comme
« mod sûr » : validate liste, il ne juge pas.
