---
name: isochrony-duration-adaptation-dubbing
description: "Use when translated lines must fit the original mouth-open duration. Not for free voice-over without visible timing or subtitle-only work."
---

# Isochronie : adapter la traduction à la durée des lèvres

## Quand l'utiliser / Ne pas l'utiliser
- Use when : bouche visible, la réplique cible doit commencer et finir
  avec les mouvements de lèvres originaux.
- Not for : narration sur images sans bouche, où seule la durée totale
  compte ; ni sous-titres, contrainte de lecture différente.
## Concepts
- Isochronie : même durée d'énoncé, bouche ouverte/fermée alignées.
- Lip-flap : début/fin de phrase sur ouverture/fermeture visible.
- Budget syllabique : syllabes par seconde du segment source, mesuré,
  pas supposé ; le débit varie selon émotion et personnage.
## Méthode mesurée
1. Pour chaque segment : t_start, t_end, durée, syllabes source, débit.
2. Traduire en visant le même nombre de syllabes à plus ou moins 10 %.
3. Lire à voix haute au débit du personnage, chronométrer, raccourcir
   par synonymes courts, suppression de redondances, jamais sens clé.
4. TTS segment entier, mesurer durée réelle ; écart supérieur à 10 % :
   réécrire puis régénérer, ne pas étirer l'audio au-delà de 5-8 %.
5. Time-stretch léger seulement en dernier recours, artefacts surveillés.
## Leviers d'écriture
- Verbes courts, contractions naturelles de la langue cible.
- Déplacer une information vers un plan sans bouche visible voisin.
- Pauses internes calées sur fermetures de bouche ou clignements.
- Chiffres et prix : forme parlée la plus courte mais exacte.
## Pièges
- Compter les caractères au lieu des syllabes parlées.
- Étirer 20 % : voix robotique, lip-sync ensuite impossible à rattraper.
- Remplir les blancs par des mots vides qui changent le ton.
- Ignorer les respirations : elles font partie du rythme visible.
## Critères qualité
- Au moins 90 % des segments dans la fenêtre à plus ou moins 10 %.
- Début de voix à moins de 80 ms de l'ouverture de bouche visible.
- Aucune bouche qui bouge en silence plus de 200 ms en gros plan.
## Limites honnêtes
- Certaines répliques exigent réécriture créative validée, pas traduction.
- Gros plan très articulé : isochronie parfaite parfois impossible.

## Règles utilisateur non négociables
- Sortie vidéo 720p (720x1280 vertical ou 1280x720 paysage), jamais HD imposée.
- Aucun filigrane accepté : tout outil gratuit qui en incruste un est écarté,
  sauf accord explicite nommant cet outil et ce filigrane.
- La voix originale approuvée reste entière : ne jamais la découper mot à mot
  pour forcer une synchro, cela produit un bégaiement audible. On resynchronise
  l'image, le texte ou les segments entiers sur la voix, pas l'inverse.
- Consentement écrit de chaque personne dont on clone la voix ou dont on
  régénère le visage/bouche, avec périmètre (langues, durée, usage commercial).
  Sans consentement : voix générique licenciée, jamais imitation d'un tiers.
- Ne jamais inventer prix, noms, numéros, dates : les recopier caractère par
  caractère depuis la source approuvée et les vérifier à l'écoute finale.
- Signaler honnêtement GPU, crédits, files d'attente et limites de licence
  avant de lancer, pas après un échec.

## Livrables et traçabilité
- Fichier vidéo 720p final, audio doublé séparé en WAV, script cible approuvé.
- Rapport court : moteur et licence par étage, mesures QC, réserves connues.
- Segments sources et cibles archivés pour correction future sans tout refaire.
- Aucune publication avant validation explicite de la version exacte présentée.

## Faisabilité CPU sur la machine réelle (4 cœurs partagés, 7,8 Go RAM, ~2,1 Go dispo, aucun GPU)
- Règle : un seul modèle lourd à la fois, batch=1, segments courts, fermer le reste ;
  2,1 Go libres sont le vrai plafond, pas les 7,8 Go totaux. Mesurer RAM et temps
  sur pilote 30 s avant tout engagement de délai.
- Étape 100 % CPU légère : chronométrage, comptage syllabes, lecture humaine, aucun modèle lourd requis. C'est l'étage le plus rentable ici : bien fait, il évite des régénérations TTS/lip-sync coûteuses.
