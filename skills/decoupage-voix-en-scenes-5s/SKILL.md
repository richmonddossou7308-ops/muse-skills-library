---
name: decoupage-voix-en-scenes-5s
description: "Activer pour transformer une transcription horodatée en liste de plans image-to-video d'environ 5 s prêts à générer, avec prompt et image de base par plan. Ne pas activer pour le montage final ni pour la génération elle-même. Voisines : dessin-anime-depuis-voix-enregistree, talking-720p-pipeline-assembly, video-clip-pipeline."
---

# Découpage d'une voix en scènes de 5 secondes

## Objet
Produire la liste de plans qui servira de commande de génération :
chaque plan dure environ 5 s, porte une seule action lisible et
sait exactement quelle phrase il illustre. Un plan qui contient deux
actions ou deux lieux est un plan raté d'avance.

## Méthode
1. Partir des segments Whisper : début, fin, texte, personnage.
2. Regrouper les segments courts d'un même personnage et d'un même
   lieu jusqu'à approcher 5 s sans couper une phrase en plein milieu.
3. Couper les segments longs sur une pause naturelle ou un changement
   d'action, jamais sur un mot accentué.
4. Pour chaque plan, écrire : décor, cadrage, action unique, geste
   de départ calé sur le premier mot, état de sortie.
5. Assigner l'image de base : personnage de référence, décor réel
   tracé depuis photo si lieu réel, tenue de la scène.
6. Rédiger le prompt d'animation : sujet, action, caméra, lumière,
   durée demandée, interdictions explicites (barbe, texte inventé,
   personnage supplémentaire).
7. Marquer les plans sensibles : bouche visible en gros plan,
   foule, mains, écriture lisible, changement de lieu.

## Fiche plan, champs obligatoires
- plan_id stable, par exemple P03, jamais renuméroté après génération.
- debut_s et fin_s dans la voix, texte exact couvert.
- image_base : chemin du fichier, pas une description vague.
- prompt_animation : texte complet envoyé à l'outil.
- outil_prevu et outil_repli, dans l'ordre de la chaîne gratuite.
- statut : a_generer, genere, rejete, remplace, monte.
- motif_rejet quand il existe : barbe, visage changé, décor faux,
  bouche désynchronisée, filigrane.

## Découpages à éviter
- Un plan par phrase quand les phrases durent une seconde : l'épisode
  devient un diaporama saccadé.
- Un plan de 10 s « parce que l'outil le propose » : la consigne
  durable est plusieurs clips de 5 s assemblés.
- Couper sur un nom propre ou un prix : l'élément nommé doit rester
  dans le plan qui le montre.
- Changer de décor sans transition écrite dans la fiche plan.

## Estimation de charge
Compter les plans avant de promettre un horaire : 12 plans par
épisode et 2 épisodes par jour font 24 générations, quotas gratuits
compris. Si le compte dépasse la capacité du jour, le dire avant de
commencer et proposer l'ordre de priorité des plans.

## Livrable de cette étape
Un tableau de plans complet, relisible par quelqu'un d'autre, où
chaque seconde de voix appartient à exactement un plan et chaque
plan sait quelle image et quel prompt le produiront. Le montage ne
commence pas tant qu'une seconde de voix reste orpheline.

## Exemple de regroupement
Trois répliques de 1,2 s, 1,8 s et 1,6 s du même personnage dans
la même cour forment un plan de 4,6 s avec un seul geste continu.
La réplique suivante, dite par l'autre personnage depuis la rue,
ouvre un nouveau plan même si elle ne dure que 2 s : le lieu et
le locuteur ont changé, le spectateur doit le voir.
## Vérification du tableau
- Somme des durées de plans égale à la durée de voix, à 0,2 s près.
- Aucun plan sans personnage principal nommé.
- Aucun prompt contenant deux lieux ou deux actions principales.
- Les plans sensibles sont comptés et leur repli est déjà choisi.
- L'ordre des plan_id suit l'ordre de la voix, sans trou.
