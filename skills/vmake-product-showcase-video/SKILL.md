# Vmake Product Showcase — vitrine produit animée

## Objet
- Concevoir le workflow Product Showcase de Vmake Labs (vmake.ai, Starii Tech Pty Ltd, Australie) : transformer une image ou une URL produit en clip vitrine de 2 à 15 secondes.
- Faits vérifiés le 13 décembre 2026 sur sources officielles ; modèles tiers Seedance, Sora, Veo ou Kling selon le plan et le compte.
- Le showcase montre le produit sous son meilleur angle : rotation, travelling, zoom macro, révélation, mise en situation courte.
- Il ne remplace ni un avatar parlant ni une recréation de vidéo de référence ; ces besoins relèvent des skills voisines.
- Aucun compte, aucune clé API, aucun paiement et aucun téléchargement ne sont effectués par cette skill.

## Contrainte de plan à appliquer d'abord
- Free 0 $ : 20 crédits par jour valables 1 jour, 720p, filigrane visible, modèles limités, usage personnel non commercial (CGU §3).
- Plus 9,99 $/mois : 1 000 crédits par mois valables 30 jours, 1080p, commercial inclus, outils core 10 fichiers par jour.
- Pro 29,99 $/mois : 4 500 crédits, 2K/4K, outils core 50 fichiers par jour.
- Crédits d'inscription parfois mentionnés sur des pages officielles : revérifier dans le compte, ne pas budgéter dessus.
- Prix parfois masqués sans connexion : revérifier avant paiement, ne jamais annoncer un prix de plan comme définitif.
- Un showcase gratuit sert à tester mouvement et cadrage ; il n'est jamais livré à un client, filigrane oblige.
- Pour un livrable commercial sans payer : alternatives locales ou chaîne Flow, Google Vids, LoreMotion, Movoa.

## Règles produit
- Le produit réel reste inchangé : silhouette, matière, couleur, motif, étiquette et logo identiques à la photo source.
- Livrable en 720p sans filigrane, même depuis un export payant supérieur : ré-encoder proprement avec ffmpeg.
- Prix FCFA exacts jamais inventés ; sans confirmation, aucun prix à l'écran plutôt qu'un prix plausible.
- [boulangerie] : photographier le vrai produit alimentaire, contact WhatsApp [numéro WhatsApp] si l'utilisateur le demande.
- Montres : protéger cadran et bracelet de toute déformation ; un reflet ne doit pas effacer les index.
- Tissus : Kanvo et Indigo ne se mélangent pas ; Kanvo-01.jpg et Kanvo-02.jpg sont de l'indigo tie-dye.
- Le produit entier reste visible dans le plan principal, du bord supérieur au bord inférieur, sans recadrage sauvage.

## Choix du mouvement selon le produit
- Pâtisserie [boulangerie] : travelling lent sur plateau, vapeur légère, coupe révélant la mie, main qui sert une part réelle.
- Montre : rotation lente sur fond sombre, macro sur cadran, éclat contrôlé sur le verre, retour au plan entier.
- Tissu Kanvo ou Indigo : déploiement en vague, chute du drapé, macro sur le motif, pliage final net.
- Cosmétique ou flacon : goutte, texture étalée, rotation sur socle, étiquette lisible en fin de plan.
- Électronique : allumage d'écran sans interface inventée, ports et boutons fidèles, main qui manipule normalement.
- Un seul mouvement dominant par clip de 2 à 15 secondes ; empiler les effets rend le produit illisible.

## Préparation de l'image source
1. Choisir la photo la plus nette, produit entier, lumière régulière, fond qui contraste sans voler la vedette.
2. Détourer avec rembg si le fond d'origine distrait, puis composer sur fond uni ou décor généré séparément.
3. Rehausser avec Real-ESRGAN ONNX si la source est petite, en comparant avant et après pour ne pas inventer de texture.
4. Corriger horizon et perspective avant génération ; un modèle vidéo amplifie les défauts de départ.
5. Garder une copie intacte de l'original pour la comparaison image par image après génération.
6. Nommer les fichiers par produit et date pour retrouver prompt, modèle et verdict de chaque essai.

## Prompt de showcase
- « Vertical 9:16 product showcase, the exact product from the reference image, unchanged design, label, colors and proportions, slow cinematic orbit, soft studio light, clean background, sharp macro detail, smooth motion, no invented text, no additional logos, no deformation. »
- Remplacer l'orbite par le mouvement choisi : zoom macro, révélation par rideau de lumière, déploiement, versement.
- Décrire le fond en termes simples et le garder secondaire : le produit occupe la majorité du cadre.
- Interdire explicitement doigts fusionnés, étiquette fondue, motif qui glisse et reflets qui masquent le nom.
- Demander une fin stable d'au moins une seconde sur le produit entier, exploitable comme image de couverture.

## Montage et finition locale
- Assembler avec ffmpeg : clip principal, carton prix FCFA, nom du produit, appel à l'action WhatsApp si demandé.
- Motion design des textes avec Remotion ou HyperFrames : entrées franches, aucun texte hors de son panneau.
- Fond d'ambiance éventuel via sd.cpp DreamShaper, généré séparément pour ne jamais redessiner le produit.
- Rotation 3D strictement contrôlée possible dans Blender quand un modèle fidèle existe déjà.
- Voix off féminine naturelle synchronisée à l'apparition de chaque élément nommé, sans découpage mot à mot.
- Sons d'action discrets et audibles à chaque transition, sans whoosh excessif ni bruit parasite.

## Contrôle qualité
- Extraire des images au début, au milieu et à la fin ; comparer forme, couleur et étiquette à la source.
- Mesurer durée, résolution 720p et poids final ; vérifier l'absence de filigrane sur chaque image extraite.
- Relire prix, nom et numéro affichés caractère par caractère avant livraison.
- Rejeter tout clip où le motif du tissu se déplace, où le cadran se déforme ou où la pâtisserie change de garniture.
- Noter modèle, plan, crédits consommés et réserves dans le dossier projet ; ne pas présenter un test comme validé.

## Erreurs à éviter
- Générer depuis une photo floue en espérant que le modèle invente les détails manquants.
- Laisser apparaître un prix en devise étrangère ou un badge promotionnel non confirmé.
- Multiplier les variantes gratuites filigranées au lieu de décider vite entre payant et chaîne locale.
- Recadrer un rendu gratuit pour cacher son filigrane : interdit, et l'usage resterait non commercial.
- Promettre un rendu 4K au client alors que le livrable utilisateur est fixé à 720p.
