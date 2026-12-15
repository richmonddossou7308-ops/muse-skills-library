---
name: free-gpu-dubbing-colab-kaggle-limits
description: "Use when planning dubbing compute on free Colab or Kaggle GPU without bypassing limits. Not for evading quotas, multi-account abuse or production guarantees."
---

# GPU gratuit pour doublage : Colab et Kaggle, limites honnêtes

## Quand l'utiliser / Ne pas l'utiliser
- Use when : faire tourner Whisper, TTS ou lip-sync open source sans GPU
  local, en planifiant sessions et sauvegardes.
- Not for : contourner quotas, comptes multiples, keep-alive artificiel,
  ou promettre un délai client sur ressource non garantie.
## Limites réelles à intégrer au plan
- Colab gratuit : GPU non garanti, type variable (souvent T4), limites
  d'usage non publiées et fluctuantes, session maximale environ 12 h,
  déconnexion si inactivité, machine effacée en fin de session.
- Kaggle : quota publié environ 30 h GPU par semaine, session jusqu'à
  12 h, P100 ou T4 x2 selon disponibilité, file possible aux heures pleines.
- Vérifier les pages officielles avant chaque gros lot : ces chiffres
  évoluent et ne constituent pas un engagement du fournisseur.
## Stratégie de travail sûre
1. Découper en segments sauvegardés hors session après chaque étage.
2. Commencer par pilote chronométré : minutes de vidéo par heure GPU.
3. Ordre : transcription et séparation d'abord, TTS ensuite, lip-sync
   en dernier et seulement plans bouche visible.
4. Points de reprise : scripts, M&E, segments TTS validés synchronisés.
5. Plan B CPU pour petits segments, ou report assumé si quota épuisé.
## Pièges
- Tout garder dans la session éphémère : perte totale à la déconnexion.
- Modèles trop gros pour 16 Go VRAM T4 : choisir variantes adaptées.
- Lancer lip-sync long format d'un bloc sans sauvegarde intermédiaire.
- Confondre gratuit et illimité dans un devis ou un délai annoncé.
## Critères qualité
- Temps par minute mesuré sur pilote, planning recalculé avec marge.
- Reprise prouvée : session fermée puis relancée sans perte validée.
- Aucune technique de contournement dans le processus.
## Limites honnêtes
- Pour production régulière client, GPU payé ou machine locale devient
  vite plus fiable ; le gratuit sert pilote et petits volumes.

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
- Cette machine sert orchestration, transcription small/base, TTS léger, mix et QC ; Colab/Kaggle réservés aux étages impossibles ici : lip-sync, clonage lourd, Demucs long format. Transférer segments courts, pas masters énormes, et sauvegarder chaque sortie hors session.
