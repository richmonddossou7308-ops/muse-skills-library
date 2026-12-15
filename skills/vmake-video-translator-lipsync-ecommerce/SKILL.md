---
name: vmake-video-translator-lipsync-ecommerce
description: "Use when: traduire/doubler une vidéo produit ou présentatrice e-commerce avec le traducteur vidéo Vmake (doublage, lip-sync, auto-captions, Video&Audio to Text) pour vendre en une autre langue. Not for: faire dire à une personne des prix/promesses non validés, cloner une voix sans droits, supprimer un filigrane tiers, ou publier un doublage gratuit filigrané."
---
# Vmake — traduction vidéo, doublage et lip-sync e-commerce
## Usage légitime
- Adapter une pub ou présentation réelle ([boulangerie], montres, tissus, Blomido) vers
  une autre langue en gardant la même offre : mêmes produits, mêmes prix FCFA,
  mêmes conditions, aucune promesse ajoutée par la traduction.
- La bouche synchronisée sert la confiance ; un doublage qui change le sens détruit
  plus de valeur qu'il n'en crée.
## Ordre de routage budget zéro (toujours d'abord)
1. faster-whisper local installé : transcription de la source, contrôle du script réel,
   sous-titres propres — souvent la meilleure première étape, gratuite et privée.
2. Traduction relue humainement : noms de produits, prix, numéros et conditions copiés
   caractère par caractère ; jamais traduits « à peu près » par un modèle.
3. Sous-titres brûlés localement (ffmpeg/Remotion/HyperFrames) en 720×1280, mot ou
   segment synchronisé, texte contenu dans sa pilule, aucun débordement.
4. Voix off de remplacement sur motion design si le lip-sync n'est pas indispensable.
5. Vmake traducteur/doublage/lip-sync seulement si la bouche à l'écran doit parler la
   langue cible et que l'utilisateur valide le plan payant et ses crédits.
## Procédure
- Transcrire d'abord (Video&Audio to Text Vmake ou faster-whisper local) et figer le
  script source ; toute divergence prix/produit se corrige avant doublage.
- Traduire en gardant la durée parlée : une phrase cible deux fois plus longue casse
  le lip-sync et le rythme ; raccourcir sans perdre prix, quantité ni condition.
- Tester 5-10 secondes avec bouche visible, chiffres prononcés et nom de marque ;
  écouter au casque : prononciation du prix, du numéro, du nom propre.
- Vérifier les auto-captions générées mot à mot ; les captions automatiques se trompent
  précisément sur les noms, les prix et les numéros — les corriger localement.
- Recomposer localement : cartels prix FCFA, logo validé, fin motion design, audio
  nivelé ; ne pas publier l'export tiers brut.
- Quota : compter fichiers/jour et crédits du plan (Plus 10/jour, 1000 crédits/mois ;
  Pro 50/jour, 4500) avant de lancer une série de langues.
## Droits et identité
- Ne doubler que des personnes dont on a l'accord ou ses propres présentations ;
  ne pas cloner ni imiter la voix d'un tiers identifiable sans droits.
- Ne pas faire dire à la présentatrice une allégation santé, un prix ou une garantie
  absents du script validé — surtout en planification familiale ou alimentaire.
- Signaler un doublage IA quand la plateforme ou le contexte l'exige ; ne pas le
  présenter comme un enregistrement original.
## Langues et marché
- Prioriser les langues réellement comprises par les acheteurs visés (français, fon,
  mooré, dioula, pular selon campagne) plutôt qu'une liste de langues décorative.
- Un sous-titrage excellent dans la bonne langue bat un lip-sync approximatif :
  proposer les deux voies avec coût et délai avant de consommer des crédits.
- Garder les termes commerciaux locaux exacts (pack, livraison, Mobile Money) sans
  les traduire en équivalents trompeurs.
## Pièges
- Bouche synchronisée mais regard/émotion incohérents sur les plans serrés.
- Prix prononcé faux alors que le cartel affiche juste : l'oreille gagne, corriger.
- Musique et bruits de fond écrasés ou doublés par la piste générée : remixer localement.
- Export Free filigrané non commercial : inutilisable en pub, ne pas le « nettoyer ».
## QA et livraison
- Écoute complète, lecture des sous-titres à vitesse réelle, frames bouche ouverte/fermée.
- Annoncer langue source/cible, voie utilisée, plan et crédits, limites de synchro.
- Livrer 720p sans filigrane + fichier sous-titres séparé quand c'est possible.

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
