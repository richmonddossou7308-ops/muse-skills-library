---
name: agregateurs-api-ia-verification
description: "Use when evaluating a third-party AI API aggregator or reseller (one key for many text, image, video or music models, credits far below official prices) before any account, top-up or client use: sourcing, commercial rights, data, payment from Benin, exit cost. Not for choosing between official video models (see video-gen-model-router-budget), not for building your own LLM gateway (see llm-gateway), and never to obtain shared, grey or stolen keys."
---

# Vérifier un agrégateur d'API IA avant de payer

## Principe
Un prix très inférieur au prix officiel n'est ni une preuve d'arnaque ni une
preuve de bonne affaire : c'est une question. Tant que la source de l'accès
n'est pas expliquée, le risque est porté par l'acheteur, pas par le vendeur.
Le vrai coût = recharge minimale + clips ou tokens réellement utilisables
(rerolls, échecs, expirations) + droits commerciaux prouvés.

## Quand activer / ne pas activer
Activer quand : « API à 1 dollar », « tous les modèles une clé », marketplace
de modèles, crédits moins chers que l'officiel, revendeur de Veo, Claude, GPT,
Kling, Suno ou ElevenLabs.
Ne pas activer pour : une route officielle du fabricant, un modèle ouvert
auto-hébergé, ou la recherche de clés partagées, grises ou volées (refus).

## Règles non négociables
- Aucun compte, aucune recharge, aucune clé sans accord explicite nommant la
  plateforme et le montant maximal.
- Jamais de contournement des conditions d'un fournisseur : pas de faux pays,
  pas de compte partagé, pas de revente d'accès non autorisée.
- Aucun contenu client sensible (visages, produits, documents) envoyé à un
  agrégateur dont la politique de données ne couvre pas prompts et uploads.
- Droits commerciaux : seul un texte applicable au modèle exact les prouve ;
  une FAQ marketing d'un autre modèle ne prouve rien.
- Sortie 720p sans filigrane pour la vidéo livrable ; vérifier sur un clip
  réel les quatre coins avant tout usage client.
- Clés créées par le propriétaire sur son compte, saisies dans un formulaire
  sécurisé, jamais dans le chat ni dans le code.

## Méthode pas à pas

### 1. Identifier la nature réelle
Fabricant, hébergeur de modèles ouverts, ou revendeur d'accès tiers ?
Chercher sur les pages officielles : société exploitante, pays, conditions,
politique de remboursement, mention ou non d'un statut de revendeur autorisé.
Les marques citées sans mention de partenariat = sourcing non expliqué.

### 2. Relever les prix datés
Prix par unité réelle : token entrée/sortie, image, seconde de vidéo à la
résolution visée. Noter valeur du crédit, recharge minimale, bonus et leur
expiration, crédits gratuits d'inscription, échecs facturés ou non, durée de
conservation des fichiers générés. Comparer au prix officiel du fabricant le
même jour, pas au tableau « économies » du revendeur.

### 3. Tester les conditions qui comptent
Suspension de compte à discrétion, remboursement (conditions, délai, canal),
propriété et licence des sorties, licence accordée sur les uploads, rétention
des prompts et fichiers, sous-traitants, juridiction. Un silence sur les
prompts/uploads vaut « non prouvé », pas « sans risque ».

### 4. Vérifier le paiement depuis le Bénin
Moyens publiés : carte internationale, PayPal, moyens locaux d'autres pays.
Mobile Money béninois rarement accepté : le dire. Une carte prépayée ou
virtuelle peut être refusée à la pré-autorisation. Ne jamais tester avec une
carte sans accord explicite.

### 5. Comparer aux routes gratuites officielles d'abord
Texte et agents : tiers gratuits officiels (Gemini, Groq, OpenRouter :free)
avec leurs quotas réels. Vidéo 720p sans filigrane : Flow, Vids, LoreMotion
selon quotas du jour. Un agrégateur payant ne se justifie que pour un besoin
que ces routes ne couvrent pas : modèle précis, débit, automatisation API.

### 6. Décider par paliers
- Vert : sourcing expliqué, droits écrits, données couvertes, petit test
  réversible avec plafond de dépense par clé.
- Orange : prix attractif mais sourcing ou droits flous : test personnel
  seulement, aucun contenu client, aucune dépendance de production.
- Rouge : clés partagées, faux pays, contournement, remboursement absent et
  suspension discrétionnaire combinés : ne pas utiliser.

## Pièges fréquents
- « 1 dollar » qui désigne un essai d'un jour ou un bonus expirant, pas le prix.
- Crédits « qui n'expirent jamais » mais compte fermable sans préavis.
- Prix par seconde à 480p comparé au prix officiel 1080p.
- Fichiers supprimés après quelques jours : télécharger immédiatement.
- Erreur renvoyée en HTTP 200 avec code d'erreur dans le corps.
- Modèle listé « coming soon » compté dans le catalogue marketing.
- Bonus de première recharge qui expire vite et se consomme en premier.

## Exemple de verdict daté
« Vérifié le JJ/MM/AAAA sur les pages officielles : agrégateur, 136 modèles
listés, crédit ≈ 0,005 $, recharge dès 5 $, 80 crédits gratuits, échecs non
facturés, fichiers conservés 14 jours selon la documentation ; statut de
revendeur autorisé non mentionné, droits commerciaux non prouvés dans les
conditions générales, paiement Mobile Money non publié. Verdict orange :
test personnel possible après accord, pas de production client. »

## Critères de réussite
Verdict vert/orange/rouge motivé, prix datés avec recharge minimale, droits
et données classés prouvés ou non prouvés, paiement Bénin tranché ou déclaré
non vérifiable, comparaison aux routes gratuites officielles, et mention
explicite de ce qui n'a pas été fait (compte, paiement, envoi de contenu).
