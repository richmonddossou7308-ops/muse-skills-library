# Flyne — paire première / dernière frame (vérifié 13 déc. 2026)
## Contrainte officielle
- Formulaire gratuit flyne.ai : 0 image (texte seul) ou exactement
  2 images ordonnées, première frame puis dernière frame.
- Une seule image n'est pas acceptée ; c'est la principale friction
  par rapport à Flow/Vids/Movoa (1 image suffit là-bas).
- Prompt obligatoire décrivant le mouvement entre les deux frames,
  2 000 caractères max, ratio 9:16 pour le vertical.
## Fabriquer la deuxième frame depuis une seule photo
1. Recadrage/zoom : dernière frame = crop resserré 9:16 de la même
   photo (effet push-in produit, visage, plat). Simple et fidèle.
2. Édition image : générer la frame de fin avec l'outil image habituel
   (produit ouvert, main qui présente, sourire, décor allumé) en gardant
   même personnage, même tenue, même lumière.
3. Deux photos réelles du même sujet (avant/après, fermé/ouvert,
   plan large/plan serré) : le meilleur cas, transition lisible.
4. Même image deux fois : possible techniquement mais mouvement souvent
   faible ou boucle ; seulement pour un micro-mouvement (vapeur, lumière)
   avec prompt explicite, tester et comparer.
- Préparer les deux frames en 9:16 avant upload (720x1280 ou plus) :
  le modèle travaille en 480p, partir d'une source propre et nette.
- Garder sujet centré, marges de sécurité haut/bas pour sous-titres et
  motion design ; aucun texte prix/logo dans les frames.
## Enchaîner un long montage en clips de 5 s
1. Clip N : frames A -> B. Extraire la dernière frame réelle du clip N
   téléchargé (ffmpeg -sseof) ; elle devient la première frame du clip N+1.
2. Préparer la frame de fin du clip N+1 (crop/édition/photo suivante).
3. Prompt de continuité : même décor, même lumière, action unique
   suivante, caméra cohérente avec le clip précédent.
4. Le sans-cap Flyne permet de régénérer le maillon raté sans perdre
   les autres ; ne jamais forcer un raccord visiblement cassé.
5. Au montage : coupes franches sur l'action, ou micro-fondu 3-4 frames
   si léger saut ; voix off entière par-dessus, images synchronisées
   sur la voix, jamais l'inverse mot à mot.
## Pièges
- Frames trop différentes (décor, visage, tenue) : morphing visible,
  personnage qui change ; rapprocher les deux frames.
- Frames quasi identiques + prompt ambitieux : le modèle invente,
  déformation ; réduire l'action demandée à un seul geste.
- Texte, étiquette, prix dans l'image : déformé en 480p ; compositing
  motion design après upscale.
- Mains et visages en gros plan : inspecter frame par frame, régénérer
  (gratuit sans cap) plutôt que livrer un défaut.
## Exemples de paires (contexte Bénin)
- Pâtisserie : plateau entier -> part présentée en gros plan.
- Boutique tissus : rouleau fermé -> tissu déployé qui ondule.
- Montre : boîtier fermé -> montre au poignet, lumière qui glisse.
- Série : personnage de dos -> même personnage se retourne (frames
  éditées, même tenue, consentement si vraie personne).

## Règles non négociables (utilisateur)
- Sortie livrée 720p par défaut (720x1280 vertical), jamais 1080p sauf demande explicite.
- Long montage = clips de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré ; outil gratuit filigrané écarté, on passe au suivant.
- Consentement réel pour visage, voix et produit d'une vraie personne.
- Voix off gardée entière, jamais découpée mot à mot pour forcer la synchro.
- Aucun paiement, compte ou clé sans accord explicite ; quotas annoncés honnêtement.
- Aucun contournement : pas de bot, pas de rotation d'IP, pas de multi-comptes,
  pas de résolution de captcha automatisée (vérification faite à la main).
## Critères d'acceptation
- Frames extraites et inspectées (visage, mains, texte, 4 coins filigrane).
- Durée, résolution, fps, piste audio, poids mesurés par ffprobe avant annonce.
- Limite réelle dite : 480p natif upscalé, pas du 720p natif.
- Journal : date, route, prompt, paire d'images, file observée, verdict par clip.
