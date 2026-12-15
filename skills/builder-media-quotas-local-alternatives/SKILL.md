---
name: builder-media-quotas-local-alternatives
description: "Use when: planning image/video generation inside an AI app builder under tight quotas (e.g. Biela 1 AI video/month even on paid plans) and routing overflow to local tools — sd.cpp/DreamShaper, Remotion, HyperFrames, ffmpeg. Not for: hosted video generation services, watermark-removal tricks, or GPU video models on this CPU machine."
---

# Médias dans un builder : quotas réels et alternatives locales

Générer les images et vidéos à l'intérieur du builder est pratique mais
rationné. Exemple documenté (page pricing Biela, 12 déc. 2026) : le plan
LaunchPad à 29 $/mois inclut 20 images et **1 seule vidéo IA par mois** ;
le Free consomme ses tokens uniques pour tout, médias compris. Brûler la
vidéo mensuelle sur un essai, ou générer 20 images de décoration, laisse le
projet sans visuels quand il en a vraiment besoin.

## Stratégie quota
- **Réserver la vidéo builder** au visuel héros unique (page d'accueil,
  écran de lancement) après validation du reste ; jamais pour un test.
- **Images builder** pour ce qui exige la cohérence avec l'écran généré
  (illustration d'état vide, fond de section) ; le reste vient d'ailleurs.
- **Photos réelles d'abord** : produits, boutique, équipe. Une photo réelle
  convertit mieux qu'une image générée et ne coûte aucun quota.
- **Écrire les prompts d'image avant** : sujet, cadrage, lumière, couleurs
  du Brand Kit, « sans texte, sans filigrane » ; un prompt raté coûte le
  même quota qu'un prompt réussi.

## Alternatives locales installées sur cette machine
Registre : ~/workspace/tools/REGISTRE-OUTILS.md (vérifié 12 déc. 2026).
- **Image IA CPU** : stable-diffusion.cpp + DreamShaper 8 LCM Q4_0,
  512x512 en environ 8 minutes sous charge, aucun compte ni filigrane.
  Commande type : sd-cli avec le modèle GGUF local, 6 pas LCM, CFG 1.5,
  --mmap --vae-tiling. Lent : lancer une image à la fois, pas en parallèle
  d'un gros chantier. Licence du modèle : CreativeML OpenRAIL-M.
- **Motion design vidéo** : Remotion (gratuit individuel / entreprise de
  3 employés maximum) et HyperFrames (Apache-2.0, rendu local sans compte)
  produisent titres animés, glassmorphism blanc, pubs 720x1280 sans quota ;
  GSAP, polices libres Inter/Montserrat/Poppins incluses localement.
- **Finition** : ffmpeg (montage, loudnorm, sous-titres), rembg (détourage),
  Real-ESRGAN ONNX CPU (upscale tuilé), sharp/ImageMagick (composition),
  resvg/Inkscape (SVG vers PNG, vectorisation de logo).
- **Vidéo IA générative locale** : non faisable ici (aucun GPU, RAM libre
  faible ; Wan/FramePack/LTX exigent 6-45 Go de VRAM documentés). Ne pas
  promettre de clip IA local ; router vers le motion design ou un service
  hébergé gratuit sans filigrane selon les règles de l'utilisateur.

## Prompt média dans le builder, prêt à copier
```text
Génère UNE image pour {emplacement} : {sujet précis}, cadrage
{plan}, lumière {ambiance}, couleurs dominantes {hex du Brand Kit},
style {photo/illustration}, sans texte, sans logo, sans filigrane,
format {ratio}. Ne génère aucune autre image dans cette demande.
Place-la dans {écran/section} avec chargement paresseux et texte
alternatif en français.
```
Pour la vidéo unique du mois, ajouter : durée, mouvement de caméra unique,
720p, boucle propre si fond d'écran, aucun texte incrusté (les sous-titres
se font au montage local, synchronisés à la voix).

## Règles utilisateur à appliquer partout
720p par défaut, aucun filigrane, voix synchronisée aux apparitions quand
il y a narration, glassmorphism blanc seulement quand demandé, médias
légers pour les connexions mobiles. Un visuel généré qui ne correspond pas
au produit réel vendu est rejeté, même s'il est beau.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
