---
name: accessibility-wcag-mobile-forms-french
description: "Use when: auditing and fixing accessibility of French mobile web forms and checkout flows (labels, focus, contrast, touch targets, error messages). Not for: legal certification claims or native app accessibility audits."
---

# Accessibilité WCAG : formulaires mobiles en français

Skill originale vague 25 lot D, orientée production réelle au Bénin :
construire comme un builder IA type Biela, mais en local gratuit,
avec du code à soi, des quotas connus et aucun paiement sans accord.
Vérifier les prix et quotas sur les pages officielles à la date du
projet : ils changent sans préavis.

## Quand l'utiliser / quand éviter

Use when: auditing and fixing accessibility of French mobile web forms and checkout flows (labels, focus, contrast, touch targets, error messages). Not for: legal certification claims or native app accessibility audits.

## Architecture

- WCAG 2.2 AA comme cible pratique : contraste 4,5:1 texte, focus visible, cibles ≥44 px.
- Chaque champ : label visible lié, aide, erreur en texte (pas que la couleur), aria-describedby.
- Navigation clavier complète, ordre logique, lien d'évitement sur pages longues.
- Textes en français clair, messages d'erreur qui disent comment corriger.

## Étapes concrètes

1. Tester au clavier seul le parcours complet : inscription, panier, paiement.
2. Vérifier contraste des textes sur images et boutons, zoom 200 % sans perte.
3. Ajouter alternatives textuelles utiles, titres hiérarchisés, landmarks.
4. Tester lecteur d'écran (TalkBack/VoiceOver) sur le formulaire principal.
5. Corriger puis retester avec axe/Lighthouse en complément, jamais en remplacement du manuel.

## Pièges

- Placeholder utilisé comme seul label : disparaît à la saisie.
- Erreur signalée uniquement en rouge.
- Texte tapé invisible (couleur = fond) ou autofill illisible : bug vécu, à tester explicitement.
- Modale sans retour arrière ni fermeture clavier.

## Critères testables

- Parcours principal faisable au clavier et au lecteur d'écran, noté étape par étape.
- Zéro violation critique axe sur pages clés.
- Champs lisibles saisis et autofill, sur téléphone réel.

## Prérequis, prix et limites du gratuit

- Outils d'audit gratuits (axe, Lighthouse, lecteurs d'écran intégrés).
- Conformité légale formelle = audit externe payant ; ne pas la promettre gratuitement.
- Aucun compte, aucune clé et aucun abonnement ne sont créés par
  cette skill : toute inscription ou tout paiement exige l'accord
  explicite de l'utilisateur, avec le prix annoncé avant.
- Mobile-first quand il y a une interface : 360 px d'abord, fluidité
  du scroll, zéro débordement de texte, cibles tactiles ≥ 44 px,
  test sur téléphone réel avant de déclarer terminé.

## Livrable attendu

Un résultat vérifié et mesuré (chiffres, captures ou logs), les
limites restantes écrites noir sur blanc, et la prochaine étape
payante éventuelle chiffrée — jamais présentée comme gratuite.

## Checklist de mise en production

- Variables d'environnement de production distinctes de celles de test.
- Secrets absents du dépôt, des logs et du code livré au navigateur.
- Sauvegarde récente restaurée une fois, pas seulement créée.
- Parcours critique testé sur téléphone réel en réseau mobile.
- Erreurs surveillées : logs consultés après le premier déploiement.
- Quotas gratuits notés avec leur date de réinitialisation.
- Prix et frais affichés au client égaux aux montants réellement débités.
- Page de contact ou WhatsApp fonctionnelle en cas de blocage client.
- Retour arrière possible : version précédente ou procédure écrite.
- Limites restantes annoncées au client avant validation finale.
- Aucune donnée de test présentée comme une vraie donnée client.
- Documentation courte remise : accès, renouvellements, seuils payants.
