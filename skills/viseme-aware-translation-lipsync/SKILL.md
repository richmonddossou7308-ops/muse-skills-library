---
name: viseme-aware-translation-lipsync
description: "Use when close-up lip-sync needs translation choices matching visible mouth shapes. Not for off-screen narration or animated characters without realistic lips."
---

# Traduction adaptée lip-sync : visèmes et articulation visible

## Quand l'utiliser / Ne pas l'utiliser
- Use when : gros plan bouche, lip-sync régénéré ou doublage classique,
  choix de mots influencé par articulation visible.
- Not for : voix hors champ, personnage dos caméra, animation stylisée
  sans lèvres réalistes (isochronie suffit alors).
## Visèmes qui comptent vraiment
- Bilabiales p, b, m : fermeture complète visible, le plus contraignant.
- Labiodentales f, v : dents sur lèvre inférieure, très lisibles.
- Voyelles ouvertes a, o : amplitude d'ouverture marquée.
- Le reste (t, d, k, s) est peu discriminant à distance normale.
## Méthode
1. Repérer dans la source les fermetures bilabiales visibles et leur temps.
2. Placer si possible une bilabiale cible proche du même instant, sans
   forcer un mot faux : sens et naturel priment sur visème parfait.
3. Début/fin de réplique : bouche fermée source appelle fin nette cible.
4. Tester sur pilote gros plan, image par image aux fermetures clés.
5. Si conflit insoluble : plan de coupe, léger recadrage 720p, ou accepter
   écart et le signaler, plutôt que texte absurde.
## FR/EN exemples de vigilance
- Mots FR en p/b/m face caméra contre équivalents EN sans bilabiale :
  chercher synonyme naturel, sinon déplacer l'accent de phrase.
- Fins de mots muettes FR contre consonnes finales EN audibles et visibles.
## Pièges
- Optimiser chaque phonème : texte artificiel, jeu d'acteur mort.
- Oublier que le lip-sync IA régénère la bouche : la contrainte baisse,
  mais artefacts dents/langue augmentent si audio et visage divergent.
- Négliger expressions : sourire, colère doivent rester cohérents.
## Critères qualité
- Fermetures bilabiales majeures alignées à environ 100 ms près.
- Aucune bouche grande ouverte sur silence en gros plan.
- Texte reste naturel lu sans image par un natif.
## Limites honnêtes
- Correspondance visémique parfaite entre langues est impossible ;
  viser les moments saillants, pas chaque syllabe.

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
- Analyse visèmes et réécriture : CPU léger, travail humain/texte. En revanche régénérer la bouche localement n'est pas réaliste sans GPU (MuseTalk 4 Go VRAM min, LatentSync 8-18 Go) : la traduction visémique sert justement à éviter ou réduire ce recours.
