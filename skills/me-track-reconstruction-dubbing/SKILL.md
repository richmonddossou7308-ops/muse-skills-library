---
name: me-track-reconstruction-dubbing
description: "Use when rebuilding music, effects and room ambience under a dubbed voice. Not for simple vocal separation or composing an original soundtrack."
---

# Reconstruction piste M&E et ambiance pour doublage

## Quand l'utiliser / Ne pas l'utiliser
- Use when : M&E séparée trouée, effets perdus avec la voix source,
  ambiance de pièce incohérente avec la nouvelle voix.
- Not for : séparation initiale seule, ni bande-son originale neuve.
## Diagnostic
- Écouter M&E seule : fantômes voix, effets manquants, trous aux pauses,
  réverbération source, musique pompée par ancien ducking.
- Lister effets synchrones à restaurer : portes, pas, objets, foule,
  applaudissements, notifications, bruits de rue de Cotonou si pertinents.
## Reconstruction
1. Combler trous par ambiance de la même scène, boucles discrètes,
   fondus croisés longs, niveau sous le seuil d'attention.
2. Reposer effets synchrones à l'image, droits vérifiés ou sons libres.
3. Assortir réverbération voix doublée à la pièce : courte et discrète,
   jamais cathédrale sur gros plan intérieur.
4. Égaliser M&E pour laisser la bande de la voix libre, ducking léger.
5. Vérifier transitions de plans : ambiance qui change avec le lieu.
## Droits et honnêteté
- Musique originale séparée ne donne pas de droits de réutilisation ;
  en cas de doute, musique libre de droits proche en énergie.
- Effets de bibliothèque : licence tracée dans le dossier.
## Pièges
- Silence numérique entre répliques : effet studio mort, très visible.
- Ambiance boucle reconnaissable toutes les 4 secondes.
- Effet trop fort qui masque un mot clé ou un prix.
- Réverbération différente à chaque segment TTS.
## Critères qualité
- Écoute M&E seule sans trou ni fantôme gênant.
- Mix final : lieu crédible, voix devant, effets synchrones à l'image.
- Test téléphone : ambiance présente mais jamais envahissante.
## Limites honnêtes
- Reconstruction parfaite d'un mix cinéma sans stems est impossible ;
  viser crédible et propre, signaler les compromis.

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
- Reconstruction M&E ffmpeg/édition audio : CPU réaliste. La séparation initiale reste le goulot RAM/temps (Demucs ~3 Go pic rapporté, 1,5x durée optimiste) : courts extraits ou GPU gratuit pour cette seule étape.
