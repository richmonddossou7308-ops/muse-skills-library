---
name: minimax-h3-license-check
description: Use when checking whether MiniMax H3 open weights may legally be downloaded, self-hosted, or used commercially from a given country. Not for legal advice, hosted API terms, or other models' licenses.
---

# MiniMax H3 — contrôle licence et territoire

## Quand utiliser
- Use when: avant de télécharger, auto-héberger, fine-tuner ou vendre
  un service/produit basé sur les poids MiniMax H3.
- Use when: on affirme « open source / open-weight gratuit partout ».
- Not for: avis juridique (lire le texte officiel, consulter un juriste
  pour un projet client), conditions de l'API hébergée MiniMax/Hailuo
  (produit séparé), licences d'autres modèles.

## Ce qui est réellement ouvert (vérifié 12 déc. 2026)
- MiniMax H3 lancé le 31 juil. 2026 ; poids publiés le 3 août 2026 sur
  huggingface.co/MiniMaxAI/MiniMax-H3 et github.com/MiniMax-AI/MiniMax-H3.
- Ouvert : H3-Base seulement, deux checkpoints BF16 CFG-distillés,
  FL2VA (texte, première/dernière image) et Ref2VA (références
  image/vidéo/audio), sortie 768p, 4-15 s, 24 fps, audio stéréo 32 kHz.
- Non ouvert : H3-Context-IR (réécriture de prompt hébergée, jugée
  « critique pour la qualité » par MiniMax) et H3-Regenerate-2K
  (passage 2K). Le système complet officiel n'est donc pas local.
- Architecture : H3-Omni-Transformer dense 33B paramètres (dont ~13B
  AdaLN écartables en inférence) + encodeur Qwen3-VL-32B complet.

## Licence exacte
MiniMax H3 Community License Agreement, datée 2 août 2026. Ce n'est
pas une licence open source OSI : c'est une licence communautaire
restrictive. Points qui changent une décision :
1. Territoire applicable = monde entier SAUF Union européenne,
   Royaume-Uni, République de Corée et États-Unis (territoires exclus).
   Utiliser, reproduire, modifier, distribuer ou afficher le modèle
   ET ses sorties hors territoire applicable n'est pas autorisé.
   Le Bénin n'est pas exclu : usage local au Bénin couvert, mais une
   diffusion/client dans l'UE, au Royaume-Uni, en Corée ou aux USA
   sort du cadre — vérifier la destination des sorties, pas seulement
   le lieu du serveur.
2. Commercial : autorisation écrite préalable de MiniMax si les
   produits/services commerciaux dépassent 20 M$ de revenu annuel.
3. Affichage : un produit/service commercial utilisant H3 doit afficher
   « MiniMax H3 » de façon visible dans son interface.
4. Divulgation : publier des sorties sans indiquer clairement qu'elles
   sont générées par machine est interdit (Exhibit A).
5. La documentation MiniMax fait partie des « Materials » licenciés :
   citer les guides par lien, ne pas les recopier dans un dépôt.

## Procédure de contrôle
1. Identifier le pays d'exécution ET les pays de diffusion des sorties.
2. Si l'un est UE/Royaume-Uni/Corée/USA : ne pas télécharger ni
   auto-héberger ; proposer l'API hébergée payante (conditions
   plateforme séparées) ou une licence séparée MiniMax.
3. Vérifier le seuil de revenu commercial et l'affichage « MiniMax H3 ».
4. Relire le fichier LICENSE officiel du dépôt le jour même : le texte
   peut être révisé (révision relue par MiniMax le 26 août 2026).
5. Consigner dans le livrable : source des poids, date de lecture de
   la licence, territoire, divulgation IA sur les sorties.

## Corrections d'affirmations fréquentes
- « Le plus puissant des open-weight » : MiniMax revendique un rapport
  prix-performance de tête, pas un titre officiel de modèle le plus
  puissant ; tout classement tiers est daté et bouge. Ne pas reprendre
  sans source officielle datée.
- « Gratuit à télécharger et utiliser localement » : téléchargement
  gratuit oui, mais seulement H3-Base 768p, sous licence territoriale,
  et il faut un GPU sérieux (voir minimax-h3-cpu-gate). Gratuit ne
  veut pas dire sans conditions ni sans matériel.
