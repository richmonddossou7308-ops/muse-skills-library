# LatentSync — réglages d'inférence et préparation

## Use when / Not for
- **Use when** : un rendu LatentSync est flou, tremble, ou la bouche ne ferme pas assez, et il faut régler méthodiquement.
- **Not for** : installation, choix 1.5 vs 1.6, sauvetage d'une source floue/occluse — aucun paramètre ne recrée une bouche cachée.

## Paramètres documentés (README officiel, ne pas inventer d'autres plages)
- inference_steps **[20-50]** : plus haut = meilleure qualité visuelle, génération plus lente. Exemple officiel : 20.
- guidance_scale **[1.0-3.0]** : plus haut = précision lip-sync accrue, risque **distorsion vidéo ou jitter**. Exemple officiel : 1.5.
- Tout autre paramètre de tutoriel doit être vérifié dans le code/config de la version épinglée.

## Protocole de réglage (un facteur à la fois)
1. Extrait test 5-8 s : silence, bilabiales /p b m/, voyelle ouverte /a/, fermée /u/, sourire.
2. Baseline : steps 20, guidance 1.5.
3. Bouche molle mais image propre : guidance 1.8 puis 2.2 ; s'arrêter dès jitter, dents déformées ou peau qui nage.
4. Synchro bonne mais flou : steps 30 puis 40 ; mesurer le surcoût temps.
5. Deux défauts : d'abord guidance, ensuite steps ; jamais les deux ensemble, sinon effet inattribuable.
6. Consigner chaque essai : version, steps, guidance, VRAM pic, secondes de rendu par seconde vidéo, verdict silence/dents.

## Préparation des entrées
- Vidéo 25 fps (pipeline officiel), visage assez grand sans coller aux bords, exposition stable, pas de filtre beauté qui lisse les dents.
- Audio 16 000 Hz mono propre pour l'analyse, **voix originale entière** conservée pour le remux ; pas de découpage mot à mot.
- Retirer musique/effets sous la voix pilote ; un bruit peut ouvrir la bouche à tort.
- Cadrage final 720p : en 1.5 (256), éviter le très gros plan ; plan poitrine/épaules masque la douceur.

## Défauts et réponses honnêtes
- Dents floues en 1.5 : limite 256, pas un bug ; solution 1.6 (18 Go) ou cadrage plus large.
- Jitter temporel : baisser guidance avant d'augmenter steps ; vérifier les micro-tremblements caméra de la source.
- Bouche bouge pendant le silence : vérifier le bruit de fond ; tester un silence numérique propre dans l'extrait.
- Identité dérive : réduire guidance, raccourcir les segments, repartir de l'original plutôt que chaîner les sorties.

## Critères d'arrêt
- Acceptable : silence immobile, fermetures bilabiales franches, dents lisibles en pause, aucun jitter à vitesse normale en 720p sur téléphone.
- Si guidance 2.2 et steps 40 ne suffisent pas : changer de levier (1.6, cadrage, autre modèle) plutôt que pousser au maximum.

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
