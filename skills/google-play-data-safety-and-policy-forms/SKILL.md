---
name: google-play-data-safety-and-policy-forms
description: >
  Use when filling Google Play Console declarations: Data safety section, target API level, sensitive permission declarations, account deletion requirement, closed testing for new personal accounts, and honest store costs. Not for listing copy/ASO or building the AAB itself.
---

# Google Play Console : formulaires de conformité sans rejet

## Coûts et délais honnêtes
Compte développeur Google Play : 25 $ une fois. Vérification d'identité
obligatoire, parfois plusieurs jours. Pour les nouveaux comptes personnels,
un test fermé avec au moins 12 testeurs pendant 14 jours continus est exigé
avant l'accès à la production : intégrer ce délai au planning, ne pas
promettre une publication « demain ».

## Section Sécurité des données (Data safety)
Déclarer ce que l'app collecte et partage réellement, y compris via les SDK
tiers (analytics, crash, publicité, paiement) : la déclaration couvre le
comportement du binaire, pas seulement votre code.
1. Inventorier chaque donnée : type (e-mail, localisation, identifiants),
   collecte ou partage, finalité, caractère obligatoire ou optionnel.
2. Chiffrement en transit : oui seulement si tout passe en HTTPS, SDK compris.
3. Suppression de compte : si l'app permet de créer un compte, fournir une
   suppression dans l'app ET une URL web de demande de suppression, déclarée
   dans la console. C'est un motif de rejet fréquent.
4. Cohérence : la politique de confidentialité, la fiche et le formulaire
   doivent raconter la même histoire ; les incohérences déclenchent des rejets.

## Niveau d'API cible
Google impose chaque année un `targetSdkVersion` minimal récent pour les
nouvelles apps et mises à jour. Monter le target peut changer des
comportements (permissions, arrière-plan, notifications) : prévoir une passe
de test à chaque montée, pas un simple changement de numéro.

## Permissions sensibles : justifier ou retirer
- Localisation en arrière-plan, SMS/appels, accessibilité, overlay,
  `QUERY_ALL_PACKAGES`, stockage large : déclaration spécifique + parfois
  vidéo de justification ; refus si la fonction principale ne l'exige pas.
- Principe : demander la permission la plus étroite (photo picker plutôt que
  accès complet aux médias, localisation approximative si elle suffit).
- Chaque permission demandée à l'exécution doit avoir un bénéfice visible
  au moment de la demande.

## Autres déclarations fréquentes
- Public cible et contenu : âge visé, présence d'enfants = exigences
  renforcées (politique Familles) ; ne pas cocher « enfants » par défaut.
- Publicité : déclarer si l'app contient des annonces, SDK publicitaire inclus.
- Contenu généré par les utilisateurs : modération, signalement, blocage
  attendus si commentaires/chat publics.
- Santé, finance, VPN, gouvernement : politiques sectorielles spécifiques,
  vérifier avant de concevoir l'app, pas après le rejet.

## Parcours de publication sain
1. Test interne (équipe) -> test fermé (testeurs réels) -> production par
   déploiement progressif (10 %, 50 %, 100 %) avec surveillance des crashs.
2. Lire les rapports pré-lancement (appareils réels Google) : crashs et
   problèmes d'accessibilité y sont visibles avant les utilisateurs.
3. En cas de rejet : lire le motif exact, corriger, répondre dans la console
   avec ce qui a changé ; ne pas resoumettre à l'identique en espérant.

## Critères de validation
- Formulaire Data safety aligné avec les SDK réellement embarqués.
- Suppression de compte fonctionnelle dans l'app et via URL déclarée.
- Aucune permission sensible sans justification écrite et testée.
- Délai de test fermé intégré au planning si compte personnel récent.
