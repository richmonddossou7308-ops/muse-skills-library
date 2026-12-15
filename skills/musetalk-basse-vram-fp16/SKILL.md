# MuseTalk sur petit GPU : fp16, batch et attentes réalistes

## Use when / Not for
- **Use when** : GPU laptop/entrée de gamme (4-8 Go), lip-sync commercialement propre sans louer un gros GPU.
- **Not for** : direct interactif, très gros plan, CPU.

## Chiffres documentés
- Test officiel : RTX 3050 Ti laptop **4 Go VRAM, fp16, ~5 minutes pour 8 secondes**.
- Le 30 fps+ du README concerne une **Tesla V100** : ne jamais le promettre sur un petit GPU.
- Zone bouche 256x256, source 25 fps recommandée.

## Réglages basse VRAM
1. **fp16 activé** : condition du plancher 4 Go.
2. batch_size réduit (défaut normal 8, essayer 4 puis 2 si OOM) ; temps augmente, qualité par frame inchangée.
3. Fermer les autres usages GPU (navigateur accéléré, autre modèle chargé).
4. Segments courts (5-10 s) rendus et vérifiés un par un : un OOM ne perd qu'un segment.
5. Cadrage plan poitrine en 720p : masque la douceur 256 px.

## Planning honnête
- Chronométrer l'extrait test de 8 s, extrapoler linéairement, ajouter 30 % de marge d'échec.
- Lecture type : si 8 s prennent ~5 min sur la machine réelle, 60 s approchent ~40 min de rendu ; décider entre patience, GPU loué, ou autre cadrage/modèle.
- Ne pas découper la voix mot à mot pour aller plus vite : segmenter la vidéo, voix entière au remux.

## Qualité à surveiller en fp16
- Couture mâchoire et dents en pause ; si dégradation visible, comparer un extrait en précision supérieure si VRAM le permet, sinon accepter ou changer de GPU.
- Silence et bilabiales restent éliminatoires, quel que soit le temps de rendu.

## Sortie
- Export 720p, aucun filigrane, voix originale entière, temps réel mesuré noté dans la fiche projet pour les prochains devis.

## Fiche de rendu à remplir avant tout lancement
- Projet / client / usage commercial ou non, tranché par écrit.
- Personne animée : consentement confirmé, source du visage et de la voix.
- Modèle et version exacte, dépôt officiel, date de lecture du README et de la licence.
- GPU réel disponible : modèle, VRAM, CUDA ; jamais le GPU d'un article.
- Extrait test : durée, contenu (silence, bilabiales, voyelles), cadrage 720p.
- Paramètres de départ : uniquement ceux documentés par les auteurs.
- Budget temps : rendu de l'extrait chronométré, extrapolation au clip complet.
- Critère d'arrêt : défaut qui fera changer de réglage, de cadrage ou de modèle.

## Sources à relire le jour de l'usage
- README officiel du dépôt du modèle et son fichier LICENSE.
- Carte des poids (Hugging Face ou ModelScope) : licence parfois différente du code.
- Licences des dépendances : modèle de base, détecteur de visage, encodeur audio.
- Notes de version : une nouvelle version peut changer VRAM, paramètres et licence.

## Erreurs à ne pas commettre
- Citer un score LSE-C/LSE-D hors de son dataset et de son protocole.
- Promettre un temps de rendu lu sur un autre GPU que celui disponible.
- Présenter un outil hébergé avec filigrane comme une solution gratuite.
- Découper la voix mot à mot pour forcer une synchro qui résiste.
- Livrer sans test du silence ni contrôle des fermetures bilabiales.
- Confondre licence du code, licence des poids et licence des dépendances.


## Règles utilisateur non négociables
- Sortie par défaut **720p maximum** (720x1280 vertical ou 1280x720 paysage), jamais HD/1080p sauf demande explicite contraire.
- **Aucun filigrane** : un outil gratuit avec filigrane n'est jamais présenté comme solution gratuite valable.
- **Voix originale entière, jamais découpée mot à mot** pour forcer la synchro : on synchronise l'image sur la voix, pas l'inverse ; découper fait bégayer.
- Consentement : n'animer le visage/la voix d'une personne réelle qu'avec son accord explicite ; refuser les usages trompeurs, diffamatoires ou impersonnels sans consentement. Signaler le contenu synthétique quand le contexte l'exige.
- Ne jamais inventer un chiffre : si le README officiel ne donne pas de VRAM/vitesse/score, écrire « non publié par les auteurs ».
- Aucune installation, aucun compte, aucun paiement, aucune clé API sans accord explicite nommant l'outil et le coût ; cette skill est un guide, pas une autorisation d'exécuter.
