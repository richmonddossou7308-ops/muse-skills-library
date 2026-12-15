# MuseTalk — réglages masque, marge et bbox

## Use when / Not for
- **Use when** : couture visible, menton figé, joues déformées ou bouche trop basse/haute dans un rendu MuseTalk.
- **Not for** : choix du modèle, installation, source où la bouche est cachée.

## Paramètres documentés (interface/config officielles)
- extra_margin (v1.5) : marge sous le menton dans le crop, défaut **10**, plage interface **0-40**. Plus grand = plus de mâchoire régénérée ; plus petit = zone réduite, couture plus proche de la bouche.
- parsing_mode (v1.5) : **jaw** par défaut (masque suivant la mâchoire) ou raw. Commencer par jaw ; raw seulement si jaw mange barbe/cou.
- left_cheek_width / right_cheek_width (v1.5) : largeur du masque sur les joues, interface **20-160**. Élargir si coins de bouche pincés ; réduire si joues qui nagent.
- bbox_shift (v1.0 surtout, ignoré en v1.5 selon les wrappers documentés) : décalage vertical boîte visage, **-9 à 9**, positif = zone plus basse. Ne pas le régler en v1.5 en espérant un effet.
- batch_size : défaut 8 en normal ; baisser si OOM. fp16 : moins de VRAM, légère perte possible.

## Diagnostic vers réglage
| Symptôme | Premier réglage | Vérification |
|---|---|---|
| Menton coupé / mâchoire figée | extra_margin 10 vers 16-20 | menton suit les voyelles ouvertes |
| Couture sous la bouche | extra_margin plus grand, parsing jaw confirmé | pause, zoom 100 % |
| Coins de bouche pincés | cheek widths élargies par pas de 20 | sourire + /i/ sans déchirure |
| Joues qui ondulent | cheek widths réduites | tête immobile, parole continue |
| Bouche trop basse (v1.0) | bbox_shift négatif par pas de 2 | alignement dents/lèvres |
| OOM | batch_size divisé par 2, fp16 | VRAM pic notée |

## Protocole
1. Même extrait test 5-8 s pour tous les essais (silence, /a/ ouvert, sourire, légère rotation).
2. Un paramètre à la fois, pas de 5-10 pour extra_margin, pas de 20 pour les joues.
3. Aperçu/debug première frame de Gradio quand disponible, avant rendu complet.
4. Noter le jeu gagnant par cadrage : un réglage gros plan ne vaut pas pour un plan poitrine.

## Limites honnêtes
- Aucun réglage ne dépasse le plafond 256x256 de la zone bouche.
- Barbe dense, main/micro devant la bouche, profil franc : défauts structurels, changer de source ou de modèle.
- Critère final : couture invisible à vitesse normale en 720p sur téléphone, silence immobile, fermetures bilabiales franches.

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
