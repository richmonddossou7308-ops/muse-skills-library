# Prompt VideoPlus Fast 5 s (vérifié 13 déc. 2026)
## Contexte
- VideoPlus Fast Free (videoplus.ai) : 5 s, 720p, 0 crédit, sans compte,
  modèle sous-jacent non divulgué. Prompt court et concret = meilleur
  contrôle, comme pour tout image-to-video 5 s.
## Formule
[Sujet + un seul mouvement] + [caméra : un seul geste] + [environnement
qui bouge légèrement] + [rythme] + [ce qui doit rester inchangé].
Exemple : « The woman smiles and slowly turns her head to camera, gentle
push-in, soft light flicker in background, calm pace, keep face, outfit
and product label unchanged. »
## Règles de prompt
- Un seul mouvement principal par clip de 5 s ; découper les actions
  longues en plusieurs clips enchaînés au montage.
- Anglais recommandé ; phrases courtes, verbes visibles, pas d'abstrait.
- Toujours verrouiller : visage, tenue, produit, logo, composition 9:16.
- Jamais demander texte, prix, numéro ou sous-titres dans le clip :
  le modèle déforme les lettres ; tout texte va en motion design.
- Personne réelle : consentement d'abord ; pas de dialogue/lip-sync
  promis sur le Fast (audio non garanti), voix off ajoutée au montage.
- Variantes : régénérer avec un seul paramètre changé (caméra OU geste),
  journaliser le prompt gagnant ; le 0 crédit sert à itérer, pas à spammer.
## QA avant acceptation
Frames début/milieu/fin : identité stable, mains correctes, produit non
déformé, aucun filigrane aux 4 coins, résolution mesurée 720x1280 visée.
Sinon rejeter et régénérer ou passer à l'outil suivant de la chaîne.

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
- Limite réelle dite honnêtement, jamais présentée comme mieux qu'elle n'est.
- Journal : date, service/page, modèle affiché, prompt, file observée, verdict par clip.
## Exemples prêts à adapter
- Produit : « Slow orbit around the perfume bottle, light reflections
  moving on glass, calm premium pace, keep bottle shape and label unchanged. »
- Personne (consentement requis) : « She smiles, blinks naturally and
  tilts her head slightly, gentle push-in, keep face and outfit unchanged. »
- Nourriture : « Steam rises slowly from the dish, camera drifts closer,
  warm light, keep dish, plate and table setting unchanged. »
- Lieu : « Clouds drift over the street, flags flutter in wind, slow
  pan right, keep buildings and signs unchanged. »
## Erreurs qui ruinent un clip de 5 s
- Empiler trois actions : le modèle fusionne les membres et les visages.
- Demander un changement de tenue, d'âge ou de décor : identité perdue.
- Prompt négatif long sans positif clair : décrire ce qui doit arriver.
- Image de départ floue ou texte petit : le mouvement amplifie les défauts.
- Recadrer après coup un clip pensé horizontal : préparer le 9:16 avant.
