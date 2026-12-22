---
name: dictee-vocale-locale-prompts
description: "Use when setting up offline local voice dictation to write prompts or text in any app (push-to-talk shortcut, on-device speech model, no audio leaving the machine), then cleaning the dictated draft into a structured prompt without changing the request. Not for cloud transcription of recordings (see whisper skills) and not for voice cloning."
---

# Dictée vocale locale pour prompts

## Principe
Dicter est plus rapide que taper pour les demandes longues, mais l'audio ne doit pas partir chez un tiers par défaut. Une dictée locale (modèle de parole sur la machine, raccourci clavier maintenu) garde la voix privée et fonctionne hors ligne.

## Mise en place
1. Choisir un outil open source de dictée locale, vérifier licence, plateforme et taille du modèle adapté à la RAM ; télécharger uniquement depuis le dépôt officiel (Releases), jamais un installeur tiers.
2. Régler un raccourci push-to-talk qui ne conflit pas avec l'éditeur ; tester dans un champ sans enjeu.
3. Langue : vérifier que le modèle gère bien le français (et les noms propres du projet) sur un échantillon réel avant d'en faire l'entrée principale.

## Nettoyage du brouillon dicté
- Réécrire le texte dicté en demande claire et structurée : objectif, contexte, contraintes, format de sortie.
- Ne jamais changer le fond : hésitations et répétitions retirées, chiffres, noms et négations préservés mot pour mot ; en cas d'ambiguïté audible, signaler au lieu de deviner.
- Montrer la version nettoyée avant exécution quand la demande engage une action externe.

## Limites
- Modèles locaux plus faibles sur le bruit, les accents et le vocabulaire technique : garder le clavier pour le code et les identifiants exacts.
- Aucune dictée de secret (mot de passe, clé, code) : ces valeurs se tapent dans les formulaires sécurisés, jamais à la voix.
