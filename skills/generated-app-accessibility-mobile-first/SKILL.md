---
name: generated-app-accessibility-mobile-first
description: "Use when: corriger les défauts d'accessibilité et de mise en page mobile typiques des apps générées : débordements de texte, zones tactiles, contraste, navigation clavier, retour partout. Not for: un audit WCAG complet et formel (voir a11y-audit et accessibility)."
---

# Accessibilité et mobile-first des apps générées

Les builders produisent des écrans pensés bureau, textes qui débordent sur téléphone, boutons trop petits et contrastes faibles. Règles de la maison : mobile-first, zéro débordement, retour possible partout, texte saisi toujours lisible. Cette skill les applique aux apps générées.

## 1. Mobile d'abord

- Tester à 360 px de large d'abord, puis tablette et bureau ; aucun défilement horizontal.
- Textes longs réels (noms, prix en FCFA, descriptions complètes) : rien ne déborde de son panneau, rien n'est tronqué sans voie pour tout lire.
- Zones tactiles confortables, espacées ; actions principales atteignables au pouce.
- Champs de formulaire : texte saisi et autocomplété lisibles, clavier adapté (téléphone, e-mail, montant).

## 2. Accessibilité de base

- Contraste suffisant texte/fond, y compris sur images et dégradés.
- Libellés associés aux champs, messages d'erreur explicites et pas seulement en couleur.
- Navigation clavier complète, focus visible, ordre logique.
- Alternatives textuelles pour les images porteuses d'information ; décoratives ignorées.
- Respect du mouvement réduit pour les animations lourdes.

## 3. Parcours et retour

- Chaque panneau, modale et étape a une voie de retour claire ; aucune impasse.
- États vides, chargement et erreur soignés : l'utilisateur sait toujours où il en est.
- Confirmation avant actions destructrices, annulation quand c'est possible.

## 4. Vérification

- Parcours critiques effectués au téléphone réel ou émulé, pas seulement redimensionnés.
- Zoom texte à 200 % sans perte de contenu ni chevauchement.
- Captures avant/après des écrans corrigés dans le rapport.

## Porte de sortie (checklist)

- [ ] 360 px sans débordement
- [ ] Contraste et libellés vérifiés
- [ ] Retour partout
- [ ] Parcours testés sur mobile

## Pièges à éviter

- Tester seulement en plein écran bureau.
- Tronquer les descriptions pour faire rentrer.
- Erreurs signalées par la seule couleur.

## Contexte maison

- Utilisateur : [nom] [nom] (Bénin) ; apps clients et concours, Next.js, Neon/Supabase, SASPay/Flutterwave en FCFA.
- Règles : fluide premium, zéro débordement de texte, retour possible partout, mobile-first, aucun filigrane promis sans vérification.
- Honnêteté : prix, quotas et limites vérifiés sur la source officielle et datés ; aucun paiement, compte ou clé créé sans accord explicite ; jamais plusieurs comptes gratuits.

## Procédure pas à pas

1. Définir le périmètre exact avant de commencer : quelle app, quel environnement, quelles données, quel niveau d'accès.
2. Rassembler les preuves existantes : export du code, captures, journaux, rapports précédents datés.
3. Appliquer les contrôles de cette skill dans l'ordre, du plus risqué au plus cosmétique.
4. Noter chaque constat avec son emplacement précis (écran, fichier, table ou parcours) et sa gravité.
5. Corriger ou faire corriger, puis rejouer le contrôle qui a échoué, pas seulement relire la promesse.
6. Clore par un verdict écrit : conforme, conforme avec réserves datées, ou bloqué avec raisons.

## Rapport de livraison attendu

- Périmètre et date du contrôle, version du code ou de l'app examinée.
- Constats classés bloquant / majeur / mineur, chacun avec preuve observable.
- Corrections appliquées et résultat du re-contrôle pour chaque constat.
- Réserves restantes assumées, avec échéance et responsable.
- Décision finale explicite : déployer, déployer avec réserves, ou ne pas déployer.

## Quand escalader à l'utilisateur

- Un constat touche l'argent réel, les données personnelles ou les accès admin.
- La correction exige un paiement, un nouveau compte, une clé ou un changement de plan.
- Le builder impose une limite (quota, modèle, déploiement) qui empêche de finir proprement.
- Deux options valables s'opposent (coût contre qualité, vitesse contre sécurité) : présenter les deux chiffrées.
- Le doute subsiste sur la propriété du code, un filigrane ou une clause des CGU avant usage commercial.
