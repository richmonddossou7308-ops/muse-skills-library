# Harnais Claude — 6 étapes pour un Claude plus fiable

Source : guide Loucash « Le harnais de Claude : 6 étapes pour un Claude plus fiable » (guides.0xloucash.xyz, lu déc. 2026), d'après la revue de Marmelab, « The state of AI harness engineering 2026 ».

**Méthode pensée pour Claude Code (payant), pas pour Muse.** Tu utilises Muse : les fichiers CLAUDE.md, les hooks et les MCP de Claude Code ne sont pas ceux de Muse. Les principes se transfèrent, l'outillage ne se transfère pas tel quel — ne pas prétendre que la méthode s'installe dans Muse en l'état. Le prompt d'installation et ses commandes ne sont **pas reproduits** ici — la méthode est résumée seulement.

## L'idée du harnais

Le même modèle d'IA peut réussir beaucoup plus de tâches selon ce qu'il y a autour de lui — son « harnais » : ses instructions, ses outils et ses garde-fous. L'université de Toronto l'a mesuré : avec le même Claude, sur 50 vraies tâches d'appli iPhone, un logiciel en réussit 12 %, un autre 2 %. Le « 6 fois » compare des logiciels autour du même modèle (6 tâches réussies contre 1), pas les 6 étapes — personne n'a mesuré que les 6 étapes rendent Claude 6 fois plus fort. Ne pas promettre un gain chiffré.

## Étape 1 — Chaque correction devient une règle

Claude ne se souvient de rien d'une conversation à l'autre : il relit seulement ses fichiers au démarrage. Une correction non écrite est perdue. Chaque règle courte, avec l'incident qui l'a créée et sa date. Preuve citée : LangChain a fait analyser ses échecs et corrigé son harnais, sans changer de modèle — de 52,8 % à 66,5 % de réussite, du top 30 au top 5. **C'est exactement ce que tu fais déjà** : tes corrections répétées sont devenues des règles écrites et datées (720p jamais HD, pas de filigrane, [nom] imberbe, voix synchronisée aux images, ne jamais payer sans accord, ne rien publier sans validation).

## Étape 2 — Faire le tri dans ses règles

Le fichier d'instructions est relu au début de chaque conversation et reste chargé jusqu'au bout. Une règle qui ne sert à rien dilue celles qui comptent. Le test : si on ne peut pas citer une fois où elle a servi, elle part. Exception : une règle de sécurité rare mais grave — elle ne part pas, elle se verrouille (étape 5). S'applique à tes fichiers de mémoire et de règles qui grossissent. Preuve citée : selon l'ETH Zurich, les fichiers d'instructions n'améliorent en général pas la réussite et coûtent plus de 20 % de plus.

## Étape 3 — Un fichier d'instructions court, comme une table des matières

Une centaine de lignes au plus. Le détail part dans des fichiers à part ou dans des skills, ouverts seulement au besoin. Attention : un import `@fichier` ne fait pas gagner de place, il charge quand même tout. Preuve citée : face à 500 consignes, le meilleur des 20 modèles testés n'en respecte que 68 % (IFScale) ; OpenAI a remplacé son énorme fichier d'instructions par une centaine de lignes qui servent de carte. Tes règles durables tiennent déjà en une page courte, le détail vivant dans les skills et les fichiers de projet.

## Étape 4 — Moins d'outils, mieux choisis

Chaque outil branché (MCP, connecteur) est un choix de plus pour Claude à chaque étape. Garder ceux qui servent, couper les autres (désactiver, sans supprimer). Preuves citées : Vercel a remplacé les outils de son agent par un seul, le terminal — 5 réussites sur 5 au lieu de 4, 3,5 fois plus vite, 37 % de tokens en moins ; Microsoft est passé de plus de 100 outils à 5. Tu accumules les skills et connecteurs — garder ceux qui servent vraiment, désactiver les autres plutôt que de les supprimer.

## Étape 5 — Verrouiller les règles importantes avec un hook

Une règle écrite, Claude peut l'oublier en pleine tâche. Un hook est un petit script lancé juste avant chaque action : il peut l'interdire, et son message dit quoi faire à la place. Tester chaque hook deux fois : une commande qui doit passer, une qui doit être bloquée. Tes règles critiques (pas de publication sans validation, pas de paiement sans accord, pas de filigrane) sont du type « à verrouiller », pas seulement à écrire. Sécurité : copie avant modification, rien supprimé, accord avant chaque étape, secrets jamais affichés.

## Étape 6 — Faire le ménage à chaque nouveau modèle

Une règle compense souvent une faiblesse du modèle. Quand le modèle suivant ne l'a plus, la règle reste et prend de la place. Tenir un registre daté (chaque règle, pourquoi elle existe) et le relire à chaque nouveau modèle. C'est déjà ta pratique : chaque règle de ta mémoire est datée avec l'incident qui l'a créée.

## Limites

- Claude Code est payant (abonnement Pro/Max/Ultra/Team/Enterprise ou compte API) : ne jamais proposer de le payer ni de l'installer sans ton accord explicite.
- Les chiffres de preuves (LangChain 52,8 % → 66,5 %, Vercel 3,5 fois plus vite, Microsoft 100 → 5 outils) sont ceux cités par le guide et ses sources, pas des résultats mesurés chez toi.
- Aucune installation n'a été faite : lecture seule.
