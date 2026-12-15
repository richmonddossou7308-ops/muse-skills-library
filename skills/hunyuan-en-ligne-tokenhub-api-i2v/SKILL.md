# Hunyuan TokenHub API : clip I2V 720p de 5 s

## Paramètres officiels (doc intl maj 2026-10-16)
- Modèle : `hy-video-v1.5` (Hy-Video-1.5), texte→vidéo ET image→vidéo ; présence de `image`/`image_url` = I2V automatiquement.
- Durée FIXE 5 s, résolution FIXE 720p : parfait pour le format maison, aucun réglage 1080p à tenter.
- Ratio : T2V seulement (16:9, 9:16, 1:1, 4:3, 3:4) ; en I2V le ratio vient de l'image d'entrée → préparer l'image en 720×1280 (9:16).
- Image : jpg/jpeg/png, ≤10 Mo, URL publique ou base64 `data:image/jpeg;base64,...` (jpeg pour .jpg).
- Options : `prompt` (requis T2V, optionnel mais recommandé I2V), `negative_prompt`, `n`, `seed`, `revise` (réécriture intelligente du prompt), `footnote` (filigrane personnalisé ≤16 caractères bas-droite : NE PAS l'envoyer pour rester sans filigrane, puis vérifier la sortie).
- Audio : champ `videos[].audio_url` peut être vide ; ne pas compter sur un audio natif, ajouter voix off entière + sons au montage.
- Endpoint : POST https://tokenhub-intl.tencentcloudmaas.com/v1/wand/hunyuan-video/generation ; polling GET .../v1/wand/hunyuan-video/tasks/{task_id} toutes les 3-5 s, génération de plusieurs minutes ; statuts queued/running/succeeded/failed ; URL vidéo temporaire à télécharger immédiatement.
- Auth : en-tête Authorization Bearer avec la clé TokenHub, lue depuis le coffre sécurisé, jamais écrite en dur.

## Déroulé pas à pas
1. Image de départ nette 720×1280, sujet entier, aucun texte à générer si possible, droits sur l'image vérifiés.
2. Prompt court d'action unique (voir skill prompts), negative_prompt anti-déformation.
3. Soumettre UNE tâche, noter task_id/request_id, poller sans resoumettre (resoumission = double facturation possible).
4. Télécharger dès succeeded, vérifier ffprobe (durée ~5 s, 720×1280), frames début/milieu/fin, filigrane, mains/visage.
5. Lire tokenhub_usage.total_tokens (attendu 150 000 pour 5 s) et le coût console ; journaliser.
6. Enchaîner les clips validés dans ffmpeg/Remotion, voix synchronisée aux apparitions, jamais découpée.

## Pièges
- Envoyer aspect_ratio en I2V : ignoré, c'est l'image qui décide.
- Laisser l'URL temporaire expirer avant téléchargement.
- Activer footnote par copier-coller d'exemple : filigrane livré, rejet utilisateur.
- Poller trop vite ou resoumettre sur timeout réseau sans vérifier le statut.
- Supposer fps/audio : mesurer au ffprobe, la doc ne garantit ni l'un ni l'autre.

## Critères d'acceptation
- Clip 5 s 720×1280 vérifié sur frames, aucun filigrane, coût réel noté, prompt/seed/task_id journalisés.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 vertical), jamais 1080p/HD sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine de référence : 4 cœurs partagés, 7,8 Go RAM, aucun GPU — le local Hunyuan est impossible, seule la voie en ligne compte ici.
- Ne jamais annoncer « gratuit illimité » / « no token caps » : la facturation officielle est au token.
- Aucun contournement : pas de faux numéro +86, pas de VPN pour passer une restriction territoriale, pas de compte tiers acheté.

## Sources officielles (lues le 13 déc. 2026)
- Démo/vitrine : https://aivideo.hunyuan.tencent.com/ (anglais, modèle 13B d'origine, exemples de prompts ; aucun bouton de génération, prix, quota, filigrane ni droits dans le texte officiel récupéré).
- API internationale : https://www.tencentcloud.com/document/product/1300/83716 (maj 2026-10-16) — hy-video-v1.5, 5 s fixe, 720p fixe.
- Prix international : https://www.tencentcloud.com/document/product/1300/78937 (maj 2026-12-04) — 1,60 USD/million tokens, 30 000 tokens/s en 720p.
- Pack gratuit international : https://www.tencentcloud.com/document/product/1300/80423 (maj 2026-12-02, campagne jusqu'au 31 déc. 2026).
- Compte international : https://www.tencentcloud.com/document/product/378/80429 et inscription https://www.tencentcloud.com/document/product/378/17985 (maj 2026-11-25).
- Chine (à ne pas confondre) : https://cloud.tencent.com/document/product/1616/118994 (maj 2026-06-10, migration TokenHub, 50 crédits gratuits) et https://cloud.tencent.com/product/tokenhub.
- Conditions TokenHub intl : https://www.tencentcloud.com/document/product/301/78869 (effet 2026-08-24).
- Yuanbao : https://yuanbao.tencent.com/chat/ai-creation (interface chinoise).
- NON officiel, ne pas recommander : freepikai.net/en/hunyuan-video-ai (autre groupe, pas Tencent) ; tout site « illimité gratuit » tiers.

## Exemple d'application
- Brief : pub verticale 720×1280, clips de 5 s enchaînés, voix féminine entière ajoutée au montage.
- D'abord épuiser la chaîne gratuite ; Hunyuan seulement si quota gratuit épuisé ET budget approuvé par écrit.
- Un clip test, QA frames, coût réel mesuré, puis décision de série.
- Signaler toute réserve : quota non confirmé en console, carte requise, droits à relire.

## Journal à tenir
- Date, projet, voie (TokenHub intl), modèle hy-video-v1.5, prompt exact, seed, task_id.
- Tokens consommés, coût USD réel, solde/quota restant, verdict retenu/rejeté et raison.
