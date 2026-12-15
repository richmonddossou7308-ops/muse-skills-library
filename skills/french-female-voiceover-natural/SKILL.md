---
name: french-female-voiceover-natural
description: >-
  Choose and direct a natural French female presenter voice from free/open options: Kokoro ff_siwis, Piper fr_FR-siwis-medium, MeloTTS FR, Bark fr presets. Use when Benin/French ad needs warm mature female voice without watermark or per-character cost. Not for cloning a real woman/celebrity, not assuming every French voice is commercial-licensed, not English-first engines.
---

# Voix féminine française naturelle gratuite

## When to use this skill
- Choose and direct a natural French female presenter voice from free/open options: Kokoro ff_siwis, Piper fr_FR-siwis-medium, MeloTTS FR, Bark fr presets.
- Contexte utilisateur: présentateur/voix off français d'abord, anglais ensuite, gratuit/open source sans filigrane quand possible; signaler GPU, compte, crédits ou licence non commerciale avant de promettre.

## When NOT to use this skill
- cloning a real woman/celebrity, not assuming every French voice is commercial-licensed, not English-first engines.
- Ne jamais cloner/imiter une personne réelle ou célébrité sans consentement explicite; divulguer voix synthétique quand requis.

## Source et licence
- Création originale vague 24 lot C à partir de documentation publique officielle (repos/cartes modèles/standard cités dans les faits), vérifiée 2026-12-12. Aucun script exécuté, aucune dépendance installée par cette skill.
- Revérifier licence/version/limites dans la doc officielle avant usage commercial: licences code, poids, voix et données peuvent différer.

## Faits vérifiés et étapes
- Faits vérifiés: Kokoro seule voix FR ff_siwis féminine (Apache-2.0 modèle, voix CC BY selon sources); Piper fr_FR-siwis-medium féminine 22050Hz ~63MB, licence voix à vérifier (CC BY 4.0 carte re-hébergée); MeloTTS FR MIT une voix; Bark fr presets MIT qualité moindre qu'EN.
- Étapes: même script test 20s prix+nom+CTA sur 3 moteurs, écoute aveugle, débit 0.95-1.05, F0/âge perçu notés sans promettre, choisir, garder voix/seed, normaliser -14 LUFS social.
- Pièges: accent France vs Bénin à valider par auditeurs locaux; liaisons/chiffres; licence par voix.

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
