---
name: prompts-richmond
description: "Use when: [nom] dit « prompts-richmond », « utilise mes prompts », ou demande une image, vidéo, poster, collage, montage, publicité, contenu éducation ou autre issu des prompts qu'il a envoyés. Skill maître routeur vers les 169 skills familles paramétrées couvrant ses 322 sujets. Not for: recopier un prompt brut, inventer marque, prix, contact ou fait, ni prétendre une extraction Telegram complète."
---

# Prompts [nom] — skill maître routeur

Porte d'entrée unique vers les prompts envoyés par [nom], transformés en **169 skills familles paramétrées** (plus rattachements) couvrant **322 sujets** numérotés. Cette skill ne contient aucun prompt brut : elle choisit la famille précise, la lit, puis applique ses paramètres sous les règles durables ci-dessous.

## Quand l'activer

- [nom] dit « prompts-richmond », « utilise mes prompts », « sers-toi de mes skills », ou cite un numéro de sujet.
- Demande d'image, vidéo, poster, collage, montage, publicité, couverture, message de fête, éducation, résumé de livre, chanson ou analyse qui ressemble à un de ses prompts envoyés.
- Nouveau prompt reçu : le numéroter à partir de **323**, le dédupliquer, le rattacher à une famille existante ou créer une famille seulement si elle manque vraiment.

## Procédure de routage

