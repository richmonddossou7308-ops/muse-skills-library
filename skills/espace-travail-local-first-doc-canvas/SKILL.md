---
name: espace-travail-local-first-doc-canvas
description: Évaluer et organiser un espace de travail local-first combinant documents, tableau blanc infini et tables (type AFFiNE, alternative à Notion et Miro), avec licence par composant, export sans verrouillage et auto-hébergement prudent. Use when: choisir ou migrer vers AFFiNE/AppFlowy, vérifier licence MIT/EE/MPL d'un backend, décider local vs cloud vs auto-hébergé, importer Notion/Markdown, exporter Markdown/HTML/PDF, ou brancher une IA BYOK sans exposer ses notes. Not for: automatiser Notion lui-même (notion-automation, notion-knowledge-capture), notes Markdown en fichiers plats type Obsidian (obsidian-markdown, obsidian-brain), SOP/runbooks d'entreprise (knowledge-ops), ni dessiner un whiteboard d'animation vidéo (whiteboard-animation).
---

# Espace de travail local-first document + canvas — évaluation et usage prudent

## Principe
« Local-first » et « open source » sont deux promesses différentes. La première dit où vivent les données et si l'app marche hors ligne ; la seconde dit ce que la licence autorise, composant par composant. Un éditeur MIT peut coexister avec un backend source-available sous licence entreprise : lire la licence de la version exacte qu'on déploie, pas le badge marketing.

## Vérifier avant d'adopter
1. **Licence par composant** : racine du dépôt, dossiers backend/native, éditeur, clients. Noter ce qui est MIT/Apache/MPL et ce qui exige un abonnement en production. « Gratuit à auto-héberger » dans un README ne remplace pas le texte de licence du serveur.
2. **Maturité** : étoiles, rythme de releases, version stable vs canary/beta, âge du projet, taille de l'équipe. Une version 0.x active convient à un usage personnel testé, pas à une dépendance critique sans sauvegarde.
3. **Modèle gratuit/payant** : limites réelles du gratuit (stockage cloud, taille de fichier, membres par workspace, historique de versions, appareils), ce que Pro/Team débloquent, et si l'IA est un add-on séparé. Ne jamais supposer l'IA incluse.
4. **Plateformes** : desktop complet vs mobile de capture ; vérifier que le mode canvas/tableau blanc existe là où on travaille vraiment.

## Local-first réel : les questions qui comptent
- **Hors ligne** : l'app desktop ouvre, édite et enregistre sans compte ni réseau ? Tester en mode avion sur une copie.
- **Format de données** : fichiers plats lisibles (Markdown) ou base interne CRDT/base de données ? Un format interne n'est pas un verrouillage si l'export est complet et testé, mais ce n'est pas la même portabilité qu'un dossier de .md.
- **Export** : Markdown, HTML, PDF par document ; export du workspace entier ? Les pièces jointes, tables et canvas survivent-ils ? Faire un export réel et le rouvrir ailleurs avant de migrer quoi que ce soit d'important.
- **Synchronisation** : cloud de l'éditeur, serveur auto-hébergé, ou aucun. La sync temps réel (CRDT) fusionne les éditions, elle ne chiffre pas de bout en bout par défaut : qui opère le serveur peut techniquement lire les données synchronisées. Ne pas promettre un chiffrement E2E non documenté.
- **Sauvegarde** : copie du dossier local ou dump de la base + fichiers uploadés + configuration, avec restauration testée. Un workspace local unique sans copie est un point de défaillance unique.

## Migration sans verrouillage
1. Garder la source intacte (Notion, Markdown, Drive) jusqu'à vérification complète de la copie migrée.
2. Importer petit d'abord : une page, une table, un canvas avec images. Vérifier liens, pièces jointes, types de colonnes, relations entre tables (souvent perdues ou aplaties à l'import).
3. Connaître les limites de l'importeur (taille de ZIP, nombre de fichiers/documents, importeur marqué expérimental) avant un gros workspace.
4. Après migration, refaire un export de sortie et le contrôler : c'est la preuve de réversibilité, pas la promesse du site.
5. Pour des notes de cours ou de projet à longue durée de vie, conserver un miroir Markdown des documents critiques : le canvas sert à penser, le Markdown sert à durer.

