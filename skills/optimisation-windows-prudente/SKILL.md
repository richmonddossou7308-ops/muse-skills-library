---
name: optimisation-windows-prudente
description: Optimiser prudemment un PC Windows 10/11 personnel (performance, confidentialité, batterie, services, bloatware) avec sauvegarde, point de restauration, changements un par un et mesures avant/après. Use when the user asks to speed up, debloat or tweak Windows, mentions optimizerDuck or background services, or wants a safe checklist before running any Windows optimizer. Not for Windows Server hardening (windows-hardening), not for disabling Defender or Windows Update permanently, never run an optimizer binary on Linux or without the owner's explicit go-ahead on his own machine.
---

# Optimisation Windows prudente — méthode avant outil

Skill originale. Contexte déclencheur : optimizerDuck
(github.com/itsfatduck/optimizerDuck), outil gratuit open source
GPL v3 pour Windows 10/11, vérifié le 15 déc. 2026 : 62 réglages
en 7 catégories avec niveau de risque affiché, 47 réglages de
personnalisation, outils intégrés (démarrage, tâches planifiées,
nettoyage disque, suppression d'apps préinstallées), sauvegardes
de retour en arrière, aucun réglage appliqué par défaut, aucune
télémétrie déclarée, exécutable unique sans installation, droits
administrateur requis, binaire non signé (alerte SmartScreen
attendue). La méthode ci-dessous vaut pour cet outil comme pour
tout optimiseur Windows : l'outil ne remplace jamais la prudence.

## Règles non négociables

1. **Jamais sur une machine qui n'est pas celle du propriétaire**,
   jamais sans son accord explicite pour cette session précise.
2. **Jamais désactiver définitivement Microsoft Defender ni
   Windows Update.** Ce sont les deux protections qui comptent le
   plus ; un gain de quelques pourcents ne vaut pas un PC exposé.
   Reporter une mise à jour de quelques jours est acceptable,
   la bloquer ne l'est pas.
3. **Un changement à la fois, mesuré.** Appliquer dix réglages
   d'un coup rend impossible de savoir lequel a cassé le Wi-Fi,
   l'imprimante ou le son, et lequel a réellement aidé.
4. **Réversible ou rien.** Tout réglage sans retour en arrière
   documenté est refusé, sauf décision éclairée du propriétaire.
5. **Aucune promesse de performance chiffrée.** Le gain dépend du
   matériel, de la version de Windows et de l'usage. On mesure
   avant/après sur la même tâche, on ne promet pas de FPS.

## Checklist AVANT (dans cet ordre)

- [ ] Identifier la machine : Windows 10 ou 11, version/build,
      x64 ou ARM64, RAM, SSD ou disque dur, portable ou fixe.
- [ ] Sauvegarder les fichiers importants hors du PC (clé USB,
      disque externe ou cloud). Un point de restauration ne
      protège pas les documents.
- [ ] Créer un **point de restauration système** nommé avec la
      date, et vérifier qu'il apparaît bien dans la liste.
- [ ] Lancer Windows Update jusqu'à « vous êtes à jour », pilotes
      du fabricant installés, redémarrage fait. Optimiser avant
      les mises à jour, c'est voir ses réglages écrasés ensuite.
- [ ] Noter l'état de départ : temps de démarrage chronométré,
      RAM utilisée au repos après 5 minutes, espace disque libre,
      liste des programmes au démarrage. Capture d'écran datée.
- [ ] Vérifier la source de l'outil : dépôt ou site officiel
      uniquement, jamais un miroir « gratuit » trouvé par moteur
      de recherche. Comparer l'empreinte SHA-256 publiée quand
      elle existe ; un binaire non signé déclenche SmartScreen,
      c'est un signal à vérifier, pas un feu vert automatique.
- [ ] Brancher le portable sur secteur pour toute la session.

## Ordre d'application recommandé (du plus sûr au plus risqué)

1. **Démarrage** : désactiver les programmes de démarrage non
   essentiels un par un. Gain le plus visible, risque quasi nul.
2. **Nettoyage disque** : fichiers temporaires, corbeille,
   anciennes installations Windows seulement si la version
   actuelle est stable depuis plus de 10 jours.
3. **Confidentialité** : télémétrie, identifiant publicitaire,
   suggestions de contenu, localisation par application.
   Compromis à expliquer : certaines fonctions (recherche web
   dans le menu Démarrer, recommandations) disparaissent.
4. **Bloatware** : supprimer les applications préinstallées
   jamais utilisées, une par une, en gardant Microsoft Store,
   les runtimes et tout ce qui touche au son, au réseau ou
   aux pilotes. Badge « prudence » = on laisse, sauf certitude.
5. **Services** : ne jamais désactiver un service sans savoir
   qui l'utilise. Les services d'impression, Bluetooth, Wi-Fi,
   audio, mise à jour et sécurité restent actifs. Un service
   d'un ancien programme désinstallé peut partir, après
   vérification du chemin de l'exécutable.
6. **Énergie et batterie** : un plan haute performance sur
   portable coûte de l'autonomie et chauffe ; le réserver au
   branchement secteur. Désactiver la veille prolongée libère
   de l'espace disque mais supprime le démarrage rapide.
7. **Registre, GPU, latence** : catégorie expert uniquement,
   un réglage, un redémarrage, un test. Jamais en lot.

## Checklist APRÈS chaque lot

- [ ] Redémarrer, puis tester : Wi-Fi, son, Bluetooth,
      imprimante si présente, Microsoft Store, Windows Update
      (recherche manuelle de mises à jour), Defender (analyse
      rapide), les 3 logiciels les plus utilisés.
- [ ] Re-mesurer les mêmes chiffres qu'avant : démarrage, RAM
      au repos, espace libre. Écrire le résultat, même nul.
- [ ] Si quelque chose casse : annuler le dernier lot via la
      sauvegarde de retour de l'outil ; si insuffisant, point
      de restauration créé avant la session.
- [ ] Garder le journal : date, réglages appliqués, mesures,
      problèmes. C'est lui qui rend la session suivante sûre.
- [ ] Après une grosse mise à jour Windows, vérifier que les
      réglages voulus sont toujours là avant de les réappliquer.

## Pièges connus à signaler avant de commencer

- Les « 200 services inutiles » des publications virales sont
  un argument marketing : la plupart des services Windows sont
  en démarrage manuel ou déclenché, ils ne consomment rien au
  repos. Le vrai poids vient des programmes au démarrage et
  des applications préinstallées actives.
- Un optimiseur qui demande de couper Defender, le pare-feu ou
  les mises à jour pour « aller plus vite » est à refuser.
- Les nettoyeurs de registre agressifs cassent plus qu'ils
  n'aident ; le registre n'est pas le goulot d'étranglement.
- Sur un Mac ou sous Linux, un outil Windows ne s'exécute pas :
  préparer la checklist ici, appliquer sur le PC Windows du
  propriétaire, avec lui devant l'écran.

## Voisines

- `windows-hardening` : durcissement serveur et conformité,
  pas l'optimisation d'un PC personnel.
- `powershell-windows` : commandes d'administration quand un
  réglage doit se faire à la main et se documenter.
- `pc-hardware-fundamentals` : décider si le vrai problème est
  matériel (RAM, SSD) plutôt que logiciel.