1. Identifier le type de livrable, le sujet, les personnes de référence, le ratio et les textes exacts demandés.
2. Chercher la famille précise, dans cet ordre :
   - inventaire `~/workspace/prompts-skills/INVENTAIRE-PROMPTS-1-72.md` (malgré son nom, va jusqu'au sujet 322, avec résultats vérifiés par lot) ;
   - index `~/workspace/skills-world-research/SKILLS-INDEX.md` ;
   - recherche de skills par mots-clés du sujet, de la pose, du décor et du format ;
   - dossiers `~/workspace/custom-skills/<famille>/`.
3. Lire entièrement la `SKILL.md` de la famille choisie avant de générer. Si plusieurs familles se combinent (ex. portrait + poster + montage), les lire toutes et dire lesquelles sont appliquées.
4. Appliquer les paramètres de la famille, remplacés par les valeurs de la demande du jour : personne, tenue, décor, pose, lumière, ratio, texte, date, culture, fête.
5. Signaler honnêtement : doublon déjà couvert, variante rattachée, fragment incomplet, catégorie inconnue, affirmation à vérifier. Ne jamais inventer le morceau manquant.
6. Vérifier le livrable avant de le présenter : identité, mains, anatomie, textes lisibles une seule fois, ratio, durée, résolution, son, absence de filigrane. Donner un lien direct téléchargeable.

## Table de routage par catégories

Exemples de familles réelles, à confirmer sur disque avant usage :

| Demande | Familles exemples |
|---|---|
| Portrait identité, studio, éditorial | `portrait-duo-canape-tenues-elegantes`, `portrait-studio-halo-dore-vintage-sepia`, `portrait-editorial-bijoux-diamant-studio`, `portrait-double-noir-blanc-aquarelle-papillons`, `portrait-triple-exposition-rouge-echos-flous` |
| Portrait extérieur, nuit, saison | `portrait-femme-lampadaire-nuit-fumee-rose`, `portrait-femme-rue-nuit-bokeh`, `portrait-hiver-neige-identite-variantes`, `portrait-femme-bord-ocean-sarong-vent`, `portrait-rue-couleur-selective-motion-trails` |
| Duo, couple, famille, tendresse | `portrait-couple-traditionnel-gros-plan-romantique`, `portrait-mere-fille-fete-tulipes-studio`, `portrait-tendre-duo-etreinte-identites`, `portrait-adulte-version-enfant-meme-photo` |
| Tradition, fête, religion, culture | `portrait-femme-temple-offrande-lumiere`, `portrait-femme-balancoire-fleurie-jardin-traditionnel`, `portrait-festival-lanternes-nuit`, `message-devotionnel-fete-bilingue-respectueux` |
| Collage, photobooth, série | `collage-image-2x2-mode-hiver-quatre-poses`, `collage-image-scrapbook-vintage-3-panneaux`, `collage-photobooth-2x2-expressions-heros-araignee`, `collage-image-photobooth-4x4-16-emotions-noir-blanc` |
| Poster sport, jeu, calendrier | `poster-cricket-joueur-double-vue-dorsale`, `poster-football-joueur-multivues-stade`, `poster-triple-role-meme-personne`, `poster-calendrier-annee-portrait-aura`, `poster-jeu-promotionnel-generique-conforme` |
| Musique, album, chanson | `couverture-album-mockup-cd-titre-exact`, `plan-chanson-stems-analyse-audio-droits` |
| Montage vidéo, sous-titres, shorts | familles montage, sous-titres et long-video-to-shorts existantes, `ffmpeg-denoise-restore`, `clip-vertical-sous-titres-mot-a-mot` ; export 720p |
| Éducation, classe, enseignant | `gestion-classe-enseignant-registres-presence`, `planification-enseignant-emplois-temps-examens`, `documents-scolaires-certificats-rapports-cartes`, `ressources-pedagogiques-worksheets-supports-jeux`, `examen-en-ligne-integrite-bibliotheque-scolaire`, `suivi-eleve-orientation-sante-groupes`, `fiches-lecon-ict-lots-methodes-pedagogiques` |
| Livre, écriture, analyse | `resume-livre-formats-mindmap-flashcards-bd`, écriture naturelle par variante de la famille humanizer, `analyse-scenarios-technologie-preuves-hypotheses` |
| Assets isolés PNG transparent | procédure générique d'assets isolés existante, droits vérifiés selon l'usage, jamais « sans copyright » affirmé sans preuve |

## Règles durables [nom]

- **Identité** : référence propre de chaque personne, jamais le visage de [nom] sur un prompt femme ni l'inverse ; identité préservée sans embellissement qui change la personne, peau texturée réaliste, mains et anatomie contrôlées, drapés et bijoux cohérents.
- **Adultes par défaut** quand l'âge est ambigu ; version enfant seulement avec photo propre et consentement, rendu sobre et entièrement habillé.
- **Paramétrés, jamais figés** : marques, franchises, célébrités, équipes, joueurs, sponsors, noms, signatures, textes, dates, années, lieux, cultures, fêtes, symboles religieux, tenues. Personnage générique par défaut ; ressemblance nommée seulement si [nom] la demande explicitement pour cette génération.
- **Aucun prompt brut recopié** : réécriture originale paramétrée. Tags et liens promotionnels des sources ignorés.
- **Texte exact** : fourni par [nom], une seule fois, lisible ; composé hors génération si le générateur le déforme. Dates de calendrier calculées et vérifiées, grille composée hors génération.
- **Vidéo** : toujours image-to-video depuis une image de base, jamais text-to-video ; **720p, jamais HD** ; clips de **5 secondes** assemblés pour les longs montages ; **9:16** sauf ratio précisé ; **aucun filigrane visible, jamais**. Si un outil gratuit échoue, passer au suivant sans payer.
- **Publicité** : au moins **40 secondes** sauf exception nommée par [nom] pour cette pub précise ; motion design riche avec un peu de glassmorphism ; voix féminine très naturelle qui ne sonne pas IA, prise entière jamais découpée mot à mot, synchronisée aux visuels ; un son pour chaque action et effet, discret.
- **Casino et jeu** : famille générique conforme seulement — marque fictive paramétrée, aucun texte login ou recherche, aucune promesse de gain, multiplicateur, bonus, cashback, RTP, dépôt, retrait, jackpot ou numéros prédits ; montants seulement fournis et vérifiés par [nom] ; adultes uniquement ; mention âge, juridiction et jeu responsable obligatoire et lisible ; aucun combat d'animaux par défaut.
- **Mineurs protégés** : données minimisées, accès restreint, consentement pour les notifications aux parents, validation humaine, intégrité d'examen sans surveillance disproportionnée, aucun diagnostic santé.
- **Affirmations à vérifier** : nouveautés tech, disponibilité d'outils, droits d'assets et chiffres de sources sont des claims à vérifier aux sources primaires, jamais repris comme établis. Une couverture de livre seule ne suffit pas pour résumer le livre : titre, auteur, édition et texte ou extraits autorisés exigés.
- **Jamais inventer** prix, contact, date, lien, nom ou disponibilité. Signaler ce qui n'est pas vérifié.

## État connu et limites

- Sujets couverts : **1 à 322**, prochain numéro **323**.
- Fragment **84** et concept **145** : texte complet toujours en attente, écartés sans invention.
- Packs PNG transparents **192-193** et **194-203** : catégories inconnues, couverts seulement par la procédure générique d'assets isolés.
- Sources tronquées ou garbled couvertes sans invention du morceau manquant.
- Chaînes Telegram en file d'attente dans `~/workspace/prompts-skills/telegram-chaines/FILE-ATTENTE.md` (@freepromptsforu partiel, puis @prompt, @openprompting, @nano_community, @vitrinai, @keycraftupdates) : extraction **incomplète**, ne jamais la prétendre terminée ; dédupliquer avant toute transformation.
- Les familles sont vérifiées par admission, classification, index et recherche ; un test de génération réel reste la preuve finale pour chaque famille utilisée.
