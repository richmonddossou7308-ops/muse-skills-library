# Vmake Labs — UGC e-commerce shoppable

## Objet et périmètre
- Skill d'arbitrage et de préparation pour Vmake Labs (vmake.ai), opérateur Starii Tech Pty Ltd (Australie), faits vérifiés le 13 décembre 2026 sur sources officielles.
- Service SaaS web, iOS, Android, extension navigateur et API ; workflows Product Showcase, AI Avatar Video, Recreate Video et UGC shoppable.
- Entrées annoncées : image produit ou URL de page produit ; sortie : clip court vertical prêt pour réseaux sociaux, durées annoncées 2 à 15 secondes.
- Modèles tiers selon plan : Seedance, Sora, Veo, Kling ; le modèle réellement disponible se lit dans le compte, jamais supposé.
- Cette skill prépare brief, prompt, storyboard et contrôle qualité ; elle ne crée aucun compte, ne saisit aucune clé et n'effectue aucun paiement.
- API, SDK et CLI officiels existent mais exigent compte développeur, clés AK/SK et quota payant : ne rien installer ni télécharger sans accord explicite.

## Plans et verdict commercial (13 déc. 2026, à revérifier)
- Free 0 $ : 20 crédits par jour valables 1 jour, export 720p, filigrane visible, modèles limités.
- Certaines pages officielles mentionnent aussi des crédits d'inscription : montant à revérifier dans le compte avant tout calcul de production.
- CGU §3 : usage gratuit personnel et non commercial ; un clip gratuit ne peut donc pas servir de publicité client.
- Plus 9,99 $/mois : 1 000 crédits par mois valables 30 jours, export 1080p, usage commercial inclus, outils core 10 fichiers par jour.
- Pro 29,99 $/mois : 4 500 crédits, export 2K/4K, outils core 50 fichiers par jour.
- Les prix de la page officielle sont parfois masqués sans connexion : revérifier prix, crédits et droits dans le compte avant tout paiement.
- Verdict utilisateur : gratuit Vmake = test filigrané non commercial seulement, jamais livrable client.
- Usage commercial = plan payant confirmé, ou alternatives locales, ou chaîne gratuite sans filigrane (Flow, Google Vids, LoreMotion, Movoa).
- Ne jamais retirer, masquer ou recadrer le filigrane d'un rendu gratuit pour le faire passer pour un livrable.

## Règles utilisateur non négociables
- Livrable final en 720p, aucun filigrane, même si un plan payant autorise 1080p ou plus : exporter ou ré-encoder à 720p.
- Vrais produits uniquement, jamais déformés : forme, couleur, étiquette, logo et proportions restent ceux de la photo source.
- Prix en FCFA exacts et jamais inventés : sans prix confirmé par l'utilisateur, écrire « prix sur demande » ou laisser le champ vide.
- [boulangerie] : produits alimentaires réels de la boulangerie, contact WhatsApp [numéro WhatsApp], aucune pâtisserie générique substituée.
- Montres : cadran, bracelet et aiguilles fidèles à la photo ; ne pas inventer de marque ni de complication.
- Tissus Élégance by Sybile : distinguer Kanvo et Indigo ; Kanvo-01.jpg et Kanvo-02.jpg sont de l'indigo tie-dye mal classés, jamais présentés comme Kanvo.
- Aucun texte ne déborde de son panneau, aucun élément ne couvre l'écriture, lisibilité vérifiée sur écran de téléphone.
- Voix off féminine naturelle, fluide, sans bégaiement ; ne jamais découper une voix mot à mot pour forcer la synchronisation.

## Préparation d'un test UGC
1. Recueillir la photo produit nette, fond simple, produit entier visible du bord au bord, sans main qui masque l'étiquette.
2. Noter nom exact, prix FCFA confirmé, bénéfice principal, public visé, lieu de vente et canal de commande.
3. Choisir un seul angle par clip : découverte, démonstration, avant/après, témoignage ou offre limitée réelle.
4. Écrire un hook des deux premières secondes : question, problème concret ou geste qui montre le produit en usage.
5. Rédiger le prompt en décrivant caméra, lumière, décor et geste, en interdisant explicitement déformation et texte inventé.
6. Prévoir le plan de secours local avant de générer, pour ne pas dépendre des crédits du jour.
7. Générer en gratuit uniquement pour valider cadrage et mouvement, en sachant que le rendu reste filigrané et non commercial.
8. Comparer image par image le produit généré et la photo source ; tout écart de forme ou d'étiquette rejette le clip.
9. Décider ensuite : payer Vmake, régénérer via la chaîne gratuite sans filigrane, ou monter localement.
10. Archiver prompt, modèle, plan, date et verdict dans le dossier du projet pour reproduire le résultat.

## Gabarit de prompt UGC
- « Vertical 9:16, real product from the reference photo, unchanged shape, label and colors, held by a Beninese creator in natural daylight, authentic UGC style, gentle handheld camera, product clearly readable, no invented text, no extra logos, no watermark added by the model. »
- Ajouter le geste précis : ouvrir, verser, porter, déplier le tissu, montrer le cadran à la lumière.
- Ajouter le décor réel visé : boutique, marché, boulangerie, salon ; éviter les décors de stock génériques.
- Préciser la durée cible entre 2 et 15 secondes et le rythme : une action par clip, pas de montage interne confus.
- Interdire mains supplémentaires, doigts fusionnés, étiquette illisible et reflets qui effacent le nom du produit.

## Alternatives locales installées
- rembg pour détourer le produit et composer un fond propre sans régénérer le produit lui-même.
- Real-ESRGAN ONNX pour rehausser une photo source avant montage, sans inventer de détail produit.
- sd.cpp avec DreamShaper pour fonds et décors d'ambiance sur CPU, jamais pour redessiner le produit vendu.
- Remotion et HyperFrames pour motion design, prix, badges et appels à l'action synchronisés à la voix.
- Blender pour rotation 3D contrôlée d'un objet modélisé, ffmpeg pour assemblage, sous-titres et encodage 720p.
- Chaîne gratuite sans filigrane déjà éprouvée : Flow, Google Vids, LoreMotion, Movoa ; enchaîner l'outil suivant dès qu'un outil échoue.

## Contrôle qualité avant livraison
- Vérifier résolution 720p, durée, poids du fichier et absence totale de filigrane sur plusieurs images extraites.
- Vérifier que le prix affiché correspond au prix FCFA confirmé et que le numéro WhatsApp est exact quand il est demandé.
- Vérifier synchronisation voix, apparition du produit et texte à l'écran ; chaque produit apparaît quand il est nommé.
- Écouter la piste entière : niveau sonore régulier, aucun souffle artificiel, aucune coupure de mot.
- Rejeter tout clip où le produit change de couleur, de taille relative ou de motif entre le début et la fin.
- Présenter le résultat avec ses mesures réelles et ses réserves, sans annoncer validé ce qui attend l'accord de l'utilisateur.

## Pièges fréquents
- Confondre crédits quotidiens expirant en 1 jour et crédits mensuels valables 30 jours.
- Croire qu'un export 720p gratuit est livrable alors qu'il est filigrané et non commercial.
- Laisser le modèle inventer un prix en dollars ou un logo voisin ; toujours relire chaque image.
- Utiliser une URL produit tierce sans droits sur les images ; préférer les photos fournies par l'utilisateur.
- Promettre une viralité ou des ventes : aucune skill ne garantit ni l'une ni les autres.
