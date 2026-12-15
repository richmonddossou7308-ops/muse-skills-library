---
name: dubbing-qc-wer-mos-sync-offset
description: "Use when measuring dubbed quality with WER, MOS listening tests and sync offset in ms. Not for subjective approval without measurements or ASR-only checks."
---

# Contrôle qualité doublage : WER, MOS, offset de synchro

## Quand l'utiliser / Ne pas l'utiliser
- Use when : valider un pilote ou une livraison doublée avec preuves
  mesurables avant publication ou envoi client.
- Not for : remplacer l'écoute humaine par un seul score automatique.
## Trois mesures complémentaires
- WER : retranscrire l'audio doublé par ASR langue cible et comparer au
  script approuvé ; détecte mots avalés, noms déformés. Limite : l'ASR
  a ses propres erreurs, surtout langues peu dotées ; arbitrer à l'oreille.
- MOS : note moyenne d'opinion 1-5 par au moins 3 auditeurs natifs sur
  naturalité, intelligibilité, identité voix ; échantillon aveugle mélangé.
- Offset synchro : écart en ms entre début de voix et ouverture de bouche,
  médiane et pire cas sur segments gros plan, pas seulement moyenne.
## Protocole
1. Échantillon représentatif : gros plan, musique forte, émotion, chiffres.
2. Mesures automatiques d'abord, liste des segments suspects.
3. Écoute humaine casque puis téléphone, grille écrite par segment.
4. Corrections segment entier régénéré, puis re-mesure du segment.
5. Rapport : WER, MOS, offset médian/pire, LUFS, décisions et réserves.
## Seuils de travail (à adapter au projet, pas des normes universelles)
- Offset médian inférieur à 80 ms, pire cas signalé au-delà de 150 ms.
- MOS cible au moins 3,5/5 en pilote gratuit, plus si client payant.
- Zéro erreur sur noms, prix, numéros, quelle que soit la moyenne.
## Pièges
- WER excellent sur voix robotique claire : MOS reste indispensable.
- Auditeurs non natifs notant une langue qu'ils maîtrisent mal.
- Mesurer seulement le début : dérive possible en fin de vidéo.
## Critères qualité
- Rapport chiffré joint à la livraison, réserves honnêtes incluses.
- Segments corrigés re-testés, pas supposés corrigés.
## Limites honnêtes
- Petits échantillons MOS sont indicatifs, pas statistiquement solides.
- Aucun score ne garantit viralité ou acceptation du public.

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
- QC CPU : WER via Whisper small/base int8 possible mais RAM ~1,5 Go au benchmark officiel small ; MOS et offset sont humains/mesures légères. Ne pas charger ASR et TTS en même temps.