## Auto-hébergement : faisabilité honnête
- Lire les exigences officielles : conteneurs (app + PostgreSQL + Redis type), RAM de base et RAM pour gros documents, cœurs CPU, disque, HTTPS et nom de domaine pour un usage réel.
- Compter le coût complet : VPS mensuel, sauvegardes, mises à jour, supervision. Un serveur « gratuit » sur une machine partagée déjà saturée n'est pas gratuit en fiabilité.
- Vérifier la limite de sièges de l'édition communautaire et ce que le palier Team auto-hébergé ajoute (admins multiples, support, sièges).
- Ne pas exposer le port applicatif sans reverse-proxy HTTPS ; ne jamais publier le port de la base de données ; changer tout secret par défaut.
- Tester la restauration avant d'y mettre des données uniques.

## IA intégrée et données
- L'IA d'un workspace envoie le contenu sélectionné à un fournisseur tiers (ou à la clé BYOK de l'utilisateur) : ce n'est plus du local-first pour ce contenu-là.
- Vérifier : fournisseur nommé dans la politique de confidentialité, entraînement sur les données oui/non, rétention, add-on payant ou crédits, possibilité de désactiver l'IA par workspace/serveur.
- BYOK : la clé appartient à l'utilisateur, se saisit dans les réglages du workspace ou un coffre, jamais dans un chat ; révoquer la clé coupe l'accès.
- Ne jamais envoyer à l'IA : mots de passe, clés, données clients sensibles, documents d'identité. Résumer d'abord, anonymiser ensuite, envoyer en dernier.

## Choisir selon l'usage
- **Notes de cours / savoir personnel** : local illimité gratuit suffit souvent ; le canvas aide schémas et révisions, le miroir Markdown protège la durée.
- **Organisation de projets solo** : tables + docs + canvas dans une app évitent trois outils ; vérifier que les vues table/Kanban couvrent le besoin réel avant de quitter un tableur.
- **Tableaux de bord d'activité** : un workspace de notes n'est pas une source de vérité chiffrée ; les chiffres vivent dans l'outil métier, le workspace garde liens, décisions et journal.
- **Collaboration** : gratuit limité en membres ; au-delà, comparer cloud payant et auto-hébergé en coût total, pas en prix affiché seul.
- **Alternatives à distinguer** : fichiers Markdown plats (portabilité maximale, canvas plus faible), clones Notion orientés bases de données, outliners graphe. Choisir selon le format de sortie qu'on veut garder, pas selon la démo.

## Pièges fréquents
- Croire « MIT » sur tout le produit alors que le backend est sous licence entreprise.
- Confondre sync temps réel et chiffrement de bout en bout.
- Migrer tout un workspace sans export de retour testé.
- Activer l'IA cloud sur des notes sensibles en pensant « c'est local ».
- Auto-héberger sans sauvegarde ni HTTPS, puis découvrir la limite de sièges.
- Payer un plan « à vie » élevé pour un outil 0.x avant un mois d'usage réel gratuit.

## Journal de décision à conserver
- Date, version exacte évaluée et liens des licences lues.
- Limites du plan gratuit au jour de l'évaluation, prix des paliers payants et de l'add-on IA.
- Résultat du test d'export de sortie : formats, pièces jointes, tables, canvas.
- Choix local, cloud ou auto-hébergé, avec coût mensuel total estimé.
- Fournisseur IA activé ou désactivé, et quelles données peuvent lui être envoyées.
- Date de la dernière sauvegarde restaurée avec succès.

## Critères de réussite
Licence de chaque composant lue et notée ; limites du gratuit connues ; export de sortie réel rouvert ailleurs ; sauvegarde restaurée une fois ; IA comprise (fournisseur, coût, données envoyées) ou désactivée ; coût total cloud vs auto-hébergé comparé ; décision réversible sans perte des documents critiques.
