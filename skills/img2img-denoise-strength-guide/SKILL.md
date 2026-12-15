# Img2img — régler la force de dénoise

## Quand l'utiliser
- Use when transforming an existing image with img2img and choosing denoising strength (0.2 retouch to 0.9 reinvention) in stable-diffusion.cpp or hosted tools. Not for inpainting a masked zone, upscaling, or text-to-image from scratch.

## Méthode
- Strength = part de bruit réinjectée : bas = fidèle, haut = réinvention ; sd.cpp --strength, défaut documenté 0.75
- 0.2-0.35 : nettoyage, relight léger, garde composition et identité
- 0.4-0.55 : restyle, saison, matière, silhouette conservée — zone de travail la plus utile
- 0.6-0.75 : nouvelle scène inspirée, produit client en danger : vérifier logo et forme
- 0.8+ : quasi txt2img, la référence ne sert plus que d'ambiance
- Sur CPU local chaque essai coûte des minutes : échelle 0.35/0.5/0.65 à seed fixe, pas vingt essais aveugles
- Prompt décrivant la cible, pas la source ; negative prompt anti-défauts de la source
- Produit client réel : préférer compositing du vrai asset plutôt qu'img2img qui déforme l'étiquette
- Personne réelle : consentement écrit avant transformation d'identité ou de tenue
- Comparer avant/après côte à côte zoom 100 % : mains, texte, logo, bordures

## Contexte machine et coûts
- Machine : 4 cœurs partagés, 7,8 Go RAM dont ~2,1 libres, aucun GPU ; planifier tuiles, batch de 1 et temps CPU.
- Outils locaux installés : stable-diffusion.cpp + DreamShaper 8 LCM Q4 (512x512 ≈ 8 min 15 mesuré), Real-ESRGAN ONNX, rembg u2netp, OpenCV, ImageMagick, Inkscape, resvg/vtracer/potrace.
- Aucun paiement, compte ou clé sans accord explicite ; tout service hébergé annonce prix, quota et filigrane éventuel avant usage.
- Règle user : aucun filigrane sur les livrables, assets réels pour produit client, aucun prix inventé.
- Personne réelle : consentement explicite avant identité, tenue ou morphologie ; jamais supprimer le filigrane d'autrui.

## Checklist de livraison
- Résultat inspecté à 100 % et en miniature téléphone.
- Mains, visages, texte, logo et coutures contrôlés.
- Dimensions et format conformes à l'usage (statut, post, affiche, 720p vidéo).
- Prompt, seed, modèle et sources archivés pour reproduire.
- Coût réel écrit : 0 € local ou montant hébergé confirmé.
- Licences modèle, poids et assets vérifiées pour usage commercial.
- Validation utilisateur demandée avant publication.

## Sources
- Doc officielle des outils cités (README dépôts officiels) relue si une étape diffère ; registre local ~/workspace/tools/REGISTRE-OUTILS.md pour l'état installé.
- Skill originale vague 25 groupe A, écrite depuis documentation publique officielle et mesures locales ; aucun contenu copié d'un dépôt tiers.

## Dépannage et décisions
- Résultat mou : vérifier taille native, steps et CFG avant d'ajouter des mots qualité au prompt.
- Résultat brûlé ou saturé : baisser CFG ou strength, pas empiler des filtres par-dessus.
- Composition ratée : changer cadrage ou seed, la retouche locale ne sauve pas un plan faux.
- Mains ou visages déformés : crop, régénération locale ou cadrage qui les sort du champ.
- Texte déformé : retirer le texte de la génération et le poser en vectoriel net.
- Couleurs fausses : comparer à l'asset réel et à la palette marque à la pipette.
- Bord ou couture visible : feather, érosion alpha ou fondu, puis contrôle sur fonds clair et sombre.
- Fichier trop lourd : redimensionner à l'usage réel et recompresser sans détruire les bords.
- Temps CPU qui explose : réduire taille, tuiler, batch de 1, fermer les autres chantiers.
- Mémoire qui sature : redescendre d'une classe de modèle, ne jamais forcer jusqu'à l'OOM.
- Doute licence : arrêter la livraison commerciale jusqu'à vérification de la licence exacte.
- Doute consentement personne réelle : arrêter, demander, documenter la réponse.
- Prix ou téléphone incertain : demander au client, ne jamais compléter de mémoire.
- Filigrane présent sur une source tierce : ne pas l'effacer, changer de source ou d'outil.
- Série incohérente : revenir au journal seed/prompt/modèle et régénérer depuis la référence maître.
- Client pressé : livrer une épreuve basse résolution validable avant le calcul final long.
- Comparer toujours deux variantes maximum à la fois, sinon le choix devient illisible.
- Nommer chaque version avec date et seed pour retrouver la bonne en cas de retour client.
- Garder l'original intact et travailler sur copie, quelle que soit l'urgence.
- Noter ce qui a échoué et pourquoi : l'échec documenté évite de le repayer en temps CPU.
- Si l'outil local ne sait pas faire : le dire, proposer l'alternative réelle et son coût.
- Validation finale sur téléphone, support réel de diffusion de l'utilisateur.
