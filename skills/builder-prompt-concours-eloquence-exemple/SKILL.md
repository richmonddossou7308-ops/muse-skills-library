---
name: builder-prompt-concours-eloquence-exemple
description: "Use when: building or prototyping a contest/registration site like the INSTI Lokossa reading-eloquence competition in an AI builder — public site, admin publishing, 1 100 FCFA SASPay registration, receipt. Not for: inventing jury/dates/texts/links, publishing unvalidated content, or replacing the production sites without validation."
---

# Exemple complet — concours d'éloquence en lecture (INSTI Lokossa)

Cas réel : concours d'éloquence en lecture à l'INSTI Lokossa, Club RFI
FEUESTIM, lancement le mercredi 20 janvier 2027 à 18h30, inscription
1 100 FCFA via SASPay, vidéo YouTube du candidat, grille de notation /100,
10 finalistes. Les sites de production (public + admin, base partagée)
vivent en code propre ; ce prompt sert à prototyper ou à tester un builder
sur un besoin d'inscription payante avec administration.

## Faits et interdits du cas
- Coordinateur Paul Sonagnon BOGNON ; comité AGOSSOU Great et Bienvenue
  MEGNONHOU, cartes séparées.
- 4 phases : Sélection, Qualification, Pré-finale, Finale ; plus de 100
  participants attendus ; inscription 1 100 FCFA (frais éventuels affichés
  avant paiement, total exact montré au candidat).
- Zéro démo, zéro donnée test présentée comme réelle ; contenus publics
  publiés uniquement via le compte admin (états Brouillon/Publié).
- Ne jamais inventer : textes à lire, liens WhatsApp/Facebook, salle, jury,
  date limite. Si l'admin ne les a pas publiés, afficher « pas encore
  publié » proprement.
- Paiement vérifié côté serveur avant de confirmer l'inscription ; reçu
  téléchargeable après paiement confirmé.

## Prompt complet prêt à adapter
```text
Crée le site d'un concours d'éloquence en lecture à l'INSTI
Lokossa, Bénin, avec espace public et espace admin séparés.
Public (sans compte) : accueil (présentation, phases Sélection /
Qualification / Pré-finale / Finale, lancement 20 janvier 2027
18h30 à l'INSTI Lokossa), règlement, texte à lire, jury, comité
(coordinateur et membres en cartes séparées), inscription.
Inscription : formulaire candidat (nom, téléphone, e-mail, niveau),
acceptation du règlement, lien vidéo YouTube, puis paiement de
1 100 FCFA par Mobile Money via SASPay ; total exact affiché avant
paiement ; confirmation et reçu uniquement après vérification du
paiement côté serveur ; un candidat ne voit jamais les données
d'un autre.
Admin (connexion requise, rôles coordinateur/comité) : publier ou
mettre en brouillon chaque contenu public (règlement, texte à lire,
jury, liens, salle, date limite), liste des candidats et états de
paiement, export CSV. Rien de public n'apparaît sans publication
admin explicite ; les contenus non publiés affichent un état
« pas encore publié » côté public.
Données : aucun contenu inventé ; si une information n'est pas
fournie, état vide propre. Aucune donnée de démonstration.
Design : Brand Kit joint, mobile d'abord, zéro texte qui déborde,
retour visible sur chaque panneau, formulaires lisibles y compris
autofill, français, montants en FCFA, images légères, aucun
filigrane, défilement fluide.
Interdits : paiement confirmé sans vérification serveur, inscription
gratuite contournant le paiement, jury/dates/textes inventés,
données candidats publiques.
Vérifie : inscription complète jusqu'au paiement test, reçu émis,
contenu en brouillon invisible côté public, candidat incapable de
voir un autre candidat, aucun débordement à 360px.
Commence par Accueil public + Inscription, puis attends validation.
```

## Leçon générale
Un site d'inscription payante cumule les trois risques du builder : argent,
données personnelles, contenu officiel. Le prompt les traite en règles
dures et en tests, pas en souhaits. Si le builder ne peut pas prouver la
vérification serveur du paiement et l'isolation des candidats, le prototype
reste une maquette et la production passe en code propre — c'est exactement
le trajet suivi par ce concours.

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
