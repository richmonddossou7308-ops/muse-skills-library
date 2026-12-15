# BotGo — protocole de test contrôlé (13 déc. 2026)

## Préconditions
- Accord explicite utilisateur pour créer UN compte gratuit (Google/email).
- Aucune carte, aucun abonnement, aucun essai payant.
- Désactiver Public Visibility avant la première génération si possible.
- Image de départ non sensible : personnage [nom] validé ou produit réel
  déjà public ; jamais photo client, document concours, visage tiers
  sans consentement écrit.
- Noter solde de crédits avant génération (montant quotidien non publié).

## Génération test
1. Modèle gratuit BotGo Video 2.5 Flash uniquement.
2. Image-to-video, ratio 9:16, cible 720x1280, durée 5 s.
3. Prompt court : sujet, action unique, caméra fixe ou travelling lent,
   décor Cotonou, lumière, aucun texte à l'écran demandé.
4. Personnage : rasé de près, même visage/tenue que l'image de départ.
5. Lancer UN clip ; chronométrer file d'attente et génération.
6. Noter crédits avant/après et coût affiché (référence 10 crédits/vidéo).
7. Télécharger immédiatement le fichier original.

## Vérifications obligatoires
- ffprobe : durée, résolution réelle, fps, codec, audio présent ou non.
- Frames début/milieu/fin + quatre coins : filigrane visible ou non,
  logo, texte incrusté, marques invisibles suspectes.
- Visage cohérent, pas de barbe apparue, mains correctes, produit intact.
- Mouvement fluide, pas de morphing, raccord première/dernière frame.
- Visibilité : la création apparaît-elle dans Explore public ?
- Refaire le contrôle après téléchargement, pas seulement l'aperçu web.

## Verdicts possibles
- Propre 720p sans filigrane : candidat maillon chaîne gratuite,
  droits commerciaux à clarifier par écrit avant pub client.
- Filigrané ou <720p : brouillons seulement, hors livrable.
- File interminable ou crédits insuffisants pour 1 clip/jour : écarter.
- Public par défaut non désactivable : aucun asset client, tests génériques.

## Journal
- Date, modèle, prompt, réglages, crédits, temps, ffprobe, verdict.
- Mettre à jour REGISTRE-OUTILS.md section BotGo avec le résultat mesuré.
- Ne jamais automatiser le site (CGU : bots/scripts interdits).

## Prompt test recommandé
- Sujet : jeune homme africain rasé de près, chemise propre, sourire calme.
- Action : il marche lentement vers la caméra puis s'arrête et regarde l'objectif.
- Décor : rue de Cotonou en journée, lumière naturelle, arrière-plan net.
- Caméra : plan vertical stable, léger travelling avant, aucun zoom brutal.
- Interdits : texte, logo, sous-titres, barbe, changement de visage ou tenue.
- Produit [boulangerie] : vrai produit au centre, main stable, fond boulangerie flou.
- Une seule action par clip de 5 secondes, jamais deux scènes enchaînées.
- Garder le même prompt pour comparer BotGo aux autres outils gratuits.
- Archiver image de départ, prompt, clip et frames de contrôle ensemble.
- Répéter le test un autre jour avant de compter sur le quota quotidien.

## Réserve et réexamen
- Revérifier prix, quotas et droits à chaque usage, offres changeantes.
- Dater toute mesure et conserver la source officielle consultée.
- En cas de contradiction marketing/CGU/tarifs, retenir le plus restrictif.
- Ne jamais transformer une annonce « illimité » en promesse de livraison.
- Signaler à l'utilisateur tout écart entre annonce et fichier réel.
- Reclasser l'outil après test : livrable, brouillon ou écarté.
