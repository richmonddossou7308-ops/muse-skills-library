---
name: vmake-video-enhancer-upscaler
description: "Use when: améliorer, débruiter ou upscaler une vidéo produit e-commerce floue/compressée via Vmake Quality Enhancer, AI 4K+, Video Upscaler ou Noise Reducer, après échec des voies locales gratuites. Not for: régénérer un produit, supprimer un filigrane tiers, ou livrer un export gratuit filigrané."
---
# Vmake — enhance / upscale vidéo e-commerce
## Quand choisir cette voie (et quand non)
- Source réelle mais molle : clip WhatsApp recompressé, capture 480p d'un vrai produit,
  bruit de capteur en intérieur, contours baveux sur une montre ou un tissu.
- Le défaut est technique (netteté, bruit, compression), pas éditorial : si le cadrage,
  la lumière ou le geste sont mauvais, réfilmer bat tout enhancer.
- Refuser si l'attente est d'inventer du détail absent : un upscale IA hallucine des
  textures ; sur un cadran, un logo ou un motif Kanvo, l'hallucination = fausse marchandise.
- Refuser si le clip porte le filigrane d'un autre service : on ne le nettoie pas,
  on repart de la source propre ou on refait le plan.
## Ordre de routage budget zéro (toujours d'abord)
1. ffmpeg : désentrelacer, `hqdn3d`/`nlmeans` léger, sharpen mesuré, réencodage propre
   en 720×1280, CRF maîtrisé — souvent suffisant pour un clip recompressé une fois.
2. Real-ESRGAN ONNX CPU installé : upscale image par image sur plans courts, vérifier
   le temps CPU avant de promettre (extraire les frames, traiter, réassembler ffmpeg).
3. Remotion/HyperFrames pour recadrer proprement dans un motion design 720p plutôt
   que zoomer numériquement dans un plan faible.
4. Vmake seulement si 1-3 échouent visiblement OU si l'utilisateur valide un plan payant.
## Procédure Vmake (si validée)
- Choisir l'outil selon le défaut : Noise Reducer pour le grain, Quality Enhancer pour
  la compression, Video Upscaler/AI 4K+ pour la définition — un seul passage à la fois.
- Tester sur 3-5 secondes représentatives (visage/main + produit + texte) avant le clip
  entier ; comparer côte à côte à 100 %, pas en miniature flatteuse.
- Viser l'export utile : 1080p Plus suffit, puis downscale propre en 720×1280 maison ;
  le 2K/4K Pro ne sert que si une diffusion grand écran est explicitement demandée.
- Compter le quota : Plus = 10 fichiers core/jour et 1000 crédits/mois ; un test raté
  consomme quand même — grouper les plans, éviter les réessais aveugles.
- Récupérer le fichier, vérifier absence de filigrane, réinjecter dans le montage local
  (sous-titres, prix FCFA, sons) plutôt que publier l'export brut.
## Contrôles spécifiques produit
- Montres : aiguilles, chiffres du cadran, couronne et reflets inchangés ; aucun chiffre
  inventé, aucun logo redessiné par l'IA.
- Tissus : motif, répétition et teinte fidèles ; un lissage qui efface le tissage Indigo
  ou sature un Kanvo est un échec, même si l'image paraît « plus propre ».
- [boulangerie] : glaçage, garniture et portions réelles ; pas de brillance artificielle
  qui promet un produit différent de celui vendu.
- Texte déjà incrusté : s'il devient illisible ou se déforme, repartir du plan sans
  texte et réincrusté localement (Remotion/HyperFrames), jamais laisser l'IA le réécrire.
## Pièges
- Sur-netteté : halos blancs sur les contours, peau plastique, bruit transformé en vers.
- Flicker temporel : détail qui clignote d'une frame à l'autre sur les zones fines.
- Couleur qui dérive : comparer une frame avant/après sur le même écran, produit en main.
- Audio dégradé par un réencodage tiers : garder la piste originale et la remuxer.
## Livraison
- Annoncer : outil et plan utilisés, crédits/quota consommés, résolution source → livrée,
  poids, durée, et ce qui reste imparfait (détail non récupérable, plan gardé en l'état).
- Fournir le fichier 720p sans filigrane + lien direct de téléchargement.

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
