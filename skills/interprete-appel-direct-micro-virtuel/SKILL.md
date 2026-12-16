---
name: interprete-appel-direct-micro-virtuel
description: "Use when: évaluer ou préparer un interprète IA en direct pendant un appel ou une réunion (sous-titres traduits, réponse parlée dans la langue de l'autre via micro virtuel, notes de réunion, Cicada ou équivalent) — plateforme et clé requise ou non, langues réelles, latence, flux de données par plateforme, consentement d'enregistrement/transcription, voix clonée seulement propre voix ou consentement, coût par heure. Not for: appel téléphonique sortant autonome, prospection, transcription de fichiers hors ligne, ni sous-titrage vidéo monté."
---

# Interprète d'appel en direct via micro virtuel

## Quand utiliser / ne pas utiliser
- Utiliser : « je veux comprendre et répondre en japonais/anglais pendant un Zoom », évaluation d'un outil type Cicada, sous-titres traduits en réunion, notes bilingues.
- Ne pas utiliser : agent qui téléphone tout seul (voir appel-ia-sortant-consentement-cout-benin), transcription différée d'un fichier (faster-whisper local), sous-titres d'un montage vidéo.

## Porte de décision, dans l'ordre
1. **Plateforme d'abord** : le « gratuit sans clé » dépend souvent du matériel. Vérifier où tourne la reconnaissance vocale : sur l'appareil (ex. Mac Apple silicon) ou chez un service distant (Windows, Linux, Android, Mac Intel). Sans reconnaissance locale, une clé d'IA est obligatoire avant même d'écouter.
2. **Langues réelles, pas le titre** : lister séparément langues reconnues à l'écoute, langues parlées en sortie, voix naturelles par langue et langue d'interface. Une langue de sortie à la fois. Langues béninoises (fon, yoruba, bariba…) : seulement si documentées par le produit, jamais supposées. Interface non française = coût d'usage à dire.
3. **Flux de données par plateforme** : qu'est-ce qui part, vers qui — audio brut, texte reconnu, voix de l'utilisateur, notes. Traduction par un tiers (Google, Ant Group…) même quand la reconnaissance est locale. Option serveur propre coupant les tiers si elle existe. Aucun appel client sensible sans lecture des conditions du service choisi.
4. **Consentement avant l'appel** : prévenir l'interlocuteur que l'échange est traduit, transcrit et éventuellement enregistré ; accord explicite, droit d'opposition, durée de conservation, suppression des dossiers. Empreinte vocale mémorisée pour reconnaître une personne = donnée biométrique : accord préalable tracé.
5. **Voix et identité** : dire dès le début que la voix entendue est une synthèse ou un interprète IA. Clonage uniquement de sa propre voix ou avec consentement documenté pour cet usage. Ne jamais laisser croire qu'on parle couramment la langue dans une négociation ; confirmer prix, dates et conditions par écrit après l'appel.
6. **Coût complet par heure** : application gratuite ou non, crédit mensuel offert et son périmètre, prix par heure de réunion du service, abonnement éventuel de l'agent qui pilote. Convertir dans la monnaie de l'utilisateur avec taux daté, et vérifier le paiement possible depuis son pays avant de recommander.
7. **Installation prudente** : binaire signé/notarisé ou contournement SmartScreen/Gatekeeper exigé, empreinte SHA-256 vérifiée, autorisations demandées (audio système, micro, surveillance d'entrée, mot de passe admin pour un pilote audio virtuel type BlackHole/VB-Cable). Chaque autorisation refusée doit dégrader proprement, pas bloquer tout.
8. **Essai avant le vrai appel** : réunion d'exemple, phrase test avec un ami, micro virtuel sélectionné dans l'appli de visio, phrases courtes, délai mesuré (souvent ~2 s), lexique de noms/chiffres rempli d'avance.

## Limites à annoncer
- Latence de quelques secondes : pas une conversation fluide, phrases courtes et tours de parole nets.
- Nuances, ironie, politesse et noms propres ratés possibles ; chiffres et engagements confirmés par écrit.
- Ce que l'utilisateur dit hors touche d'interprétation peut ne pas être transcrit.
- Téléphone : les systèmes mobiles bloquent souvent la capture du son des applis d'appel ; face à face par micro seulement, ou pas de version du tout.
- Projet jeune à versions fréquentes : relire le README officiel le jour même, le guide tiers date vite.

## Chaîne locale de comparaison ([nom])
- Hors ligne et gratuit : faster-whisper local pour transcrire, Piper/Kokoro pour voix française locale, traduction par skills existantes ; pas d'interprétation simultanée dans un appel vivant.
- ElevenLabs : crédits limités, jamais dépensés sans accord, clonage propre voix seulement.
- Clé de service (Ling, OpenRouter…) : créée par [nom] sur son compte, saisie par lui, jamais en chat ni dans le code ; aucune rotation de clés pour contourner les quotas.

## Évaluation d'un outil précis, grille de lecture
- Identité : auteur, dépôt officiel, licence, date de création, version et rythme de sortie.
- Signature : binaire signé et notarisé, ou contournement manuel au premier lancement.
- Empreinte du fichier téléchargé comparée aux checksums officiels avant installation.
- Autorisations une par une : audio système, micro, surveillance d'entrée, administrateur.
- Pilote audio virtuel : origine, licence, installation séparée ou embarquée, désinstallation propre.
- Télémétrie et pistage annoncés, vérification de mise à jour, serveur de l'auteur ou non.
- Dossiers de réunion : emplacement local, chiffrement, lien de partage éventuel et son expiration.
- Clé d'IA : fournisseur, pays, conditions d'entraînement sur les requêtes, conservation.
- Crédit gratuit : montant, renouvellement mensuel ou unique, fonctions couvertes, carte exigée ou non.
- Prix par heure réel : reconnaissance, traduction, voix naturelle et notes additionnés.
- Paiement depuis le Bénin : carte acceptée, Mobile Money documenté ou non, remboursement.
- Qualité prouvée : essai indépendant ou seulement pages officielles, latence mesurée ou annoncée.
- Français : reconnaissance, voix de sortie, noms propres béninois, chiffres et prix en F CFA.
- Langues locales : fon, yoruba, bariba, dendi seulement si le produit les documente.
- Repli hors ligne : modèle local compatible (Whisper, Ollama, vLLM) et option coupant les tiers.
- Export : transcription bilingue, Markdown, Word, SRT, enregistrement, suppression définitive.

## Préparation d'un appel réel
1. Accord de l'interlocuteur obtenu et noté avant d'activer transcription ou enregistrement.
2. Langue d'écoute et langue de sortie fixées, une seule sortie à la fois.
3. Lexique rempli : noms, produits, prix, dates, termes techniques du métier.
4. Micro virtuel choisi dans l'appli de visio, pas seulement dans le système.
5. Phrase test courte, délai observé, volume de la voix synthétique réglé.
6. Mode touche tenue préféré au mains libres dès que d'autres voix sont dans la pièce.
7. Phrases courtes, une idée par phrase, chiffres répétés lentement.
8. Confirmation écrite après l'appel de tout engagement, dans les deux langues si possible.
9. Dossier de réunion relu, corrigé, puis conservé ou supprimé selon la durée annoncée.
10. Clé et échantillon de voix jamais partagés, jamais collés dans une conversation.

## Refus nets
- Enregistrer ou transcrire un appel privé sans prévenir.
- Cloner la voix d'un client, d'un collègue ou d'un proche sans consentement pour cet usage.
- Présenter la voix synthétique comme sa propre maîtrise de la langue en négociation.
- Brancher un service dont les conditions entraînent sur les voix des clients sans leur accord.
- Installer un binaire non signé sans empreinte vérifiée ni source officielle.
- Donner une clé d'IA à l'outil via un chat, un document partagé ou le code source.
