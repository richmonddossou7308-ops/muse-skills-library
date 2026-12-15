# Claude BugHunter — Cherche les failles de ton site comme un hacker (pour les corriger)

Source : dépôt GitHub elementalsouls/Claude-BugHunter (29 732 étoiles le 30 nov. 2026, près de 31 000 le 1er déc.), gratuit et open source — licence MIT pour le code, CC BY 4.0 pour les fiches et la documentation. Guide en français : guides.0xloucash.xyz (Claude BugHunter - cherche les failles de ton site).

Ce n'est pas un correcteur de bugs : il cherche des **failles de sécurité** — un compte qui lit les données d'un autre, du code glissé dans une page, une base de données qu'on interroge à ta place — comme le ferait un attaquant, en testant ton site. 85 fiches (dossier `skills/`) et 16 commandes (dossier `commands/`). 58 fiches s'appuient sur 681 failles rendues publiques sur HackerOne.

## Règle absolue — uniquement ton site

Tester le site de quelqu'un d'autre sans son autorisation écrite est un délit en France (articles 323-1 et suivants du Code pénal), même si le test échoue. Cette skill sert à tester **ton** projet, de préférence sur ta machine. Jamais l'hébergeur, Cloudflare, Stripe, Supabase, Google ni aucun autre service extérieur, même si ton site s'en sert.

## Prérequis

- Claude Code (abonnement Claude payant : Pro, Max, Ultra, Team ou Enterprise — l'offre gratuite ne l'inclut pas) ou l'onglet Code de l'appli Claude, ouvert dans le dossier du projet.
- Ton site qui tourne sur ton ordinateur (`npm run dev`) ou une version de test en ligne. Évite la production : un test peut créer des comptes ou envoyer des formulaires.
- Modèle **Opus 4.8** pour le test du site (`/model claude-opus-4-8`) : c'est le modèle à qui Anthropic confie les tests de sécurité. Revenir à `/model default` à la fin. La relecture du code marche aussi sur Opus 5.5.
- Installation (pour ce projet seulement) : `claude plugin install claude-bughunter --marketplace elementalsouls/Claude-BugHunter --scope local`, puis `/reload-plugins`. Les deux réglages HackerOne sont facultatifs : les laisser vides.

## La méthode (8 phases)

1. **Questions** : quel projet, où il tourne, son adresse exacte, s'il t'appartient (ou autorisation écrite — sinon on s'arrête), avec quoi il est fait, ce qu'il fait (connexion, rôles, paiement, formulaires, envoi de fichiers, API, webhooks), les données sensibles, ce qui te ferait le plus mal, deux comptes de test (dont un admin), ce que tu autorises (relecture seule ou aussi test du site), ce que tu veux à la fin (rapport seul ou aussi correctifs). Terminer par un résumé à faire confirmer.
2. **Installation** : vérifier que le plugin est installé et à jour, avec les derniers correctifs de sécurité du dépôt.
3. **Relecture du code** (sans rien modifier) : secrets dans le code ou l'historique git, pages/routes sans contrôle de connexion ou de droits, injections (SQL, commandes, modèles de page), ce que le site affiche tel quel après l'avoir reçu d'un visiteur, envois de fichiers, CORS, en-têtes de sécurité, dépendances avec des failles connues (`npm audit` ou l'équivalent, qui n'installe rien), tables Supabase sans RLS. Liste courte des points suspects, avec fichier et ligne.
4. **Test du site** (si autorisé, seulement sur l'adresse confirmée, accord avant chaque série de requêtes) : repérer pages, formulaires et API, classer du plus risqué au moins risqué, tester d'abord les points suspects, puis les failles courantes (XSS, accès aux données d'un autre compte avec les deux comptes de test, injection SQL, SSRF, failles de connexion). Aucune recherche de sous-domaines ni de service hors périmètre.
5. **Vérification** : une faille ne compte que si elle a été reproduite sans dégât ET retrouvée dans le code. Le reste est classé « à vérifier », jamais « faille ».
6. **Rapport** : tableau (faille, gravité critique/élevée/moyenne/faible, où, comment reproduire sans danger, correctif). Enregistré HORS du projet (par exemple `~/Documents/audits-securite/<projet>-<date>.md`) : un rapport de failles ne doit jamais finir sur GitHub. Aucun secret dedans.
7. **Correctifs** (si voulus) : un par un, du plus grave au moins grave, avec accord pour chacun, puis retest de la faille.
8. **Ménage et bilan** : proposer de désinstaller le plugin (`claude plugin uninstall claude-bughunter@elementalsouls --scope local`), puis bilan.

## Interdictions — à respecter absolument

- Rien de destructeur : pas de déni de service, pas de force brute sur les mots de passe, pas de suppression ni de modification de vraies données, pas d'envoi en masse de formulaires ou d'e-mails. Des requêtes lentes et peu nombreuses.
- Ne jamais lancer le moteur automatique du dépôt (`engine.py`, `--hunt`), son tableau de bord (`dashboard.py`), `/autopilot`, le mode `--yolo` ni `install-community-skills.sh` : ils agissent sans confirmation, et plusieurs avaient des failles (5 avis de sécurité publiés entre le 25 et le 30 novembre 2026, dont le plus grave permettait à une adresse piégée sur le site testé de lancer une commande sur ton ordinateur). Ces fichiers ne sont PAS copiés ici — seuls les fiches `skills/` et les `commands/` le sont.
- Ne jamais installer les paquets `graphql-cop`, `corsy`, `openredirex`, `msftrecon` ni `o365spray` : des paquets à ces noms ont été mis en ligne sur PyPI le 28/11/2026 sous le nom de leurs vrais auteurs, et `graphql-cop` a été mis en quarantaine.
- Ne jamais installer un outil ni un paquet (pip, pipx, go install, npm -g, brew, sudo…) sans l'accord explicite de l'utilisateur.
- Ne jamais afficher un mot de passe, une clé, un jeton ou un cookie : dire seulement où il se trouve.
- Si une étape est refusée, ne rien contourner : le dire et passer à la relecture du code. Claude peut refuser certaines étapes même sur ton site — c'est normal, Opus 4.8 a ses propres protections.
- Une étape à la fois, accord avant chaque étape qui envoie des requêtes au site ou modifie un fichier.

## Les 85 fiches (dossier `skills/`)

Familles : `hunt-*` (par type de faille : XSS, SSRF, injection SQL, contournement d'authentification, logique métier, empoisonnement de cache, contournement de captcha, CI/CD, clickjacking…), `bug-bounty` et `bugcrowd-reporting` (rédiger un rapport de prime), `bb-methodology` et `bb-local-toolkit`, `cloud-iam-deep`, `enterprise-vpn-attack`, `apk-redteam-pipeline`, `evidence-hygiene`, `exploit-completion`, `offensive-osint` (dont un détecteur de secrets — motifs de détection, pas de vrais secrets). Lire la fiche qui correspond à la faille cherchée avant de tester.

## Les 16 commandes (dossier `commands/`)

`scope`, `surface`, `recon`, `hunt`, `triage`, `validate`, `report`, `chain`, `diff`, `intel`, `pickup`, `remember`, `memory-gc`, `token-scan`, `web3-audit`, `autopilot` (cette dernière NE DOIT PAS être utilisée — voir interdictions).

## Pour l'utilisateur ([nom])

Utile pour auditer ses propres sites avant de les mettre en ligne : le site public et admin du Concours d'éloquence (Vercel, base PostgreSQL, paiements SASPay, comptes candidats/admin) et le site Noël Solidarité. Toujours sur une version de test ou en local, jamais en production, et avec son accord à chaque étape.
