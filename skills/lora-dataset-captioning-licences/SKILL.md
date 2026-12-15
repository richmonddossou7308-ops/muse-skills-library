# LoRA — dataset, captions et licences

## Quand l'utiliser
- Use when preparing a LoRA training dataset for a character or product (image selection, captioning, trigger word, licence and consent checks). Not for running training on this CPU-only machine or IP-Adapter one-shot reference.

## Méthode
- Dataset : 15-40 images nettes, angles et lumières variés, même sujet, fonds variés pour éviter le fond appris
- Caption chaque image : décrire ce qui varie, taire ce qui doit être appris comme identité
- Trigger word unique et rare, jamais un mot commun qui pollue le modèle
- Produit client : photos réelles du produit, étiquette lisible, angles de vente réels
- Personne réelle : consentement écrit spécifique entraînement + usage commercial, révocable
- Licences en chaîne : modèle de base, images du dataset, LoRA résultante — la plus restrictive gagne
- Entraînement impossible honnêtement sur 4 cœurs CPU sans GPU : préparer le dataset ici, entraîner ailleurs avec accord et coût annoncé
- Régularisation et taux d'apprentissage se règlent sur la doc de l'outil choisi, pas au hasard
- Évaluer : grille de prompts tests, identité vs flexibilité, surapprentissage = même pose partout
- Archiver dataset versionné et captions ; sans eux la LoRA est irreproductible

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
