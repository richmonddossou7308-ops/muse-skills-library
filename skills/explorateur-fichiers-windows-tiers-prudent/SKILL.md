---
name: explorateur-fichiers-windows-tiers-prudent
description: Évaluer et tester prudemment un explorateur/gestionnaire de fichiers Windows tiers (double panneau, onglets, aperçu Espace type Quick Look, archives comme dossiers, moteur de copie maison, remplacement de l'Explorateur par défaut, boîtes Ouvrir/Enregistrer détournées) comme RustyFiles, Files, Directory Opus ou Total Commander : licence, signature du binaire, source officielle unique, faux sites avec mineur, annulation/corbeille, vérification de copie, intégration shell réversible, fichier verrouillé par un processus. Use when the user sends a Windows file manager or Explorer replacement, or asks why a file cannot be deleted/moved. Not for overlay customization (personnalisation-windows-reversible-sans-injection), not for debloat (optimisation-windows-prudente), never download or run the binary without the owner's go-ahead on his own PC, never mass-move originals on first test.
---

# Explorateur de fichiers Windows tiers, en prudent

Skill originale. Contexte déclencheur : RustyFiles
(github.com/gelenmedya/rustyfiles), vérifié le 15 déc. 2026 :
MIT, créé le 7 nov. 2026, environ 11 600 étoiles, 3 361
commits, 61 releases en cinq semaines, un développeur, code
écrit en grande partie avec des outils IA assumés, plus de
4 000 tests automatisés annoncés. Windows 11 x64/ARM64
(Windows 10 non testé), macOS bêta signé/notarisé, Linux en
cours sans téléchargement. Installeur Windows **non signé**
au 15 déc. 2026 (certificat SignPath Foundation en attente),
Defender peut le signaler comme trojan (faux positif selon
l'auteur, rapporté à Microsoft, scans VirusTotal liés aux
notes de version, SHA-256 affiché par GitHub). Faux site
rustyfiles.org servant une copie avec mineur de crypto
caché, signalé par le projet : source officielle unique,
Releases du dépôt, rustyfiles.com, winget, Scoop,
SourceForge.

## Pourquoi un explorateur tiers est un outil à risque élevé

Il touche à tout : copie, déplacement, suppression,
renommage en masse, archives, corbeille, associations de
fichiers, boîtes Ouvrir/Enregistrer des autres applications,
parfois remplacement du shell. Un bug ne fait pas que
planter une fenêtre : il peut perdre, écraser ou mal
placer des fichiers. La jeunesse du projet compte plus que
ses étoiles : cinq semaines d'existence et des releases
quasi quotidiennes signifient un produit qui change vite,
même avec beaucoup de tests.

## Vérifications avant tout essai

1. **Source** : uniquement les Releases du dépôt officiel
   ou les canaux nommés par le projet. Un site sosie, un
   commentaire GitHub qui demande de coller une commande
   PowerShell, un « fix » dans une issue : malware jusqu'à
   preuve du contraire, ne jamais exécuter.
2. **Signature** : non signé = SmartScreen « Windows a
   protégé votre PC » attendu ; vérifier le SHA-256 affiché
   par GitHub et le rapport VirusTotal de la note de
   version avant de cliquer « Exécuter quand même ». Ne
   jamais désactiver Defender pour forcer.
3. **Licence et modèle** : MIT gratuit ici ; Directory
   Opus est payant, Total Commander shareware, Files
   gratuit open source. Le prix ne dit pas la maturité.
4. **Télémétrie/réseau** : lire PRIVACY.md. Ici : aucune
   télémétrie annoncée, connexions seulement à la demande
   (mises à jour depuis Releases, FTP/SFTP, transfert
   local type Ferry désactivé par défaut, modules
   additionnels téléchargés seulement sur clic avec contrôle
   SHA-256). Tout module réseau doit rester opt-in.
5. **Réversibilité** : désinstallation propre, retour des
   associations et des boîtes de dialogue à Windows,
   procédure de secours documentée si les fichiers sont
   supprimés sans désinstaller (clés de registre CLSID
   orphelines = boîtes Ouvrir/Enregistrer cassées partout).

## Fonctions à prouver, pas à croire

- **Double panneau + onglets** : copie/déplacement vers
  l'autre panneau, comparaison des deux dossiers,
  sessions sauvegardées.
- **Aperçu Espace** (DirectLook ici) : vidéo/audio avec
  lecteur intégré, images, texte/code coloré, contenu
  d'archives, carte de détails sinon ; programme séparé,
  peut aussi servir dans l'Explorateur natif.
- **Annulation/refaire** : renommages, copies, déplacements,
  suppression vers la corbeille. Tester l'annulation sur
  des copies avant de lui confier des originaux.
- **Moteur de copie maison** : conflits (remplacer, ignorer,
  garder les deux), pause/reprise, vérification octet par
  octet optionnelle, plafond de débit. Les benchmarks de
  l'auteur (une seule machine haut de gamme, ses propres
  mesures) ne se transposent pas à un portable modeste :
  refaire le test intégré sur le PC réel.
