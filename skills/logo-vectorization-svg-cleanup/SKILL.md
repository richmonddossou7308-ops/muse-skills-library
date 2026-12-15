# Logo — vectorisation SVG et nettoyage

## Quand l'utiliser
- Use when converting a raster logo to clean SVG with local vtracer/potrace/Inkscape, simplifying paths and preparing brand exports. Not for designing a new logo from scratch or trademark legal advice.

## Méthode
- Outils locaux : vtracer couleur, potrace monochrome, Inkscape nettoyage, resvg rendu rapide
- Partir de la meilleure source : plus grand PNG, fond uni, couleurs franches ; petit JPEG flou = mauvais SVG
- Réduire les couleurs à la palette marque réelle avant vectorisation
- Nettoyer : nœuds superflus, micro-chemins, trous, courbes cassées — zoomer à 400 %
- Texte du logo : retaper en police proche ou vectoriser proprement, jamais lettres fondues
- Versions : couleur, mono noir, mono blanc, icône seule — fond transparent partout
- Vérifier le rendu resvg en 720 px et en 32 px : un logo doit survivre au petit
- Ne pas vectoriser le logo d'autrui pour le faire passer pour sien ; usage client autorisé seulement
- Archiver SVG maître + exports PNG par taille, nommage versionné
- QA fond clair et foncé : les blancs oubliés se révèlent sur fond sombre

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
