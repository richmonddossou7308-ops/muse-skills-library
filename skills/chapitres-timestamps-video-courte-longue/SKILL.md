---
name: chapitres-timestamps-video-courte-longue
description: Produire des chapitres horodatés corrects pour YouTube (règle 0:00, minimum trois chapitres, dix secondes minimum) et des repères de scènes pour vidéos courtes où les chapitres natifs n'existent pas, sans spoiler le cliffhanger. Activer pour « chapitres », « timestamps », « minutage », « sommaire de la vidéo ». Ne pas activer pour la description complète (voir description-video-fr-en-benin) ni pour le montage lui-même. Voisines : chapter-timestamps (générique anglophone), chapter-architect.
---

# Chapitres et timestamps vidéo

## Règles YouTube à respecter à la lettre
- Le premier chapitre commence obligatoirement à 0:00.
- Minimum trois chapitres, chacun d'au moins dix secondes.
- Un timestamp par ligne, format m:ss ou h:mm:ss, ordre croissant strict.
- Titres courts (3-6 mots), descriptifs, sans majuscules criardes.
- Si une règle casse, YouTube ignore tous les chapitres : vérifier avant de livrer.
## Méthode depuis le montage fini
1. Lire la durée réelle du fichier (ffprobe) ; ne jamais estimer une durée de mémoire.
2. Repérer les ruptures réelles : changement de lieu, arrivée d'un personnage, révélation, retournement.
3. Placer le timestamp au début de la scène, pas au milieu d'une réplique.
4. Nommer le chapitre par ce qui commence, pas par ce qui se termine.
5. Dernier chapitre : nommer l'enjeu (« Le choix de Nadia »), jamais la réponse.
## Méthode depuis un script (avant montage)
- Estimer avec le débit réel de la voix utilisée, mesuré sur un extrait, pas un débit théorique.
- Marquer chaque timestamp « estimé » dans la livraison et exiger une re-vérification sur le fichier final.
- Prévoir des chapitres de secours fusionnés si une scène saute au montage.
## Vidéos courtes (Reel, TikTok, Shorts)
Pas de chapitres natifs cliquables : utiliser des repères textuels dans la description seulement si la vidéo dépasse environ 60 secondes et comporte de vraies scènes distinctes. Sinon, une ligne « Reste jusqu'à la fin : {promesse} » vaut mieux qu'un faux sommaire.
## Gabarit
```text
Chapitres :
0:00 {accroche}
0:42 {premiere_scene}
1:35 {complication}
2:48 {retournement_sans_spoiler}
4:10 {choix_final}
```
## Anti-spoiler série
- Le titre du dernier chapitre pose la question, il ne donne jamais la réponse du cliffhanger.
- Éviter les noms de personnages dont l'apparition est la surprise.
- Pour [chaîne] en parties de 48 s : pas de chapitres, la description porte l'accroche et la question.
## Contrôles
- 0:00 présent, au moins trois lignes, écarts d'au moins dix secondes.
- Dernier timestamp inférieur à la durée réelle.
- Aucun titre ne révèle la fin ; relecture à voix haute des seuls titres : l'histoire doit rester mystérieuse.

## Procédure pas à pas
1. Mesurer la durée réelle du fichier final.
2. Lister les scènes avec leur heure de début observée.
3. Fusionner les scènes trop courtes pour respecter dix secondes.
4. Nommer chaque chapitre par l'action qui commence.
5. Vérifier 0:00, trois chapitres minimum, ordre croissant.
6. Relire les titres seuls pour traquer tout spoiler.
7. Coller le bloc dans la description et contrôler l'affichage après envoi.
## Erreurs fréquentes
- Premier timestamp différent de 0:00 : chapitres ignorés.
- Titre qui révèle le retournement ou le cliffhanger.
- Timestamps estimés depuis le script, jamais re-vérifiés sur le montage.
- Trop de chapitres sur une vidéo courte : bruit inutile.
- Heures au format ambigu, par exemple 1.35 au lieu de 1:35.

## Livraison attendue
- Le résultat principal en premier, prêt à utiliser, sans préambule inutile.
- Le réseau et le compte exact concernés, écrits en toutes lettres.
- L'heure proposée ou réelle en WAT quand le temps compte.
- Les réserves et limites en phrases courtes, jamais cachées en note de bas de page.
- Ce qui reste à décider par [nom], formulé en une seule question si possible.
- Aucun chiffre sans source ; « non mesuré » quand la donnée manque.
- Aucune promesse de vues, d'abonnés ou de classement.
## Articulation avec les autres skills du groupe
- Description et légende se préparent avant le tableau de validation.
- Le commentaire épinglé se prépare en même temps que la légende.
- La matrice des réseaux dit où l'on peut réellement publier.
- Le tracking et le journal commencent dès la première publication vérifiée.
- Les métriques alimentent le calendrier du mois suivant.
- Les garde-fous comptes priment sur toutes les autres étapes en cas de conflit.

## Garde-fous permanents (contexte [nom], Bénin)
- Délégation active : Instagram @[compte] et Facebook [nom] [nom] pour [chaîne], 2 posts/jour, parties vérifiées seulement.
- TikTok @[compte] : rien ne part avant le feu vert explicite de [nom] pour la première vidéo (prévue 15 déc.) ; aucun engagement simulé ou automatisé, jamais.
- [boulangerie] : aucune publication Facebook/Instagram sans accord explicite nommant les comptes ; le nom personnel de [nom] n'apparaît dans aucune publication [boulangerie], contact affiché « [boulangerie] » uniquement.
- PlugKit est en pause : ne pas proposer carte bancaire ni abonnement comme étape par défaut.
- Ne jamais inventer prix, dates, liens, statistiques ou résultats ; écrire « non mesuré » quand la donnée manque.
- Horaires en WAT (Africa/Porto-Novo) ; créneaux [chaîne] : matin 9h-11h fort, après-midi 15h-17h fort, soir 18h-20h faible sur ce compte.
- Avant d'affirmer « publié », relire la publication en direct et donner l'URL réelle.
