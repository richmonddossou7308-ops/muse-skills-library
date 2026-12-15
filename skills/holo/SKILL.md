# Holo — Ton bureau devient des boutons

Source : projet de JustinGamer191 (Justin Sun), github.com/JustinGamer191/Holo, 690+ étoiles, gratuit, licence MIT. Guide en français : guides.0xloucash.xyz (Holo - ton bureau devient des boutons).

Holo écoute le micro de ton MacBook et transforme les quatre zones de bureau autour de lui en **boutons programmables**. Tu tapes en haut à gauche, ça ouvre ton dashboard. En bas à droite, ça prend un screenshot.

## Ce qu'il faut savoir avant

- **Mac uniquement, macOS 14 minimum.** Ne marche pas sur Windows.
- **Le micro interne du MacBook est obligatoire** : Holo refuse les micros externes (casque, AirPods, micro USB), car la calibration dépend du micro utilisé.
- **Early access / prototype** : la détection peut demander plusieurs essais avant d'être fiable.
- **Batterie** : l'app reste ouverte en permanence pour écouter le micro, donc elle consomme de la batterie. La quitter quand on ne s'en sert pas, surtout en déplacement.
- **100 % local, aucune connexion internet.** Vérifié par l'auteur du guide (8 769 lignes lues) : app sandboxée par macOS, aucun droit réseau, aucun appel réseau dans le code, aucun accès aux mots de passe / clés SSH / trousseau, signée et notarisée par Apple, audio jeté par défaut (pas d'enregistrement). Pas de LLM, pas d'API externe, entièrement déterministe.

## Comment ça marche

Le bureau autour du MacBook est découpé en quatre zones : arrière-gauche, arrière-droite (côté écran), avant-gauche, avant-droite (côté trackpad). Le micro capte le son du tap, l'analyse localement, devine de quelle zone il vient, et déclenche l'action assignée.

## Installation

1. Télécharger **Holo.dmg** sur github.com/JustinGamer191/Holo/releases/latest, l'ouvrir, glisser **Holo.app** dans Applications. Si macOS râle au premier lancement : clic droit sur l'app → Ouvrir, puis confirmer (le .dmg n'est pas signé, mais l'app à l'intérieur l'est et est notarisée).
2. Autoriser le micro au premier lancement (Réglages Système → Confidentialité et sécurité → Microphone si refusé par réflexe).
3. **Calibrer** : 40 exemples, 10 taps par zone. Toujours taper au même endroit dans chaque zone, avec la même force et le même type de tap, dans le silence, avec la même position d'ordinateur que l'usage normal, avec le même doigt. L'app rejette les taps trop faibles, trop bruyants ou saturés et dit lesquels refaire. La calibration est liée à ce bureau, cette pièce, ce micro, cette position : changer de table ou de pièce = refaire un profil.
4. **Assigner les actions** : screenshot (l'usage n°1), ouvrir une application, ouvrir un site web, ouvrir un fichier ou un dossier, lancer un Raccourci macOS, jouer un son, copier ou dire un texte. Par défaut, chaque zone est en « visuel uniquement » (détection visible, aucune action) tant qu'on ne lui assigne rien — parfait pour tester la calibration. Commencer par deux zones (avant-gauche et avant-droite, les plus faciles à viser), ajouter les zones arrière plus tard.
5. **Mesurer** : évaluation sur 60 taps (précision par zone, latence, matrice de confusion).

## Dépannage

- Aucun tap détecté : vérifier l'autorisation micro et que le micro interne est bien sélectionné.
- Il confond deux zones : recalibrer la zone faible, taper plus loin du centre, plus distinctement.
- Ça marchait, ça ne marche plus : changement de bureau, de pièce ou de position → refaire un profil.
- Trop de faux déclenchements : calibrer dans un environnement plus silencieux.
- Batterie qui descend vite : normal, l'écoute est continue — quitter l'app quand on ne s'en sert pas.

## Vérifier avant d'installer (bonne habitude)

Pour n'importe quel projet open source : lire le code avant d'installer, vérifier les appels réseau, l'exfiltration de données, l'exécution de commandes cachée, les accès au trousseau / clés SSH / fichiers personnels, le code obfusqué, les permissions demandées et la signature. Donner le verdict clairement avant de continuer, ne rien installer sans validation.

## Pour l'utilisateur ([nom])

Holo est macOS uniquement : il ne sert que s'il a un Mac (macOS 14+). Sur son environnement actuel (Linux/Windows/téléphone), ce n'est pas utilisable. À garder comme référence si un Mac arrive un jour.
