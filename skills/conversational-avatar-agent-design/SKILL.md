---
name: conversational-avatar-agent-design
description: >-
  Use when designing an interactive talking avatar agent: speech recognition, dialogue model, voice synthesis and avatar rendering with a latency budget, interruptions and fallbacks. Not for a pre-rendered presenter video or simulating a real person without consent and disclosure.
version: 1.0.0
---

# Agent avatar conversationnel conception

Concevoir l'agent avant de choisir la brique : un avatar interactif est une chaîne temps réel (micro, ASR, modèle de dialogue, TTS en flux, rendu visage, transport WebRTC), et l'expérience se joue sur la latence totale et la gestion des interruptions, pas sur la beauté d'une image fixe.

## Quand l'utiliser / ne pas l'utiliser
Use when designing an interactive talking avatar agent: speech recognition, dialogue model, voice synthesis and avatar rendering with a latency budget, interruptions and fallbacks. Not for a pre-rendered presenter video or simulating a real person without consent and disclosure.

## Prérequis réels
- Budget latence cible écrit : viser une première réponse audible rapide, mesurer chaque étage séparément, ne jamais annoncer un chiffre non mesuré sur son matériel
- ASR français testé sur accents et bruit réels des utilisateurs visés, pas seulement sur voix studio
- TTS en flux phrase par phrase, voix licenciée ou consentie, prononciation des noms propres vérifiée
- Rendu avatar compatible flux : MuseTalk temps réel sur gros GPU, ou boucles LivePortrait + bouche, ou réponses pré-rendues pour les questions fréquentes
- Transport : WebRTC pour le direct navigateur, repli audio seul si le réseau chute
- Divulgation claire dès l'accueil : l'utilisateur parle à un avatar IA, pas à la personne représentée

## Méthode
1. Cartographier les tours de parole : écoute, réflexion visible (idle), réponse, interruption par l'utilisateur (barge-in) qui coupe voix et bouche ensemble
2. Découper la réponse du modèle en phrases courtes envoyées au TTS dès la première phrase complète, sans attendre le texte entier
3. Pré-rendre les réponses fréquentes et les messages d'attente pour masquer la latence des cas rares
4. Prévoir les replis : ASR incertain = reformulation, réseau faible = audio + sous-titres, rendu en panne = voix seule
5. Journaliser latences par étage et taux d'interruption réussie, pas seulement la satisfaction déclarée
6. Tester avec de vrais utilisateurs francophones, bruit de rue et connexion mobile inclus

## Paramètres et réglages qui comptent
- Seuil de détection de fin de phrase : trop court coupe l'utilisateur, trop long donne une impression de lenteur
- Longueur de phrase TTS : courte pour démarrer vite, assez longue pour une prosodie naturelle
- Idle pendant la réflexion : regard et micro-mouvements, jamais bouche qui parle sans voix
- File d'attente des phrases annulable dès l'interruption

## Pièges fréquents
- Optimiser le visage et ignorer 2 secondes de silence avant la réponse
- Bouche qui continue après une interruption : défaut immédiatement perçu comme faux
- Voix clonée d'une personne réelle sans consentement explicite pour l'interactif
- Promettre du temps réel sur un GPU qui rend en différé

## Critères qualité avant livraison
- Première syllabe rapide et mesurée, interruptions propres voix + image
- Aucune phrase parlée sans bouche synchronisée, aucun silence figé
- Repli audio testé en conditions réseau dégradées

## Limites honnêtes
Sans GPU serveur adapté, livrer un mode semi-interactif honnête : questions choisies, réponses pré-rendues, plutôt qu'un faux direct saccadé. Coûts serveur et API à chiffrer avant engagement.

## Contexte utilisateur
- Public francophone, souvent mobile : tester en 720p, son du téléphone, connexion réelle.
- Sans filigrane et gratuit ou open source de préférence ; signaler tout GPU, compte ou crédit requis avant de commencer.
- Ne jamais inventer prix, promesse, témoignage ou droit d'usage ; vérifier avant script.
- Présentateur synthétique toujours divulgué selon la plateforme ; aucun contournement d'étiquette.

## Sources et vérification
- Conception originale ; briques citées : MuseTalk MIT, LivePortrait MIT avec réserve InsightFace (voir skills dédiées)
- Revérifier licence, prix et règles de plateforme à la source officielle avant un usage commercial, car ils évoluent.

## Checklist de livraison
- [ ] Script approuvé et versionné, faits et prix revérifiés sur la source
- [ ] Consentement image et voix en vigueur pour ce canal et ce propos
- [ ] Test court validé avant production complète, défauts bloquants absents
- [ ] Export 720p sans filigrane, son nivelé, sous-titres relus en mobile
- [ ] Divulgation IA activée sur chaque plateforme de diffusion
- [ ] Archive complète : script, voix, réglages, version, date, relecteur
- [ ] Procédure de correction ou retrait connue de la personne qui publie

## Décisions à trancher avant de produire
- Format principal : 9:16 social, 16:9 formation, ou déclinaison des deux dès le cadrage
- Personnage : personnel consenti, stock licencié, ou fictif assumé comme tel
- Niveau de réalisme visé et divulgation correspondante, sans zone grise
- Budget réel : GPU local, cloud, crédits hébergés, ou réponses pré-rendues
- Qui valide le contenu métier, qui valide la conformité, qui publie
- Durée de vie prévue de la vidéo et facilité de correction d'un segment

## Exemple d'application
- Cas type : série courte pour une boutique ou un centre de formation au Bénin, public mobile francophone.
- Commencer par un épisode test complet plutôt qu'une série entière non validée.
- Mesurer le retour réel du public visé, puis ajuster accroche, rythme et cadrage.
- Garder personnage, voix et scène constants pour construire la reconnaissance.
- Documenter ce qui a marché dans la fiche de série pour l'épisode suivant.
