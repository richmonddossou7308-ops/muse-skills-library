---
name: reanimation-vieux-telephone-os-alternatif
description: "Réanimer un vieux téléphone ou une tablette abandonnée avec un OS alternatif (postmarketOS/Nura, LineageOS, /e/OS, Cheip OS et équivalents) sans briquer l'appareil ni perdre ses comptes. Use when: « mon vieux téléphone ne reçoit plus de mises à jour », installer Linux sur un téléphone, ROM alternative, postmarketOS, LineageOS, /e/OS, Waydroid sur petit matériel, bootloader déverrouillable. Not for: contourner un verrouillage opérateur/FRP, débloquer un appareil volé ou d'origine inconnue, installer sur le téléphone principal contenant banque, Mobile Money ou 2FA sans sauvegarde et plan de retour prouvés."
---

# Réanimation d'un vieux téléphone par un OS alternatif

Un OS alternatif ne ressuscite pas un téléphone par magie : il remplace le
logiciel, pas les pilotes manquants. Le verdict se joue appareil par
appareil, fonction par fonction, jamais sur la promesse générale du projet.

## 1. Identifier l'appareil exact avant tout

- Modèle commercial, nom de code interne, variante régionale, SoC, RAM,
  stockage, version du bootloader. Deux téléphones au même nom commercial
  peuvent exiger des images différentes ; une image pour la mauvaise
  variante est la première cause de brique.
- État réel : batterie gonflée ou fatiguée, écran, port USB, boutons,
  microSD. Un OS léger ne répare pas une batterie morte.
- Propriété légitime et comptes : l'appareil doit être à l'utilisateur,
  déconnecté de ses comptes, sans verrouillage FRP/opérateur à contourner.
  Refuser tout déblocage d'appareil d'origine inconnue.

## 2. Lire la fiche appareil, pas la page d'accueil

Pour chaque candidat (postmarketOS/Nura, LineageOS, /e/OS, Cheip OS…),
relever sur la fiche officielle de l'appareil exact :

- Statut du port : officiel, communauté, test, en cours, abandonné, et
  date de la dernière mise à jour de la fiche.
- Tableau des fonctions une par une : appels, SMS, données mobiles, GPS,
  caméra, NFC, veille profonde, Wi-Fi, Bluetooth, audio, charge, capteurs,
  empreinte. « Supporté » peut vouloir dire « démarre jusqu'à un shell ».
- Noyau : mainline (pilotes libres, mises à jour durables) ou downstream
  (noyau constructeur figé, blobs propriétaires, correctifs limités).
- Mainteneur nommé ou projet d'une seule personne, rythme des releases,
  canal de mises à jour signées, politique de sécurité publiée.

## 3. Choisir la route selon l'usage visé

- Téléphone encore utilisable au quotidien avec apps Android : ROM Android
  alternative établie (LineageOS, /e/OS) si l'appareil exact est listé,
  car appels, caméra et apps y fonctionnent le plus souvent.
- Appareil secondaire, expérimentation, Linux réel : postmarketOS/Nura ou
  équivalent mainline, en acceptant des fonctions manquantes.
- Coque légère récente sur base mainline (type Cheip OS) : seulement si
  l'appareil exact figure en statut prêt/officiel, pas en « en cours ».
- Aucune fiche pour l'appareil exact : pas d'installation. Porter un
  appareil est un projet de noyau, pas une installation.

## 4. Réalisme matériel

- RAM : une interface native légère peut être fluide sur 1 Go, mais un
  conteneur Android type Waydroid consomme à lui seul une large part de
  cette RAM ; apps Android lentes, une à la fois, swap compressé utile
  mais pas miraculeux. Ne jamais promettre « toutes les apps Android ».
- Stockage : image système, conteneur Android et apps exigent plusieurs
  Go ; microSD lente = système lent.
- Veille profonde absente = autonomie effondrée, même écran éteint.
  C'est un critère éliminatoire pour un usage quotidien.
- Batterie ancienne : mesurer l'autonomie réelle avant de conclure.

## 5. Installation sans brique

- Sauvegarde complète hors de l'appareil, comptes déconnectés, 2FA et
  Mobile Money jamais uniquement sur l'appareil sacrifié.
- Déverrouillage du bootloader : étape la plus risquée, souvent
  irréversible, efface les données, peut annuler la garantie et, si
  interrompue, laisser l'appareil sans démarrage. Batterie chargée,
  câble fiable, aucune interruption.
- Installeur web (WebUSB/fastboot dans le navigateur) : pratique mais
  exige un navigateur compatible, un PC, et la même prudence qu'un
  flash manuel ; vérifier que l'image vient du dépôt officiel et que
  les mises à jour sont signées.
- Plan de retour écrit avant de commencer : image d'origine, outil de
  restauration du constructeur, double démarrage si proposé. Si aucun
  retour n'est documenté, l'appareil est sacrifiable ou on s'abstient.
- Jamais sur le téléphone principal contenant banque, Mobile Money,
  WhatsApp principal ou codes 2FA sans appareil de secours fonctionnel.

## 6. Confidentialité et sécurité, preuves contre slogans

- « Sans compte, sans pub, sans analytics » : vérifier licence du code,
  politique de sécurité, chiffrement du disque présent ou « en cours »,
  démarrage vérifié, isolation des apps, accès debug.
- Mises à jour signées et fréquentes valent mieux qu'une promesse de
  durée par un mainteneur unique ; noter qui signe et ce qui se passe
  si le projet s'arrête.
- Apps Android via conteneur : les services Google, la banque et le
  paiement sans contact y échouent souvent (attestation d'intégrité).

## 7. Verdict à rendre

Toujours conclure par : appareil exact supporté ou non, fonctions qui
marchent et manquent, route recommandée ou abstention, risques
d'installation, et usage honnête (principal, secondaire, expérimentation,
recyclage en lecteur média/alarme/cadre photo). Ne jamais garantir
appels, autonomie ou apps bancaires sans fiche appareil à l'appui.
