# Licences lip-sync : ce qui est vraiment utilisable en commercial

## Use when / Not for
- **Use when** : avant de promettre à un client un rendu MuseTalk, LatentSync, EchoMimic, InfiniteTalk, Hallo, Sonic, Wav2Lip ou HunyuanVideo-Avatar.
- **Not for** : remplacer un avocat, tester en commercial un modèle non commercial.

## Règle de lecture (toujours trois couches)
1. Licence du **code** du dépôt.
2. Licence des **poids** (carte Hugging Face/ModelScope), souvent différente.
3. Licences des **dépendances** : modèle de base (Wan, CogVideoX, Stable Diffusion), détecteur de visage, encodeur audio, super-résolution.
Un seul maillon non commercial contamine l'usage commercial de la chaîne.

## État vérifié (déc. 2026, relire le jour même)
| Modèle | Code | Poids / dépendances | Commercial auto-hébergé |
|---|---|---|---|
| MuseTalk 1.5 | MIT | auteurs : tout usage y compris commercial ; dépendances MIT/Apache documentées | **Oui**, le plus propre |
| LatentSync 1.5/1.6 | Apache-2.0 | carte HF 1.6 **OpenRAIL++** | Code oui ; **lire OpenRAIL++** pour les poids 1.6 |
| EchoMimicV3/Flash | Apache-2.0 | modèles Apache-2.0 | **Oui** |
| EchoMimicV2 | Apache-2.0 | README academic research, carte poids sans licence claire | **Ambigu** : préférer V3 |
| InfiniteTalk / MultiTalk | Apache-2.0 | base Wan2.1 Apache-2.0 | **Oui** (vérifier encodeur audio) |
| Hallo2 | MIT | SR S-Lab 1.0 ; InsightFace non commercial | Oui sans SR/InsightFace, sinon **non** |
| Hallo3 | MIT | base CogVideoX-5B, licence propre | Vérifier CogVideoX avant commercial |
| FantasyTalking / OmniAvatar | Apache-2.0 | base Wan Apache-2.0 | Oui, vérifier carte exacte |
| HunyuanVideo-Avatar | Tencent Hunyuan Community | exclut UE/RU/Corée du Sud ; >100M MAU licence à demander | **Territorial**, pas OSI |
| Sonic | non commerciale | commercial via API Tencent Cloud payante | **Non** en auto-hébergé |
| Wav2Lip | recherche/non commerciale (LRS2) | — | **Non**, même gratuit, même petit client |

## Procédure avant un projet client
1. Ouvrir LICENSE du dépôt, carte des poids, licences des dépendances ; noter dates/versions.
2. Fiche projet : modèle, version, licence code, licence poids, dépendances, verdict oui/non/ambigu.
3. Si ambigu : alternative propre (MuseTalk, EchoMimicV3, InfiniteTalk) plutôt que parier.
4. Consentement écrit de la personne animée, séparément de la licence du modèle.

## Pièges
- Open source dans un article ne veut pas dire commercial : Sonic et Wav2Lip sont les exemples classiques.
- Un wrapper ComfyUI ou un Space gratuit ne change pas la licence des poids.
- Un filigrane sur l'offre gratuite d'un hébergeur ne se nettoie pas : changer d'offre ou de modèle.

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
