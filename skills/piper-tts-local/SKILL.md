---
name: piper-tts-local
description: >-
  Piper neural TTS offline on CPU/Raspberry Pi with per-language ONNX VITS voices (fr_FR-siwis-medium etc.). Use when a free presenter voice must run locally fast without GPU, account or watermark, in French/English among 30+ languages. Not for voice cloning, emotional acting, or assuming MIT for current builds: maintained OHF-Voice/piper1-gpl is GPL-3.0-or-later, archived rhasspy/piper was MIT, voices carry own licences.
---

# Piper TTS local CPU (ONNX)

## When to use this skill
- Piper neural TTS offline on CPU/Raspberry Pi with per-language ONNX VITS voices (fr_FR-siwis-medium etc.).
- Contexte utilisateur: présentateur/voix off français d'abord, anglais ensuite, gratuit/open source sans filigrane quand possible; signaler GPU, compte, crédits ou licence non commerciale avant de promettre.

## When NOT to use this skill
- voice cloning, emotional acting, or assuming MIT for current builds: maintained OHF-Voice/piper1-gpl is GPL-3.0-or-later, archived rhasspy/piper was MIT, voices carry own licences.
- Ne jamais cloner/imiter une personne réelle ou célébrité sans consentement explicite; divulguer voix synthétique quand requis.

## Source et licence
- Création originale vague 24 lot C à partir de documentation publique officielle (repos/cartes modèles/standard cités dans les faits), vérifiée 2026-12-12. Aucun script exécuté, aucune dépendance installée par cette skill.
- Revérifier licence/version/limites dans la doc officielle avant usage commercial: licences code, poids, voix et données peuvent différer.

## Faits vérifiés et étapes
- Licence vérifiée: rhasspy/piper archivé MIT; développement actuel OHF-Voice/piper1-gpl GPL-3.0-or-later (wheel piper-tts >=1.3.0 GPL, espeak-ng embarqué); rhasspy/piper-voices MIT au niveau collection mais vérifier chaque voix (ex. fr_FR-siwis-medium CC BY 4.0 selon carte re-hébergée).
- Prérequis: CPU suffit, aucun GPU/compte/clé; télécharger .onnx + .onnx.json de la voix.
- Étapes: choisir langue/qualité (low 16kHz, medium/high 22050Hz), tester une phrase avec noms propres, régler length_scale/noise via config documentée de la version installée, découper par phrases, concaténer, normaliser.
- Pièges: une voix = une langue; pas de clonage; prosodie plate si texte sans ponctuation; vérifier licence voix avant usage commercial [boulangerie]/client.
- Qualité: intelligibilité FR, liaisons, chiffres lus, absence de clics aux jointures.

## Workflow présentateur
1. Verrouiller script exact, langue, prix/noms/CTA et durée cible; écrire chiffres en forme parlée si moteur faible.
2. Test court représentatif (hook + prix + nom propre + CTA), écoute casque et téléphone.
3. Générer par segments phrases, garder voix/paramètres constants, manifester modèle/version/voix/seed.
4. QA intelligibilité (transcription ASR ou écoute native), pauses, liaisons/tons, artefacts, jointures.
5. Normaliser loudness du mix final, ducking musique sous voix si présent, exporter WAV maître + fichier livraison.

## Critères qualité
- Mots exacts, aucun mot inventé/avalé; noms, prix et téléphone compris du premier coup.
- Prosodie naturelle: respirations aux virgules/points, emphase sur bénéfice/prix/CTA, pas de débit précipité.
- Constance identité et niveau entre segments; aucun clic, saturation ou silence mort.
- Licence compatible avec usage réel (personnel, client payé, pub monétisée) documentée.

## Pièges
- Confondre licence code, poids, voix et données d'entraînement.
- Promettre français/africain naturel depuis un modèle anglais ou une couverture langue sans écoute native.
- Changer de moteur/voix au milieu, ou découper une voix finie mot à mot (bégaiement).
- Ignorer GPU/compte gated/crédits nécessaires.

## Handoff
- Rapporter moteur, version, voix, langue, licence, durée, loudness mesuré, QA faite et limites restantes.

## Pré-vol avant génération
- Confirmer langue exacte et variante régionale attendue par l'audience.
- Confirmer usage: personnel, client payé, publicité monétisée ou diffusion publique.
- Vérifier licence code, poids, voix et données séparément dans la source officielle.
- Noter GPU, compte, token gated ou crédits requis; ne rien acheter sans accord.
- Préparer script parlé: chiffres, prix, dates et téléphone en forme lisible.
- Isoler noms propres et marques pour test de prononciation préalable.
- Choisir une seule voix de référence pour tout le document.
- Fixer débit, hauteur et expressivité de départ avant les prises.
- Prévoir segments courts réenregistrables sans refaire tout le fichier.
- Garder WAV maître non compressé avant export social.

## Contrôle d'écoute
- Écouter au casque puis sur haut-parleur de téléphone à volume normal.
- Vérifier hook des trois premières secondes: compris sans sous-titres.
- Vérifier prix, quantité, lieu et numéro chiffre par chiffre.
- Repérer liaisons forcées, tons faux, mots avalés et respirations étranges.
- Comparer niveau perçu entre début, milieu et fin.
- Tester en mono: la voix reste devant la musique.
- Faire transcrire par ASR ou relire par un locuteur natif.
- Noter chaque défaut avec timecode et segment à régénérer.
- Ne valider qu'après correction des noms et du CTA.
- Archiver script, paramètres et version du modèle avec l'audio.
