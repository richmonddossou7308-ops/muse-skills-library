---
name: vmake-product-image-cleanup
description: "Use when: nettoyer une photo produit e-commerce (poussière, fond encombré, lumière terne, recadrage catalogue) avec les modèles image Vmake Seedream/GPT Image selon plan, après correction locale. Not for: régénérer/déformer le vrai produit, effacer un filigrane tiers, inventer prix, logo, certification ou accessoire absent."
---
# Vmake — nettoyage image produit e-commerce
## Principe directeur
- Nettoyer l'environnement, jamais réinventer la marchandise : le client doit recevoir
  exactement l'objet photographié — même motif, même couleur, même état, mêmes défauts
  visibles qui font partie de l'offre.
- Toute retouche qui change la perception de la qualité, de la taille ou du contenu
  du pack est une tromperie, même si elle « convertit » mieux.
## Triage avant outil
- Défaut corrigeable localement : exposition, balance des blancs, recadrage, redressement,
  fond uni, ombre — le faire localement, gratuitement, sans envoi tiers.
- Défaut d'environnement : table encombrée, arrière-plan distrayant, poussière sur le
  support (pas sur le produit) — candidat au nettoyage IA encadré.
- Défaut du produit lui-même : rayure, pli, glaçage fondu, tache sur le tissu — ne pas
  l'effacer si l'article vendu le porte ; rephotographier un exemplaire conforme ou
  montrer l'état réel.
## Ordre de routage budget zéro
1. Correction locale (ImageMagick/Pillow/OpenCV installés) : niveaux, netteté mesurée,
   recadrage catalogue carré et 4:5, fond remplacé après rembg.
2. Real-ESRGAN ONNX CPU pour une petite image nette mais basse définition, en vérifiant
   qu'aucun motif ni texte n'est halluciné.
3. sd.cpp DreamShaper local pour un fond neutre généré séparément, produit réel composé
   dessus ; le fond ne contient ni texte, ni prix, ni logo, ni faux décor de boutique.
4. Vmake image (Seedream / GPT Image selon plan) seulement pour un nettoyage que le
   local ne sait pas faire, avec accord sur le plan payant et son coût en crédits.
## Procédure Vmake encadrée
- Prompt de nettoyage restrictif : fond, lumière et support seulement ; interdire
  explicitement de modifier forme, couleur, motif, texte et proportions du produit.
- Une image test d'abord, comparaison avant/après côte à côte à 100 %, produit zoomé.
- Rejeter au moindre écart : lettre d'étiquette changée, motif Kanvo régularisé,
  teinte Indigo déplacée, aiguille de montre déplacée, garniture [boulangerie] embellie.
- Récupérer, puis finir localement : cartels prix FCFA exacts, logo maison validé,
  formats catalogue et story, compression maîtrisée.
- Noter crédits consommés et plan ; le Free filigrané non commercial ne produit
  aucun visuel publiable.
## Catalogue et cohérence
- Même fond, même lumière, même marge pour toute une série (montres, tissus, packs) :
  la cohérence vend plus qu'un nettoyage spectaculaire isolé.
- Garder une échelle honnête : ne pas agrandir le produit par rapport à une main,
  une assiette ou un support de référence.
- Nommer les fichiers par produit et prix validé pour éviter les inversions de cartel.
- Conserver l'original et la version nettoyée ; pouvoir prouver l'état réel sur demande.
## Interdits
- Supprimer un filigrane, un logo ou une mention d'un tiers sur une image récupérée.
- Ajouter accessoires, ingrédients, certificats, avis clients ou badges non réels.
- Changer une couleur de tissu ou de cadran pour créer une variante qui n'existe pas
  en stock ; une vraie variante se photographie.
## QA et livraison
- Contrôle zoom : bords, texte, motif, reflets, ombre cohérente avec la lumière.
- Contrôle miniature téléphone : produit reconnaissable, prix lisible, rien de coupé.
- Annoncer ce qui a été nettoyé (fond/lumière/support) et ce qui n'a pas été touché.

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
