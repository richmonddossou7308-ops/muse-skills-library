---
name: vocal-music-separation-dubbing-demucs-uvr
description: "Use when extracting a clean music-and-effects bed and a reference voice for dubbing. Not for karaoke alone or remixing a song commercially without rights."
---

# Séparation voix/musique pour doublage : Demucs et UVR

## Quand l'utiliser / Ne pas l'utiliser
- Use when : récupérer musique et effets sans la voix source pour poser
  la voix doublée, et/ou voix propre comme référence de clonage.
- Not for : publier un remix, karaoké commercial, ou prétendre que la
  séparation donne des droits sur l'enregistrement original.
## Outils et licences
- Demucs htdemucs / htdemucs_ft : code MIT ; prudence poids : l'auteur a
  déclaré les poids non couverts par MIT, usage scientifique ; vérifier
  avant usage commercial, ne pas affirmer « MIT donc commercial ».
- UVR (Ultimate Vocal Remover) : application MIT ; modèles MDX-Net/VR
  selon auteurs, crédit UVR demandé pour modèles du projet ; vérifier
  chaque modèle, certains poids communautaires sont sans licence claire.
- Spleeter : MIT, rapide, qualité inférieure sur voix parlée dense.
## Méthode doublage
1. Travailler depuis le master le moins compressé disponible, WAV.
2. Deux passes si besoin : htdemucs_ft qualité, ou UVR MDX-Net voix.
3. Écouter la M&E seule : fantôme de voix source, pompage, artefacts.
4. Écouter la voix isolée : sibilances, trous, musique résiduelle.
5. Nettoyer chirurgicalement les fantômes aux pauses, sans couper effets.
6. Garder une copie M&E intacte ; toute retouche sur copie datée.
## Paramètres utiles
- Demucs : --two-stems vocals pour voix contre reste ; modèle ft plus
  lent, meilleur ; shifts augmente qualité et temps de calcul.
- UVR : modèle Inst HQ pour instrumentale, ensemble si artefacts.
- GPU fortement recommandé ; CPU possible mais lent sur long format.
## Pièges
- Source déjà compressée réseaux sociaux : artefacts amplifiés.
- Réverbération de pièce reste dans la M&E et trahit le doublage.
- Effets synchrones (porte, pas) classés dans la voix et perdus.
- Séparer après montage musique déjà duckée : pompage figé.
## Critères qualité
- Fantôme voix source inaudible sous la nouvelle voix au niveau final.
- Musique sans pompage audible aux entrées/sorties de répliques.
- Référence clonage sans musique perceptible à l'écoute casque.
## Limites honnêtes
- Séparation parfaite impossible sur mix dense ; parfois refaire une
  musique libre de droits proche est plus propre et plus licite.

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
- Demucs CPU : doc officielle environ 1,5x la durée du morceau, chiffre optimiste ; htdemucs_ft environ 4x plus lent. Pics RAM rapportés ~3 Go, au-dessus des ~2,1 Go dispo : risque OOM réel.
- Ici : htdemucs simple (pas ft), shifts=1, jobs=1, segment court, clips courts d'abord ; Spleeter plus léger (~2 Go RAM rapportés) mais qualité moindre ; long format vers GPU gratuit.
