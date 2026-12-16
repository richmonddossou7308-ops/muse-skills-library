# Installer ces skills sur votre IA

Bibliothèque publique de **10 794 dossiers skills** pour agents IA, au format
`SKILL.md` + `skill.yaml`. Chaque skill est un dossier autonome : instructions
(`SKILL.md`), métadonnées et catégorie (`skill.yaml`), références et scripts
éventuels. Vous pouvez n'en prendre qu'un, quelques-uns, ou tout.

## 1. Récupérer le dépôt

**Option A — ZIP (sans Git)** : sur la page du dépôt, bouton vert
**Code → Download ZIP**, puis décompressez l'archive.

**Option B — Git** :

```bash
git clone https://github.com/richmonddossou7308-ops/muse-skills-library.git
cd muse-skills-library
```

## 2. Choisir vos skills

Ouvrez **`SKILLS-INDEX.md`** : les skills y sont classées en 14 catégories
(développement logiciel, vidéo et cinéma, business, marketing, design,
IA et agents, motion design, réseaux sociaux, musique, données, éducation,
science, divers…). Chaque ligne donne le nom du dossier et sa description :
la description dit quand le skill doit s'activer, et quand il ne doit pas.

Conseil : commencez par les skills de votre domaine, pas par les 10 794.
Un agent avec 50 skills bien choisis travaille mieux qu'avec 10 000 jamais lus.

## 3. Brancher les skills sur votre agent

Copiez les dossiers choisis depuis `skills/` vers le dossier skills de votre IA :

| Agent | Dossier de destination |
|---|---|
| Muse | `~/workspace/custom-skills/` |
| Claude Code | `~/.claude/skills/` (ou `.claude/skills/` dans un projet) |
| Codex | dossier skills de votre installation Codex |
| Autre agent compatible `SKILL.md` | le dossier skills indiqué par sa documentation |

Exemple (Claude Code, un skill) :

```bash
cp -r skills/porte-prompt-percutant-anti-bugs ~/.claude/skills/
```

Exemple (Muse, plusieurs skills) :

```bash
cp -r skills/prompts-richmond skills/catalogue-verres-glassmorphism-choix-usage ~/workspace/custom-skills/
```

Gardez la structure intacte : le dossier entier, pas seulement `SKILL.md`,
car les références et scripts font partie du skill.

## 4. Redémarrer et tester

Redémarrez votre agent (nouvelle session) pour qu'il découvre les skills,
puis faites une demande qui correspond à la description du skill installé.
Par exemple, avec `porte-prompt-percutant-anti-bugs`, donnez une demande
vague et vérifiez que l'agent la clarifie avant d'agir ; avec
`prompts-richmond`, demandez un portrait ou une affiche et vérifiez qu'il
route vers la bonne famille de prompts.

Si le skill ne s'active pas : vérifiez que le dossier est au bon endroit,
que `SKILL.md` est à la racine du dossier copié, et que votre demande
correspond bien aux déclencheurs de sa description.

## Avertissements

- **Licences variées** : ces skills proviennent de sources multiples et de
  créations originales. Chaque skill reste soumise à la licence de sa source
  d'origine quand elle existe ; aucune licence globale n'est accordée par ce
  dépôt. Vérifiez la licence avant tout usage commercial ou redistribution.
- **Relisez les scripts avant exécution** : certains skills contiennent des
  scripts. Lisez-les avant de les lancer, surtout ceux qui touchent au
  réseau, aux comptes, aux paiements ou à la suppression de fichiers.
  N'exécutez jamais un installateur tiers en aveugle (`curl | sh`, `npx`
  inconnu) parce qu'un skill le mentionne.
- **Skills de sécurité** : uniquement sur vos propres systèmes ou avec une
  autorisation écrite du propriétaire. Jamais sur les systèmes d'autrui.
- **Services tiers** : certains skills décrivent des services payants ou
  nécessitant un compte/clé API ; les mentionner ne les rend ni gratuits ni
  connectés. Ne collez jamais une clé API dans un chat.
- **Aucune garantie** : contenu fourni tel quel, sans garantie d'exactitude,
  de sécurité ou d'adéquation. Testez sur des copies avant la production.
- **Export anonymisé** : nom personnel, pseudos, nom de boutique, numéros et
  e-mails personnels sont remplacés par des placeholders (`[nom]`,
  `[boulangerie]`, `[numéro WhatsApp]`, `[email]`) : remplacez-les par vos
  propres informations dans les skills que vous adoptez.
