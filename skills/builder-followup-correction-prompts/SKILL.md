---
name: builder-followup-correction-prompts
description: "Use when: writing follow-up prompts to fix or extend an AI-builder app without breaking what works — one change per prompt, citing the broken rule, protecting validated screens, regression checks. Not for: the initial build prompt (builder-prompt-anatomy-spec-complete) or debugging hand-written code outside a builder."
---

# Prompts de suivi et de correction dans un builder

La première génération est rarement le problème ; ce sont les corrections en
chaîne qui dégradent une app de builder : chaque prompt flou (« rends ça plus
beau », « corrige les bugs ») réécrit des écrans validés et consomme des
tokens. Une correction efficace est chirurgicale : un changement, un
périmètre, une protection, une vérification.

## Règles d'or
1. **Un changement par prompt.** Deux demandes sans rapport = deux prompts,
   sinon l'agent en traite une et dégrade l'autre.
2. **Citer la règle violée**, pas seulement le symptôme : « le prix s'affiche
   en dollars, or le Brand Kit impose FCFA partout » donne à l'agent le
   critère de réussite.
3. **Protéger l'existant** : nommer les écrans validés à ne pas toucher.
   Les builders réécrivent volontiers tout le fichier pour un détail.
4. **Décrire le résultat observable**, pas la technique : « sur 360 px, le
   bouton Commander reste visible sans défilement horizontal » plutôt que
   « utilise flexbox ».
5. **Exiger une vérification** : l'agent liste ce qu'il a changé et confirme
   les tests d'acceptation touchés ; relire cette liste avant de valider.
6. **Sauvegarder avant les gros changements** : commit/export du projet
   avant un prompt qui touche données, auth ou paiement, pour pouvoir
   revenir en arrière.

## Gabarits par type de correction
```text
CORRECTION CIBLÉE — Écran {nom}, élément {élément}.
Problème observé : {symptôme précis, taille d'écran}.
Règle à respecter : {ligne du Brand Kit / règle métier}.
Résultat attendu : {comportement observable}.
Ne modifie aucun autre écran ; en particulier ne touche pas à
{écrans validés}. Liste les fichiers/écrans modifiés à la fin.
```
```text
AJOUT DE FONCTION — Ajoute {fonction} à l'écran {nom}.
Comportement : {déclencheur → résultat → cas d'erreur}.
Données : {champs, exemples réels}. Prix en FCFA, français.
Conserve le design et les écrans existants ; retour visible depuis
le nouvel élément. Vérifie : {test concret} et confirme que
{fonction existante} marche toujours.
```
```text
RÉGRESSION — Depuis le dernier changement, {fonction} ne marche plus :
{symptôme}. Elle marchait avant. Restaure son comportement
{description} sans défaire {changement récent à conserver}.
Explique la cause en une phrase avant de corriger.
```

## Symptômes fréquents et formulation qui marche
- **Texte qui déborde** : nommer l'écran, la largeur (360 px), l'élément ;
  exiger retour à la ligne ou troncature propre avec accès au texte complet.
- **Données inventées réapparues** : exiger la suppression nommée (« retire
  les 3 avis fictifs de l'accueil ») et rappeler l'interdit général.
- **Paiement repassé en carte/dollars** : citer la règle locale (FCFA,
  Mobile Money SASPay/Flutterwave, WhatsApp) et demander la vérification
  de tout le parcours d'achat, pas seulement du bouton.
- **Lenteur** : demander chargement paresseux des images, 720p, pagination
  des listes ; mesurer avant/après sur téléphone.
- **Écran sans retour** : lister chaque panneau concerné, exiger un retour
  qui ramène à l'écran précédent exact.

## Quand arrêter de corriger par prompts
Si la même correction échoue trois fois, le problème est structurel (données
codées en dur, auth absente, template inadapté) : exporter le code et passer
en code propre, ou repartir d'un prompt complet, coûte moins cher que la
quatrième tentative. Voir builder-vs-code-propre-decision.

## Contrôle avant de valider la génération
- Tester sur téléphone réel (360-390 px), tablette et ordinateur : aucun texte
  ne déborde de sa carte, aucun bouton coupé, aucun chevauchement.
- Chaque panneau, modale et écran secondaire a un retour visible (flèche,
  « Retour », fermeture) qui ramène exactement à l'écran précédent.
- Le texte tapé dans les formulaires reste lisible, y compris l'autofill
  du navigateur ; les libellés ne disparaissent pas quand on écrit.
- Défilement fluide : pas d'images/vidéos lourdes qui démarrent toutes en
  même temps, chargement paresseux des médias hors écran.
- Prix en FCFA avec séparateur de milliers (ex. 15 000 F), jamais en euros
  ni en dollars pour un public béninois, sauf demande explicite.
- Aucune donnée inventée : prix, numéros, dates et avis viennent du client ;
  si une information manque, afficher un état vide propre, pas un faux contenu.
- Aucun filigrane sur les visuels et vidéos livrés ; vidéo en 720p par défaut.
