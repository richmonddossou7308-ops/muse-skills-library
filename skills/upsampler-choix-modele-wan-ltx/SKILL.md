# Upsampler gratuit — choix du modèle (vérifié 13 déc. 2026)
Source : https://upsampler.com/free-video-generator-no-signup (FAQ et section modèles).
## Tableau de décision
- Wan 2.2 14B : meilleure qualité visuelle des 4, le plus lent, accepte une dernière frame (first+last frame = raccords de série contrôlés). Audio : aucun annoncé (traiter comme muet, voix off au montage). Choix par défaut pour un clip client 5 s I2V vertical où le visage/produit doit tenir.
- Wan 2.2 5B : le plus rapide, ratios personnalisés. Pour brouillons, plans décor/mouvement simple, tester un prompt avant de brûler le quota en 14B/LTX 2.5.
- LTX 2.5 : audio synchronisé généré avec l'image (ambiance, effets, parole possible mais à écouter/valider), défaut de la page, mais ~2x le quota de LTX 2.3 ; étalon officiel ~3 clips de 2 s/jour. Réserver aux plans où le son natif compte vraiment.
- LTX 2.3 : audio aussi, moitié de quota de LTX 2.5 : meilleur rapport itérations/jour quand on veut du son.
## Stratégie quota (minutes GPU/jour, pas un nombre de clips garanti)
1. Tester le prompt en 2 s sur Wan 5B ou LTX 2.3.
2. Générer le clip utile en 5 s une seule fois, sur le modèle final.
3. Si échec qualité et quota épuisé : basculer Flow/Vids/LoreMotion/Movoa le jour même, réessayer Upsampler le lendemain. Ne pas multiplier les comptes/IP.
- Durée : 2-5 s seulement en gratuit. Résolution : 480-512p portrait/paysage, 640-768 carré ; fps gratuit non publié (mesurer).
## Pièges
- Le modèle par défaut LTX 2.5 brûle le quota le plus vite : le changer consciemment avant chaque génération.
- Audio LTX en anglais/aléatoire possible : ne jamais livrer sans écoute ; couper et remplacer par voix off/musique validées si doute.
- Wan muet ≠ défaut : c'est le comportement attendu, prévoir la piste audio au montage.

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
