---
name: lecture-critique-scripts-debloat-generes
description: Lire critiquement, avant toute exécution, un script de debloat/durcissement généré dans le navigateur (Debloat.net, fork de privacy.sexy, presets Standard/Strict/All, .bat/.sh relisible) : vérifier chaque commande, profils agressifs, risques Windows Update/Store/Defender/pilotes/services/hosts, retour arrière réel ou illusoire, journal et application par petits lots. Use when the user sends a debloat script generator or a generated .bat/.sh and asks if it is safe to run. Not for GUI optimizers like optimizerDuck (optimisation-windows-prudente), not for reversible appearance overlays (personnalisation-windows-reversible-sans-injection), never execute a generated script on Linux or without the owner's explicit go-ahead on his own machine.
---

# Lecture critique de scripts de debloat générés

Skill originale. Contexte déclencheur : Debloat.net
(debloat.net, github.com/Turtlecute33/Debloat.net), vérifié
le 15 déc. 2026 : fork indépendant et maintenu de
privacy.sexy (undergroundwires, original non maintenu),
**AGPL-3.0** comme l'original, dépôt créé le 23 juil. 2026,
1 001 commits, 72 étoiles, 12 releases, environ 1 300
réglages (920+ Windows, 190+ macOS, 170+ Linux), presets
Standard/Strict, catégorie « Privacy over security » exclue
des presets sûrs, seul « All » la sélectionne. Scripts
construits dans le navigateur, aucun compte, choix non
envoyés selon l'auteur ; seule requête externe déclarée :
pageview Umami auto-hébergé sans cookie. Assistance IA
assumée pour code/recherche/doc, revue contre la doc
constructeur revendiquée. La transparence du script est
un vrai avantage ; elle ne rend pas chaque commande sûre.

## Différence avec un optimiseur graphique

- optimizerDuck et consorts : binaire à exécuter, réglages
  appliqués par l'outil, sauvegardes internes ; la confiance
  porte sur le binaire non signé.
- Générateur de scripts : texte relisible ligne par ligne
  avant exécution, diff possible, journal exact de ce qui
  sera fait ; la confiance porte sur **chaque commande** et
  sur le site qui l'a générée. Un script relu vaut mieux
  qu'un binaire opaque, à condition de le relire vraiment.

## Relire le script, dans cet ordre

1. **En-tête et élévation** : demande admin/sudo, variables,
   chemins, journalisation, arrêt sur erreur ou continuation
   aveugle après échec.
2. **Téléchargements** : toute URL, tout `Invoke-WebRequest`,
   `curl`, `bitsadmin`, exécution de code distant
   (`iex`, `eval`, pipe vers shell) = refus sauf source
   officielle vérifiée et empreinte.
3. **Registre et stratégies** : clés modifiées, valeurs,
   portée utilisateur ou machine ; une stratégie peut
   verrouiller un réglage et survivre au « revert ».
4. **Services et tâches planifiées** : nom exact, type de
   démarrage avant/après ; ne jamais couper à l'aveugle
   mise à jour, sécurité, réseau, audio, impression,
   Bluetooth, pilotes.
5. **Suppression d'applications** : paquets AppX/winget
   nommés un par un ; garder Microsoft Store, runtimes,
   codecs, outils du fabricant liés au matériel ; Edge,
   OneDrive, Xbox, Widgets, Outlook ont des dépendances
   réelles selon l'usage.
6. **Fichier hosts** : domaines bloqués listés ; un hosts
   agressif casse activation, mises à jour, télémétrie
   utile au diagnostic, parfois des services légitimes.
7. **Nettoyages** : historiques, caches, journaux =
   **irréversibles** par nature ; les séparer du reste et
   les décider en connaissance de cause.
8. **Retour arrière** : chaque réglage a-t-il son inverse
   dans le script « revert », ou seulement un retour au
   défaut Microsoft qui écrase aussi les choix antérieurs
   du propriétaire ? Tester le revert sur un petit lot.

## Profils : le vrai danger est le preset

- **Standard** : point de départ seul acceptable ; il vise
  à garder applications et services fonctionnels.
- **Strict** : plus de confidentialité, casse possible de
  fonctions (recherche, recommandations, synchronisation,
  Recall/Copilot/Click to Do selon l'usage réel).
- **All / « Privacy over security »** : peut désactiver
  Defender, mises à jour automatiques ou protections
  réseau : **refus par défaut** sur un PC personnel ;
  confidentialité contre sécurité est un mauvais échange
  sans menace précise et documentée.
- Un preset n'est jamais relu « en bloc » : exporter le
  script, le lire, retirer tout ce qui n'est pas compris,
  puis appliquer par lots thématiques séparés.

## Méthode d'application sûre

- [ ] Sauvegarde fichiers hors PC + point de restauration
      nommé daté, vérifié dans la liste ; portable sur secteur.
- [ ] Windows Update à jour et redémarrage fait avant, pour
      ne pas mélanger effets de mise à jour et du script.
- [ ] Script téléchargé depuis le site officiel uniquement,
      conservé tel quel avec date et preset dans un journal ;
      jamais exécuter une version reçue par messagerie.
- [ ] Lot 1 minimal (télémétrie/identifiant pub), redémarrage,
      tests : Wi-Fi, son, Store, Windows Update manuel,
      Defender analyse rapide, 3 logiciels principaux.
- [ ] Lots suivants un par un : bloatware nommé, hosts,
      durcissement UAC/AutoRun/réseau ; jamais services,
      pilotes et sécurité dans le même lot.
- [ ] Après chaque lot : journal (commandes, résultat,
      problèmes), mesures si performance visée, décision
      garder/revert avant le lot suivant.
- [ ] Après une grosse mise à jour Windows : vérifier ce
      qui a été réactivé avant de réappliquer quoi que ce soit.

## Signaux d'arrêt

- Commande incomprise, URL de téléchargement, suppression
  de Defender/Update/Store, désactivation de pilotes ou
  de services réseau/sécurité, hosts sans liste lisible,
  aucun revert pour un réglage machine, script différent
  de celui relu (régénéré entre-temps).
- Promesse d'anonymat ou de confidentialité totale : un
  script de réglages ne garantit ni l'une ni l'autre,
  l'auteur honnête le dit lui-même.

## Voisines

- `optimisation-windows-prudente` : optimiseurs graphiques
  (optimizerDuck), ordre sûr et mesures avant/après.
- `personnalisation-windows-reversible-sans-injection` :
  couches d'apparence type FluidWin, pas de scripts système.
- `windows-hardening` : durcissement serveur/conformité.
- `powershell-windows` : comprendre/exécuter une commande
  précise à la main, documentée.
