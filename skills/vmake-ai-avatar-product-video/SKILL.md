# Vmake AI Avatar — présentateur produit

## Objet
- Préparer le workflow AI Avatar Video de Vmake Labs (vmake.ai, Starii Tech Pty Ltd, Australie) : un présentateur généré tient, désigne ou démontre un produit réel.
- Faits vérifiés le 13 décembre 2026 sur sources officielles ; durées annoncées 2 à 15 secondes par clip, modèles tiers Seedance, Sora, Veo ou Kling selon plan.
- L'avatar sert la démonstration et la confiance ; le produit, lui, reste la photographie réelle jamais redessinée.
- Cette skill écrit script, consignes d'apparence et contrôles ; elle ne crée aucun compte et ne paie rien.
- API et SDK officiels exigent compte développeur, clés AK/SK et quota : ne rien installer sans accord explicite.

## Plans et droits d'usage
- Free 0 $ : 20 crédits par jour valables 1 jour, export 720p, filigrane visible, modèles limités, usage personnel non commercial (CGU §3).
- Plus 9,99 $/mois : 1 000 crédits par mois valables 30 jours, 1080p, commercial inclus, outils core 10 fichiers par jour.
- Pro 29,99 $/mois : 4 500 crédits, 2K/4K, outils core 50 fichiers par jour.
- Certaines pages officielles évoquent des crédits d'inscription : vérifier le solde réel dans le compte avant de planifier.
- Prix parfois masqués sans connexion : revérifier dans le compte avant tout paiement.
- Un avatar gratuit filigrané est un essai interne ; jamais un livrable client, jamais recadré pour cacher le filigrane.
- Livrable commercial sans payer : chaîne gratuite sans filigrane Flow, Google Vids, LoreMotion, Movoa, ou montage local.

## Identité et consentement
- Ne jamais faire parler une personne réelle identifiable sans son consentement écrit et vérifiable.
- Ne jamais cloner la voix d'un client, d'un créateur ou d'un proche sans autorisation explicite.
- Préférer un présentateur fictif cohérent d'un clip à l'autre : même visage, même tenue, même coiffure.
- Si l'utilisateur fournit la photo d'une présentatrice, partir de cette image détourée pour garder la ressemblance entre clips.
- Retirer tout fond parasite de l'image de départ avec rembg avant génération, pour éviter les halos colorés.
- Signaler clairement, quand le contexte l'exige, que le présentateur est généré par intelligence artificielle.

## Règles utilisateur
- Livrable 720p, aucun filigrane, produit réel inchangé dans les mains ou à côté de l'avatar.
- Prix FCFA exacts jamais inventés ; le script ne prononce que des prix confirmés par l'utilisateur.
- [boulangerie] : vrais produits alimentaires, WhatsApp [numéro WhatsApp], aucune pâtisserie de substitution.
- Montres portées au poignet : cadran lisible et fidèle, bracelet sans déformation.
- Tissus Kanvo et Indigo présentés séparément ; Kanvo-01.jpg et Kanvo-02.jpg sont de l'indigo tie-dye.
- Voix féminine naturelle et fluide quand une voix off est demandée ; jamais de découpage mot à mot.
- Bouche synchronisée avec chaque mot prononcé ; un clip désynchronisé est rejeté, pas maquillé.

## Écriture du script court
1. Une promesse par clip de 2 à 15 secondes : bénéfice, preuve visuelle, appel à l'action.
2. Hook parlé dès la première seconde, sans salutation longue ni présentation de marque interminable.
3. Phrases courtes, vocabulaire parlé, chiffres prononcés lentement et répétés à l'écran en texte.
4. Le produit est nommé au moment exact où il apparaît ou change de plan.
5. Finir par une action unique : écrire sur WhatsApp, passer en boutique, commander avant une heure réelle confirmée.
6. Lire le script à voix haute au chronomètre ; couper tout mot qui fait dépasser la durée cible.
7. Prévoir les sous-titres mot à mot en pilule lisible, sans couvrir visage ni produit.

## Consignes d'apparence et de geste
- Décrire âge apparent, tenue, coiffure et décor de façon stable pour tous les clips d'une même campagne.
- Gestes simples et lisibles : présenter à deux mains, pointer l'étiquette, déplier le tissu, goûter la part.
- Regard caméra franc pour l'accroche, regard produit pour la démonstration, retour caméra pour l'appel final.
- Cadrage vertical 9:16, visage et produit jamais coupés par les zones de texte des réseaux sociaux.
- Interdire mains supplémentaires, doigts fusionnés, bijoux qui changent et tenue qui se transforme en cours de clip.
- Fond réel ou fond propre détouré ; éviter les décors qui ressemblent à une boutique concurrente identifiable.

## Prompt avatar
- « Vertical 9:16, friendly presenter holding the exact real product from the reference photo, unchanged label, colors and shape, natural daylight, speaking to camera with precise lip sync, warm authentic UGC style, stable face and outfit, no invented text, no extra logos. »
- Ajouter la phrase exacte à prononcer quand le modèle accepte un dialogue, entre guillemets, sans abréviation ambiguë.
- Préciser la langue parlée, français clair, et la prononciation des noms propres et du numéro de téléphone.
- Si la voix native échoue, garder le clip muet propre et poser la voix off au montage plutôt que forcer un doublage bancal.
- Générer les clips d'une campagne depuis la même image de départ pour conserver la même personne.

## Finition locale
- Assembler les clips avec ffmpeg en enchaînement rapide, sans temps mort entre les segments.
- Cartons prix, badges et sous-titres en Remotion ou HyperFrames, contenus dans leurs panneaux.
- Rehausser une image source faible avec Real-ESRGAN ONNX avant génération, sans inventer de détail.
- Décor d'ambiance éventuel via sd.cpp DreamShaper, toujours séparé du produit et du visage.
- Niveau sonore régulier et audible sur téléphone ; vérifier la piste entière au casque puis au haut-parleur.
- Export final 720p, poids mesuré, images de contrôle extraites au début, au milieu et à la fin.

## Contrôle qualité
- Comparer visage, tenue et produit entre tous les clips ; tout changement d'identité rejette le segment fautif.
- Vérifier synchronisation labiale mot à mot sur au moins trois phrases du montage.
- Relire prix FCFA, nom du produit et numéro WhatsApp affichés et prononcés.
- Vérifier absence de filigrane, résolution 720p et lisibilité des sous-titres sur petit écran.
- Noter modèle, plan, crédits et réserves ; présenter honnêtement ce qui reste à valider par l'utilisateur.

## Pièges
- Laisser l'avatar annoncer une promotion ou un stock que l'utilisateur n'a pas confirmés.
- Accepter une bouche floue ou décalée en espérant que les sous-titres compensent.
- Mélanger plusieurs visages générés dans une même publicité sans raison narrative.
- Utiliser le rendu gratuit filigrané comme publicité sous prétexte qu'il est en 720p.
- Promettre des ventes ou une viralité qu'aucun outil ne peut garantir.
