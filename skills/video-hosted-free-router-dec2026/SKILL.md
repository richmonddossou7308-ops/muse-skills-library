---
name: video-hosted-free-router-dec2026
description: "Use when choosing a free hosted AI video route among Google Flow/Vids/Veo/Omni, Hailuo/MiniMax and Pika under a no-watermark, 720p, short-clip constraint. Not for local GPU models, paid API integration, or creating accounts."
---

# Routeur vidéo hébergée gratuite — limites datées déc. 2026

## Verdict daté du 12 décembre 2026
- Meilleure voie réellement gratuite et sans filigrane visible : Google Flow sans abonnement, si le compte/région y a accès.
- Flow donne 50 crédits par jour sans abonnement ; ils ne se cumulent pas.
- Veo 3.1 Lite coûte 10 crédits par clip 720p de 4, 6 ou 8 s pour un non-Ultra : jusqu'à 5 clips/jour.
- Omni Flash 1.2 coûte 3 crédits/seconde en 720p : un clip exact de 5 s coûte 15 crédits, donc 3 clips = 45 crédits.
- Omni 360p coûte 1 crédit/seconde mais viole l'exigence 720p finale sauf brouillon de cadrage.
- Google Vids personnel : annonce officielle de 10 générations/mois sans coût ; l'aide actuelle parle d'Omni, 3-15 s, 720p/1080p, et d'un plafond général de 50/mois selon compte.
- Ne pas confondre le plafond Vids d'un compte Workspace/Pro avec les 10/mois du compte personnel gratuit.
- Hailuo grand public gratuit : téléchargements avec filigrane selon ses conditions ; donc exclu si zéro filigrane.
- Pika Free : aucun filigrane, mais 0 crédit mensuel ; rien ne se génère sans pack payant ou abonnement.
- Gemini app vidéo : plan Google AI requis pour un compte personnel ; ce n'est pas la voie gratuite.
- Movoa déjà connu de l'utilisateur reste un repli MiniMax H3 4 s 480p sans filigrane, mais file longue et résolution inférieure.

## Ordre de chaîne recommandé
1. Flow Veo 3.1 Lite 6 s 720p image-to-video quand 5 s exactes ne sont pas obligatoires.
2. Flow Omni Flash 1.2 5 s 720p quand la durée exacte, l'édition ou la cohérence priment.
3. Google Vids Animate/Create pour économiser les crédits Flow, en gardant ses 10 générations mensuelles.
4. Movoa si Flow/Vids sont bloqués et qu'un 480p recadré/étendu est acceptable et annoncé.
5. Hailuo gratuit seulement pour tester un mouvement, jamais comme livrable sans filigrane.
6. Pika seulement après accord explicite de payer ; son plan Free seul ne produit aucun clip.

## Budget d'une journée type
- Option volume : 5 x Veo 3.1 Lite 6 s = 50 crédits, soit 30 s de matière brute.
- Option durée exacte : 3 x Omni 5 s 720p = 45 crédits, reste 5 crédits insuffisants pour un autre 5 s.
- Option mixte : 2 x Omni 5 s (30) + 2 x Veo Lite (20) = 50 crédits.
- Prévoir les échecs : ne pas promettre 5 clips finaux quand 5 générations seulement sont financées.
- Hors pointe : sans abonnement, Google avertit qu'environ 14 h-17 h UTC la vidéo peut être indisponible.
- Au Bénin (UTC+1), éviter de lancer le lot critique vers 15 h-18 h locales si ce blocage apparaît.
- Le renouvellement quotidien est déclenché par la première génération, pas nécessairement à minuit local.

## Pièges d'affirmation
- « Pika gratuit sans filigrane » est trompeur sans ajouter « 0 crédit ».
- « Hailuo gratuit » ne veut pas dire propre : filigrane et droits commerciaux payants.
- « Veo gratuit illimité » est faux dans Flow, Vids et Gemini app aux limites ci-dessus.
- Veo 3.1 Fast/Quality et Omni Flash 1.1 sont retirés de Flow le 5 décembre 2026 ; viser Lite ou Omni 1.2.
- SynthID invisible subsiste chez Google même sans logo visible ; ce n'est pas un filigrane visible.
- Un toggle de filigrane visible existe dans Flow ; le vérifier avant le premier rendu du lot.
- Les prix et crédits changent : relire la page officielle le jour d'un gros lot.

## Sources officielles vérifiées le 12 déc. 2026
- Flow crédits : https://support.google.com/flow/answer/16526234
- Flow accès/filigrane/commercial : https://support.google.com/labs/answer/16353333?hl=en%2Fsitemap.xml
- Flow modèles : https://support.google.com/flow/answer/16352836
- Vids gratuit : https://blog.google/products-and-platforms/products/workspace/google-vids-updates-lyria-veo/
- Hailuo conditions : https://hailuoai.video/doc/payment-policy.html
- Pika tarifs : https://pika.art/pricing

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
