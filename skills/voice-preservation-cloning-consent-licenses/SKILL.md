---
name: voice-preservation-cloning-consent-licenses
description: "Use when choosing XTTS, F5-TTS, OpenVoice or CosyVoice to preserve a voice, with consent and exact licenses. Not for imitating a third party without consent."
---

# Conservation et clonage de voix : consentement et licences exactes

## Quand l'utiliser / Ne pas l'utiliser
- Use when : garder la voix de l'acteur en changeant de langue, ou cloner
  sa propre voix / celle d'un client consentant pour doublage.
- Not for : imiter célébrité, tiers non consentant, appel frauduleux,
  ou contourner une licence non commerciale pour un usage payé.
## Licences exactes vérifiées (code différent des poids)
- XTTS-v2 (Coqui) : code MPL-2.0, poids Coqui Public Model License 1.0.0,
  non commerciale, sorties incluses ; 17 langues dont FR/EN ; référence
  environ 6 s. Pub, client, monétisation : interdits sans licence Coqui.
- F5-TTS : code MIT, poids CC-BY-NC-4.0 (données Emilia) ; surtout EN/ZH ;
  non commercial malgré le code libre. Piège classique.
- OpenVoice V2 (MyShell) : MIT code et poids ; conversion de timbre sur
  base MeloTTS (MIT) ; FR/EN notamment ; voie commerciale propre.
- CosyVoice2-0.5B (FunAudioLLM) : Apache-2.0 ; cross-lingue dont FR/EN ;
  GPU recommandé ; voie commerciale propre.
- Kokoro-82M : Apache-2.0, voix prédéfinies FR/EN, pas de clonage libre.
## Consentement, avant tout échantillon
- Écrit : identité, langues, usages (pub, série, réseaux), durée, révocation.
- Échantillon de référence propre : 6-30 s selon moteur, une seule voix,
  sans musique, sans écho fort, débit naturel, jamais volé d'une vidéo tierce.
- Stocker l'embedding voix comme donnée sensible, accès limité, suppression
  à la révocation ; ne jamais publier l'échantillon brut sans accord.
## Méthode
1. Choisir moteur selon licence d'abord, qualité ensuite, langue enfin.
2. Pilote même phrase FR et EN, écoute aveugle par le propriétaire voix.
3. Régler débit et pauses dans le texte ; générer segment entier.
4. Comparer timbre, accent, artefacts métalliques, fins de mots coupées.
## Pièges
- « Open source » lu comme commercial : faux pour XTTS et F5-TTS.
- Référence avec musique : le clone hérite du fond sonore.
- Texte cible trop long par segment : dérive de timbre et de débit.
- Promettre identité parfaite : le cross-lingue change l'accent perçu.
## Critères qualité
- Propriétaire reconnaît sa voix et approuve le pilote par écrit.
- Licence du moteur compatible avec l'usage final, tracée dans le dossier.
- Aucun segment régénéré mot à mot ; segments entiers seulement.
## Limites honnêtes
- Aucun moteur gratuit ne garantit émotion et identité sur long format.
- Les voix d'enfants et voix très âgées clonent mal : voix générique.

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
- CPU réel : Piper/Kokoro-82M/MeloTTS oui (Kokoro autour du temps réel CPU selon rapports, 82M paramètres) ; OpenVoice V2 conversion légère, à valider RAM PyTorch sur pilote.
- XTTS-v2 et F5-TTS CPU : lents, minutes par paragraphe, pensés GPU 4-8 Go VRAM ; CosyVoice 0,5B GPU recommandé. Sur cette machine : clonage cross-lingue local non réaliste, GPU gratuit ou hébergé.
