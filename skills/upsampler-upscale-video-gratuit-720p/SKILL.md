# Upsampler — upscale vidéo gratuit (vérifié 13 déc. 2026)
Source : https://upsampler.com/free-video-upscaler-no-signup
## Limites officielles
- Sans compte, sans pub, sans filigrane. Entrée MP4/WebM/MOV, 720p max sur le plus long côté, 50 Mo.
- RelayVSR (diffusion, détail reconstruit stable) : 5 s max, GPU partagés, quota quotidien ~1-2 clips courts/jour, file possible.
- GAN (super-résolution rapide) : 10 s max, même quota GPU partagé.
- Real-ESRGAN : tourne dans le navigateur sur la machine de l'utilisateur, jamais uploadé, aucune limite quotidienne ni file, 10 s max, sortie MP4 ~1080p avec son d'origine ; modèle ~10 Mo téléchargé au 1er usage ; quelques minutes sur GPU, beaucoup plus long sur CPU seul (barre de progression, annulable).
- Reset quota GPU : sous 24 h. Sortie toujours MP4.
## Choix pratique 720x1280
1. Clip Upsampler 5 s portrait 480-512p → RelayVSR si quota intact (meilleur détail), sinon Real-ESRGAN navigateur.
2. Downscale propre vers 720x1280 (jamais livrer 1080p par défaut), vérifier netteté visage/texte, flicker entre frames.
3. Clip sensible/confidentiel : Real-ESRGAN uniquement (aucun upload).
4. Échec/artefacts : pipeline local (RIFE + Real-ESRGAN ONNX CPU déjà installé, ffmpeg lanczos) plutôt que payer.
## Honnêteté
- L'upscale reconstruit, il n'invente pas le détail absent ; sources très compressées/mouvement latéral rapide = gain faible, artefacts possibles.
- Ne pas downscaler une source propre pour « rentrer » dans la limite 720p : ré-encodage = détail perdu (conseil officiel).
- Interpolation fps ≠ upscale : outil séparé, ne pas confondre.

## Règles non négociables (utilisateur, Bénin)
- Sortie livrable 720p vertical 720x1280, clips image-to-video de 5 s enchaînés ; jamais 1080p sauf demande explicite (downscale si l'upscale rend ~1080p).
- Aucun filigrane visible livré ; si un filigrane apparaît à l'export réel, écarter le clip, ne pas rogner un logo.
- Aucun paiement, aucun compte (Upsampler ou Hugging Face), aucune clé sans accord explicite de l'utilisateur.
- Aucun contournement : pas de multi-comptes, rotation IP/VPN pour quota, script/bot/scraping (les Terms Upsampler interdisent l'accès automatisé hors API), pas de fausse identité.
- Consentement réel pour visage/voix/produit d'une vraie personne ; pas d'usurpation, pas de contenu explicite ni impliquant des mineurs (interdits Upsampler, filtre automatique).
- Voix off gardée entière, jamais découpée mot à mot ; l'audio natif LTX ne remplace pas la voix off validée sans écoute.
- Annoncer honnêtement : natif 480-512p upscalé ≠ 720p natif ; quota consommé ; ce qui est mesuré vs estimé.
## Vérification avant annonce
- ffprobe : durée, résolution, fps, audio présent/absent, poids. Frames extraites inspectées (visage, mains, texte, 4 coins filigrane).
- Relire la page officielle le jour même : modèles, quota et prix changent vite. Dater tout chiffre.