- **Archives comme dossiers** : ZIP/7z/RAR/tar/ISO lus,
  édition seulement dans certains formats ; vérifier le
  comportement par défaut au double-clic et le réglage
  pour rendre la main à 7-Zip ou autre outil habituel.
- **Recherche indexée** : index des noms de fichiers sur
  le disque, journal NTFS lu sans droits admin ; vérifier
  ce qui est exclu (caches, node_modules, .git) et la
  taille de l'index.
- **Remplacement par défaut** (Win+E, Ce PC, corbeille,
  boîtes Ouvrir/Enregistrer, voire shell complet, dock,
  bureau) : expérimental ici, désactivé par défaut.
  L'activer en dernier, un niveau à la fois, après des
  jours d'usage stable en simple fenêtre à côté de
  l'Explorateur natif.

## Fichier verrouillé : « utilisé par un autre programme »

Ne pas attribuer la fonction à un outil sans preuve dans
sa documentation officielle : le README de RustyFiles au
15 déc. 2026 ne documente pas de détection du processus
verrouillant au clic droit. Les routes prouvées :

- **PowerToys File Locksmith** (Microsoft, gratuit) :
  clic droit, « Unlock with File Locksmith », liste les
  processus, « Restart as administrator » pour voir ceux
  des autres utilisateurs, fin de tâche possible.
- **Moniteur de ressources** intégré : resmon, onglet
  Processeur, section Descripteurs associés, chercher le
  nom du fichier.
- **Process Explorer / handle.exe** (Sysinternals,
  Microsoft) : recherche de handle, fermeture de handle
  à manier avec prudence.
- Fermer proprement l'application qui tient le fichier
  vaut mieux que tuer le processus ou fermer le handle,
  qui peut corrompre le fichier en cours d'écriture.

## Méthode d'essai sûre sur le PC du propriétaire

1. Sauvegarde des dossiers importants et point de
   restauration avant installation.
2. Version portable ou installation sans droits admin
   d'abord ; ne pas activer « gestionnaire par défaut »,
   ni les boîtes de dialogue, ni le dock/shell.
3. Dossier de test avec des **copies** : petits et gros
   fichiers, noms accentués, archives, vidéo 720p.
   Copier, déplacer entre panneaux, renommer en masse,
   supprimer vers la corbeille, annuler chaque opération,
   vérifier les conflits de noms.
4. Comparer un déplacement réel seulement après ces
   preuves, jamais de déplacement de masse d'originaux
   au premier essai.
5. Surveiller les mises à jour automatiques silencieuses :
   un explorateur qui se met à jour seul chaque jour doit
   rester désinstallable et réversible à tout moment.
6. Garder l'Explorateur Windows natif comme référence :
   onglets et aperçu existent déjà, sans risque
   d'intégration ; le tiers doit prouver un gain réel
   (double panneau, aperçu Espace, archives, vitesse sur
   gros dossiers) pour justifier sa place.

## Signaux d'arrêt

- Faux site ou miroir non nommé par le projet, commande
  PowerShell à coller, demande de désactiver l'antivirus.
- Perte ou écrasement de fichier pendant les tests sur
  copies, annulation qui ne restaure pas, boîtes de
  dialogue cassées sans procédure de retour.
- Télémétrie ou réseau non documentés, module qui
  s'installe sans clic explicite.
