---
name: ecommerce-product-video-local-alternative-vmake
description: "Use when: produire une vidéo produit e-commerce sans payer Vmake, via outils locaux installés et chaîne hébergée gratuite sans filigrane. Not for: déformer un produit, inventer prix/quantités, vendre avec un filigrane, promettre du temps réel sur CPU."
---

# Vidéo produit e-commerce — alternative locale à Vmake

## Principe
- Remplacer le SaaS payant par une chaîne maîtrisée : vrais visuels produits, détourage et amélioration locaux, motion design codé, montage ffmpeg, voix synchronisée.
- Référence de comparaison : Vmake Free est personnel non commercial avec filigrane visible, donc inutilisable pour vendre ; Plus/Pro lèvent ces limites contre 9,99 $ ou 29,99 $ par mois (vérifié 13 déc. 2026).
- L'alternative vise le même résultat publiable — vidéo verticale propre, sans filigrane, commercialement licite — sans abonnement.
- Le produit réel reste la vedette : aucune génération ne doit déformer sa forme, son motif, sa couleur ou sa quantité apparente.
- Tout prix, toute quantité et toute promesse affichés viennent de l'utilisateur et sont confirmés avant montage.

## Boîte à outils locale installée
- rembg : détourage du produit ou de la présentatrice, fond propre sans halo coloré résiduel ; contrôler les bords à 200 % avant montage.
- Real-ESRGAN ONNX : montée en netteté d'une photo produit molle, sur CPU ; vérifier qu'il n'invente pas de texture sur un motif de tissu ou un glaçage.
- sd.cpp avec DreamShaper 8 LCM Q4 : génération locale d'arrière-plans ou d'ambiances en 512 px, environ 8 minutes par image sur CPU ; réservé aux décors, jamais au produit lui-même.
- Remotion, HyperFrames et GSAP : motion design codé, cartes prix, sous-titres mot à mot, entrées de produit synchronisées à la voix.
- Blender Cycles : rendus 3D ponctuels sur CPU, lents ; réserver aux plans héros courts et pré-calculés, pas à un catalogue entier.
- ffmpeg : assemblage, recadrage vertical, normalisation audio, encodage final et contrôle des flux.
- faster-whisper : transcription locale pour caler sous-titres et vérifier que la voix dit exactement le texte confirmé.
- Aucun de ces outils n'exige de compte ni de paiement ; leur coût est le temps CPU, à annoncer honnêtement.

## Chaîne hébergée gratuite sans filigrane
- Quand un plan animé image-vers-vidéo est indispensable, enchaîner les voies gratuites sans filigrane connues : Flow, Google Vids, LoreMotion H3, Movoa.
- Règle d'enchaînement : si un outil bloque, quota épuisé ou file trop longue, passer au suivant sans attendre et sans payer.
- Vérifier chaque clip livré : filigrane absent, produit non déformé, mains et texte plausibles, durée et résolution conformes.
- Un clip hébergé défectueux est jeté, pas rafistolé au point de tromper sur le produit.
- Ne jamais basculer vers un plan gratuit à filigrane ou non commercial pour « finir vite » une vidéo de vente.

## Pipeline de production type
1. Brief verrouillé : produit, vrai visuel source, prix et quantité confirmés ou absents, canal de diffusion, durée cible, format vertical 720x1280 par défaut.
2. Préparation image : sélection de la meilleure photo réelle, détourage rembg si fond à remplacer, Real-ESRGAN seulement si la netteté l'exige.
3. Décor éventuel : fond généré localement en 512 px puis intégré, ou fond graphique codé ; jamais de décor qui suggère une taille ou un contenu faux.
4. Voix : enregistrement entier, jamais découpé mot à mot pour forcer une synchro qui bégaye ; ce sont les images qui se calent sur la voix.
5. Motion design : produit qui entre quand la voix le nomme, carte prix lisible sans débordement, sous-titres synchronisés via faster-whisper.
6. Plans animés éventuels : clips hébergés gratuits sans filigrane, intégrés après contrôle, ou animation codée du visuel détouré.
7. Montage ffmpeg : enchaînements francs, aucun temps mort, audio nivelé et fort sans saturation.
8. Contrôle final : images extraites début/milieu/fin, texte contenu dans ses panneaux, aucun filigrane, produit fidèle, fichier lisible sur téléphone.

## Fidélité produit : règles dures
- Aliment : couleur, garniture et portion montrées sont celles vendues ; pas d'ingrédient ajouté par génération.
- Montre : cadran, aiguilles et bracelet non déformés ; aucun logo de marque inventé ou altéré.
- Tissu Kanvo ou Indigo : motif, répétition et teinte préservés ; distinguer les deux familles et ne pas les mélanger dans un même plan étiqueté.
- Quantité : le nombre d'unités visibles correspond à l'offre réelle ; pas de duplication pour paraître plus généreux.
- Échelle : pas de main, pièce ou décor qui fausse la taille réelle du produit.
- Si un outil déforme, revenir au visuel réel animé en motion design plutôt que publier une image fausse.

## Temps et limites honnêtes
- Le CPU local impose des délais : une image sd.cpp prend environ 8 minutes, un rendu Blender Cycles bien davantage par plan.
- Planifier les générations lourdes en arrière-plan et monter pendant ce temps ; annoncer les délais au lieu de promettre l'instantané.
- La 512 px locale sert aux décors et fonds, pas à un produit plein cadre en 720x1280.
- Les files gratuites hébergées peuvent durer ; l'enchaînement d'outils et le montage codé absorbent ces attentes.
- Dire clairement ce qui est local, ce qui est hébergé, et ce qui reste un plan fixe animé plutôt qu'une vraie vidéo générée.

## Choix local contre Vmake payant
- Volume faible, produits locaux, diffusion WhatsApp 720p : la chaîne locale suffit et coûte zéro abonnement.
- Catalogue massif, délais courts, besoin UGC incarné répété : comparer le coût réel Vmake Plus/Pro lu dans l'app, reprises comprises, avant de payer.
- Motif ou forme critiques : le local fidèle bat un générateur rapide qui déforme.
- Dans tous les cas, le plan gratuit non commercial à filigrane est exclu pour vendre.

## Livrable attendu de cette skill
- Vidéo verticale 720x1280 sans filigrane, produit fidèle, prix seulement s'ils sont confirmés, voix entière synchronisée.
- Note de production : outils utilisés, plans hébergés éventuels, délais CPU constatés, contrôles effectués.
- Lien de téléchargement direct en plus de l'aperçu, car les aperçus de chat échouent souvent sur les vidéos.
- Aucune promesse de viralité, aucun prix inventé, aucune quantité trompeuse.
