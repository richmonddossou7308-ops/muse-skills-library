---
name: hosted-video-watermark-commercial-audit
description: "Use when auditing a hosted AI video clip or vendor claim for visible watermark, SynthID, commercial licence, credit cost and deliverability. Not for removing watermarks or giving legal advice."
---

# Audit filigrane et droits commerciaux — vidéo hébergée

## Questions à trancher avant de promettre un clip
- Le plan utilisé donne-t-il réellement des crédits gratuits, ou seulement un compte gratuit ?
- L'export gratuit porte-t-il un logo visible, une étoile, un texte ou une bordure ?
- Existe-t-il un marquage invisible type SynthID, distinct du filigrane visible ?
- La licence commerciale couvre-t-elle ce plan précis, ou seulement un plan payant ?
- Un pack de crédits ajoute-t-il la licence commerciale ? Chez Pika, non.
- Les droits Hailuo explicites concernent-ils le payant ? Oui dans ses conditions d'abonnement.
- Google revendique-t-il la propriété ? Non pour le contenu original, sous ses conditions, mais vérifier le produit et la région.
- Le clip contient-il musique, voix, visage, logo ou produit de tiers non autorisés ?
- La plateforme impose-t-elle une divulgation IA sur le réseau de publication ?

## Tableau de décision rapide au 12 déc. 2026
- Google Flow gratuit : 50 crédits/jour, filigrane visible contrôlable par toggle hors régions imposées, SynthID invisible.
- Google Vids personnel gratuit : 10 générations/mois annoncées, contrôler étoile/logo sur l'export réel.
- Hailuo gratuit : filigrane visible selon conditions, droits commerciaux payants ; brouillon seulement.
- Pika Free : aucun filigrane, 0 crédit, pas de licence commerciale ; aucune génération sans payer.
- Pika Starter : sans filigrane et licence commerciale, mais payant.
- Movoa connu : sans filigrane annoncé/vérifié dans l'usage antérieur, 480p et file longue ; revérifier l'export.

## Contrôle fichier
1. ffprobe : durée, largeur, hauteur, fps, pistes audio, métadonnées.
2. Frames début/milieu/fin et quatre coins en pleine résolution.
3. Lecture audio complète : voix, langue, musique, silence, saturation.
4. Comparaison image source/clip : visage, tenue, produit, motif, texte.
5. Manifeste : service, modèle, plan, date, prompt, image source, crédits, coût, droits invoqués.
6. Si un logo apparaît, classer le clip brouillon ; régénérer par une voie propre autorisée.
7. Ne jamais utiliser d'outil de suppression de filigrane ni recadrer pour tromper le client.
8. Annoncer les réserves : SynthID invisible, audio remplacé, résolution native, retake impossible faute de crédits.

## Formulation honnête au client
- Dire « sans filigrane visible » plutôt que « sans aucun marquage » pour Google.
- Dire « gratuit mais filigrané » pour Hailuo gratuit.
- Dire « compte gratuit sans crédits » pour Pika Free.
- Dire le nombre de générations financées, pas seulement la durée finale visée.
- Ne pas garantir un droit commercial sans relire les conditions du plan exact le jour de production.

## Sources officielles
- https://support.google.com/labs/answer/16353333?hl=en%2Fsitemap.xml
- https://hailuoai.video/doc/payment-policy.html
- https://pika.art/pricing

## QA avant livraison
- Vérifier durée, résolution et ratio réels avec ffprobe, pas l'étiquette de l'interface.
- Extraire des frames au début, au milieu et à la fin ; chercher logo, étoile ou texte incrusté.
- Écouter l'audio natif : langue, voix parasite, musique sous droits, bouche désynchronisée.
- Contrôler mains, visage, produit, prix et texte ; aucun prix ni contact inventé.
- Normaliser ensuite en 720p vertical si le brief l'exige, sans prétendre que l'upscale crée du détail.
- Garder prompt, image source, modèle exact, date, coût en crédits et réglages dans un manifeste.
- Signaler toute réserve visible au lieu de la masquer par un recadrage destructeur.
- Ne jamais retirer un filigrane obligatoire ni contourner une limite de compte.

## Fiche de production à remplir
- Brief et durée finale visée, en secondes et nombre de plans.
- Image source de chaque plan, ratio et droits d'utilisation.
- Modèle exact choisi et raison du choix face aux alternatives.
- Coût prévu par génération et budget total de crédits.
- Nombre de retakes financés, distinct du nombre de plans finaux.
- Réglages : durée, résolution native, ratio, audio demandé.
- État du filigrane visible vérifié sur le premier export.
- Licence commerciale applicable au plan réellement utilisé.
- Fichier livré, résolution finale et réserves annoncées.
- Date de revérification des limites officielles avant le prochain lot.
