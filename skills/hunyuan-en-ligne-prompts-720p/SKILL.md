# Hunyuan en ligne : prompts I2V/T2V 720p vertical

## Principes vérifiés
- Modèle entraîné chinois/anglais : prompt en anglais simple ou chinois, jamais français (risque d'incompréhension). Réécriture intelligente `revise` disponible : tester avec/sans sur un clip, garder la version fidèle au produit.
- 5 s = UNE action + UN mouvement caméra. Deux actions = déformation ou coupe sauvage.
- I2V : décrire seulement le MOUVEMENT, pas redécrire toute l'image (le modèle dérive sinon). T2V : sujet + action + décor + lumière + style + ratio 9:16.
- Texte à l'écran : ne jamais demander de texte généré (prix, logo, numéro) ; ajouter les écrits au montage en motion design net.
- negative_prompt type : blurry, distorted hands, extra fingers, warped face, text, watermark, logo, flicker, morphing.

## Gabarits prêts (adapter, ne pas inventer prix/contacts)
- Produit I2V EN : "Slow push-in, the product rotates slightly, soft studio light, background stays still, photorealistic, vertical composition."
- Produit I2V ZH : "镜头缓慢推近，产品轻轻旋转，柔和影棚光，背景保持静止，写实风格，竖屏构图。"
- Présentatrice I2V EN : "She smiles and gestures toward the product with one hand, natural head movement, camera stays fixed, bright daylight, photorealistic."
- Présentatrice I2V ZH : "她微笑着用一只手指向产品，头部自然转动，镜头固定，明亮日光，写实风格。"
- Ambiance T2V EN (9:16) : "Vertical shot, busy Cotonou market street at golden hour, vendors and colorful fabrics, slow dolly forward, cinematic, photorealistic, no text."
- Nourriture I2V EN : "Steam rises slowly, camera orbits a quarter turn, glossy highlights on the dish, shallow depth of field, appetizing, photorealistic."

## Déroulé pas à pas
1. Écrire le plan en français dans le storyboard, traduire en EN (ou ZH si l'EN échoue), une action par clip.
2. Image 720×1280 propre, sujet entier, marge pour le mouvement demandé.
3. Générer, QA frames début/milieu/fin : identité, mains, produit intact, fond stable.
4. Si dérive : raccourcir le prompt, retirer les adjectifs, fixer la caméra, régénérer — ne pas empiler les corrections dans un prompt plus long.
5. Journaliser prompt exact, langue, revise on/off, seed, verdict.

## Pièges
- Prompt français ou franglais ; dialogue demandé au modèle (bouche non synchronisée garantie) : voix off au montage.
- Demander zoom + rotation + marche dans 5 s.
- Redécrire la tenue/le visage en I2V : le modèle réinvente la personne.
- Oublier « no text » sur les plans produit.

## Critères d'acceptation
- Mouvement lisible en 5 s, identité et produit stables sur 3 frames, aucun texte déformé, prompt archivé.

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
