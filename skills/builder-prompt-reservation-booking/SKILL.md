---
name: builder-prompt-reservation-booking
description: "Use when: prompting an AI app builder to create a booking app — services, availability slots, deposits via Mobile Money, reminders, cancellation rules. Not for: restaurant/hotel reservation research, calendar scheduling between people (scheduling), or ticketing platforms."
---

# Prompt builder — réservation (booking)

Une app de réservation réussit ou échoue sur trois règles : pas de double
réservation du même créneau, confirmation claire pour le client, et règle
d'annulation connue avant de payer. Le reste (calendrier joli, photos) est
secondaire. Le prompt doit imposer ces règles, car le builder génère
volontiers un calendrier sans verrouillage.

## Cadrage
- **Ressource réservable** : personne (coiffeur, médecin), salle, véhicule,
  table, créneau de cours. Nommer la ressource et sa capacité par créneau.
- **Disponibilités** : jours et heures d'ouverture, durée par service,
  temps de battement entre rendez-vous, jours fermés, délai minimum avant
  réservation, horizon maximum (ex. 30 jours).
- **Acompte** : aucun, partiel ou total ; Mobile Money via SASPay/
  Flutterwave au Bénin ; que devient l'acompte en cas d'annulation selon
  le délai (remboursé, conservé, reporté) — écrit avant le paiement.
- **Confirmation** : écran + message WhatsApp/e-mail récapitulatif avec
  date, heure, lieu, service, montant restant. Rappel la veille si le
  canal le permet, sans envoi de masse non consenti.
- **Côté prestataire** : vue du jour, blocage manuel d'un créneau, annulation
  avec motif, liste des clients attendus avec téléphone.

## Gabarit prêt à copier
```text
Crée une app de réservation mobile d'abord pour {activité} à {ville}.
Objectif : réserver un créneau en moins d'une minute, sans compte
obligatoire, avec confirmation immédiate.
Services réels : {nom, durée, prix FCFA}. Horaires : {jours/heures},
fermé {jours}, battement {minutes} entre rendez-vous, réservation
possible de {délai min} à {horizon max} à l'avance.
Écrans client : 1) Services : liste avec prix FCFA et durée.
2) Créneaux : calendrier, seuls les créneaux libres sont choisissables,
les complets sont grisés et non cliquables. 3) Coordonnées : nom,
téléphone WhatsApp, note facultative. 4) Paiement de l'acompte
{montant/règle} par Mobile Money ({SASPay/Flutterwave}) ou paiement
sur place selon le service. 5) Confirmation : récapitulatif complet,
bouton WhatsApp, lien d'annulation/report.
Règle d'annulation affichée avant paiement : {règle exacte}.
Écrans prestataire (connexion requise) : agenda du jour/semaine,
bloquer un créneau, annuler avec motif, clients du jour + téléphones.
Règles dures : un créneau confirmé ne peut pas être réservé une
deuxième fois, même en cas de double clic ou de deux clients en même
temps ; créneau en cours de paiement verrouillé {minutes} minutes.
Design : Brand Kit ci-joint ; zéro débordement ; retour partout ;
formulaires lisibles ; français ; prix en FCFA.
Interdits : créneaux inventés hors horaires, confirmation sans
récapitulatif, acompte sans règle d'annulation affichée.
Vérifie : réserver le dernier créneau libre puis tenter le même avec
un autre téléphone → refus propre ; annuler dans le délai → créneau
libéré ; prestataire bloque un créneau → invisible côté client.
Commence par Services + Créneaux + Confirmation, puis validation.
```

## Fuseau et formats
Heures en heure locale du Bénin (WAT, UTC+1), dates en français
(« samedi 20 décembre »), téléphone au format +229. Un créneau affiché dans
un autre fuseau est la première cause de rendez-vous manqués dans les apps
générées par défaut en UTC.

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
