# BLA anti-copie — Mets un piège dans ton appli avant de publier

Source : guide System IA n° 269 « Mets un piège dans ton appli. » (Théo Herbette, vérifié le 8 déc. 2026). Outil : **BLA** (package `bla-agents`, GitHub qybaihe/bla, licence MIT, gratuit).

Utilise cette skill pour protéger un site web publié contre la copie par des IA : BLA glisse de fausses clés et du faux code — des leurres inertes — dans la version **compilée** de l'appli, sans rien changer pour les vrais utilisateurs. Les leurres ne se révèlent qu'à une IA qui essaie de lire et comprendre le code. BLA ne travaille pas sur le code source, mais sur les fichiers déjà compilés par le build.

## Prérequis

- Node.js 22.23.4+ (ou 24+), gratuit. BLA se lance avec `npx`, rien à installer à l'avance.
- Un projet déjà compilé.

## Les 5 étapes

1. Lance ton build normal : `npm run build`
2. Aperçu sans rien écrire — `--dry-run` montre les fichiers que BLA repère : `npx -y bla-agents@3.8.3 harden . --dry-run`
3. Génère la version durcie à côté, dans `.bla-hardened/` (rien n'est encore livré) : `npx -y bla-agents@3.8.3 harden .`
4. Remplace la version publiée — `--apply` remplace les fichiers de build par la version avec leurres, sans jamais toucher le code source : `npx -y bla-agents@3.8.3 harden . --apply`
5. Teste comme un client : l'appli doit se comporter exactement pareil. Si quelque chose casse, retour arrière : `npx -y bla-agents@3.8.3 harden . --restore`

La version `3.8.3` est celle vérifiée le 8 déc. 2026 — elle peut avoir changé depuis, vérifie avant d'utiliser.

## La règle de sécurité absolue

Ne jamais mettre une vraie clé secrète dans le code qui part dans le navigateur. BLA ne chiffre rien et ne garantit pas le secret face à quelqu'un de déterminé : les clés d'API privées et les clés de signature restent côté serveur. Directement applicable à tes sites : la clé SASPay reste dans les variables d'environnement Vercel, jamais dans le code front.

## Périmètre

N'utiliser BLA que sur un logiciel que tu possèdes ou que tu es autorisé à modifier et distribuer. Jamais sur le site de quelqu'un d'autre. Les leurres sont inertes pendant l'usage normal (aucune commande destructrice, aucun appel réseau caché), mais fais tes propres tests avant de publier.

## Limites honnêtes

- BLA ne chiffre rien, ne garantit pas le secret face à quelqu'un de déterminé. Ne pas le présenter comme une protection absolue contre la copie.
- Les multiplicateurs de tokens cités dans le guide sont des estimations modélisées par l'auteur, pas des factures mesurées chez de vrais attaquants.
- BLA est gratuit et open source (MIT) — ne pas inventer de tarif.

## Application pour toi

À appliquer avant chaque déploiement Vercel de tes sites (concours d'éloquence, Noël Solidarité), après vérification que le site fonctionne pareil pour un visiteur. Le sujet fait aussi un bon reel (« Mets un piège dans ton appli »).
