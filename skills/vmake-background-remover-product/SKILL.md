---
name: vmake-background-remover-product
description: "Use when: détourer un produit ou une présentatrice en vidéo/photo e-commerce (Vmake Video Background Remover) pour fond propre, catalogue ou motion design, après rembg local. Not for: effacer un logo/filigrane tiers, changer le produit lui-même, ou un fond généré qui trompe sur le lieu de vente."
---
# Vmake — détourage fond produit / présentatrice
## Objectif
- Isoler le sujet réel (produit tenu, montre au poignet, pièce de tissu, présentatrice)
  pour le poser sur fond uni, dégradé de marque ou scène motion design 720×1280.
- Le détourage sert la lisibilité catalogue ; il ne doit jamais faire croire à un
  stock, un lieu ou un niveau de finition qui n'existent pas.
## Ordre de routage budget zéro (toujours d'abord)
1. rembg installé localement : premier réflexe pour photo produit et frames vidéo ;
   gratuit, sans filigrane, sans envoi du fichier chez un tiers.
2. ffmpeg + masque rembg frame par frame pour un plan vidéo court et stable.
3. sd.cpp DreamShaper local pour générer un fond neutre séparé (jamais le produit),
   puis composition locale ; vérifier qu'aucun élément du fond ne ressemble à un prix,
   un logo ou une promesse commerciale.
4. Remotion/HyperFrames pour l'ombre portée, le halo, l'entrée animée et les cartels prix.
5. Vmake Video Background Remover seulement si le local échoue (cheveux fins en mouvement,
   sujet et fond de même couleur, transparences) ou plan payant explicitement validé.
## Procédure
- Choisir la source la plus contrastée : refilmer sur fond uni éloigné bat un détourage
  héroïque ; le signaler avant de consommer des crédits.
- Tester une frame difficile (main qui passe, bord de tissu, reflet de verre) avant tout
  le clip ; inspecter le bord à 200 % : frange colorée, trou dans le sujet, bord mangé.
- Exporter avec transparence quand le format le permet, sinon fond uni exact connu
  (vert/bleu pur non présent dans le sujet) pour keying local propre.
- Recomposer localement : échelle cohérente, ombre douce sous le produit, marge de
  sécurité, prix FCFA exact en cartel séparé — jamais gravé par l'outil tiers.
- Quota Plus : 10 fichiers core/jour ; un clip long découpé en segments consomme vite,
  donc tester court et traiter en une passe validée.
## Cas produits sensibles
- Tissus Kanvo/Indigo : les franges et plis font partie de la marchandise ; un masque
  qui les rogne ou lisse le motif est rejeté, même « propre » en miniature.
- Montres : bracelet métallique et verre créent des reflets troués ; vérifier que le
  fond ne traverse pas le cadran et que la couronne survit au masque.
- [boulangerie] : crème, fruits et glaçage brillant se confondent avec un fond clair ;
  préférer un fond source contrasté et garder la portion entière, assiette comprise si
  elle fait partie de l'offre.
- Présentatrice : cheveux, mains et gestes complets ; aucun membre coupé par le masque,
  aucune peau recolorée par la frange du fond d'origine.
## Interdits et honnêteté
- Ne pas détourer pour retirer le logo, l'enseigne ou le filigrane d'un tiers.
- Ne pas placer le produit dans un décor qui invente une boutique, un certificat ou
  une foule de clients.
- Si le masque déforme le produit, livrer la photo réelle recadrée plutôt qu'un
  détourage faux ; le dire clairement.
## QA et livraison
- Frames de contrôle sur fond clair ET fond sombre (la frange se révèle sur l'un des deux).
- Vérifier bords en mouvement : pas de scintillement du masque d'une frame à l'autre.
- Livrer 720p sans filigrane, annoncer voie utilisée (rembg local ou Vmake + plan/crédits),
  et garder le masque/source pour retouche ultérieure.

## Faits Vmake vérifiés (13 déc. 2026, vmake.ai officiel)
- Vmake Labs (Starii Tech Pty Ltd) est un SaaS en ligne, pas un logiciel local gratuit illimité.
- Outils annoncés : Quality Enhancer, AI 4K+, Video Background Remover, Noise Reducer,
  Video Upscaler, Video&Audio to Text, auto-captions, thumbnail, traducteur vidéo
  avec doublage/lip-sync ; modèles image Seedream / GPT Image selon le plan.
- Free : 20 crédits/jour, export 720p, filigrane, usage non commercial — donc jamais
  un livrable client, jamais une pub publiée telle quelle.
- Plus 9,99 $/mois : outils core 10 fichiers/jour, export 1080p, commercial inclus,
  1000 crédits/mois. Pro 29,99 $/mois : 50 fichiers/jour, 2K/4K, 4500 crédits.
- API/SDK/CLI officiels existent mais exigent compte, clés et quota : ne rien
  installer ni télécharger, ne créer aucun compte, ne saisir aucune clé ni paiement
  sans accord explicite et séparé de l'utilisateur pour ce service précis.
- Avant tout usage payant : annoncer plan, coût mensuel, quota fichiers/jour,
  crédits consommés par l'opération et alternative locale gratuite équivalente.
## Interdit filigrane (règle absolue)
- Ne jamais promouvoir ni exécuter la suppression d'un filigrane ou d'un logo d'autrui.
- L'outil Watermark & Text Remover de Vmake ne se décrit et ne s'utilise que pour
  ses propres contenus ou des sous-titres/incrustations dont on détient les droits.
- Jamais pour contourner le filigrane d'un service tiers, jamais pour « nettoyer »
  un export gratuit filigrané et le livrer comme s'il était propre.
- Un livrable doit naître sans filigrane (outil local, ou plan payant validé), pas
  être défiligrané après coup. Si la seule voie est filigranée, le dire et s'arrêter.
## Règles maison non négociables
- Livrable vidéo vertical 720×1280 (720p) sauf demande contraire explicite ; ne pas
  gonfler un fichier en 4K pour impressionner si la source est floue.
- Aucun filigrane sur un livrable, aucun logo tiers ajouté, aucune marque inventée.
- Vrais produits uniquement : [boulangerie], montres, tissus Kanvo/Indigo ne sont jamais
  déformés, recolorés, regénérés ni « embellis » au point de changer la marchandise.
- Prix en FCFA copiés exactement depuis la source validée ; jamais arrondis, jamais
  convertis depuis un prix dollar, jamais inventés quand ils manquent (laisser un trou).
- Garder l'original intact, travailler sur copie, nommer les versions V1/V2 datées.
- QA avant livraison : frames début/milieu/fin, texte contenu dans son panneau,
  aucun débordement, audio nivelé, durée/résolution/poids mesurés et annoncés.
