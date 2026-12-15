---
name: v-express-presenter-research
description: >-
  Use when evaluating V-Express portrait generation with head-pose control from a reference video for non-commercial research or prototyping. Not for commercial presenter delivery with the released checkpoints, which are research-only.
version: 1.0.0
---

# V-Express présentateur recherche

V-Express (Tencent AI Lab) génère un portrait parlant depuis image carrée, audio et keypoints de tête optionnels, via un dropout conditionnel progressif. Angle présentateur : prototype de pose de tête contrôlée, utile pour comparer, pas pour livrer un client avec les poids publiés.

## Quand l'utiliser / ne pas l'utiliser
Use when evaluating V-Express portrait generation with head-pose control from a reference video for non-commercial research or prototyping. Not for commercial presenter delivery with the released checkpoints, which are research-only.

## Prérequis réels
- Code annoncé pour usage académique et commercial, MAIS modèles téléchargeables et checkpoints publiés = recherche non commerciale uniquement selon le README
- Image carrée claire >= 512x512 ; audio plutôt anglais pour de meilleurs résultats selon les auteurs
- Pic mémoire documenté 7956 MiB pour 31 s d'audio sur V100, temps total 2617 s : très lent, hors ligne strict
- Dépendances anciennes épinglées (torch 2.0.1, diffusers 0.29.2, xformers 0.0.22) : installation fragile sur Python récent
- Composants tiers dont insightface/buffalo_l : licences à vérifier une à une

## Méthode
1. Lire la clause modèles du README et décider par écrit : recherche seulement, ou entraînement de ses propres poids
2. Préparer image carrée et audio court de test, mesurer le temps réel sur sa carte avant tout planning
3. Comparer la pose de tête obtenue avec MuseTalk/EchoMimic sur le même script
4. Ne jamais livrer commercialement une sortie des checkpoints publiés ; documenter la bascule vers une brique licenciée pour la production

## Paramètres et réglages qui comptent
- inference.py en ligne de commande, modèles via git-lfs depuis Hugging Face
- Keypoints de référence seulement si la pose doit suivre une performance précise
- Segments très courts vu le temps de calcul documenté

## Pièges fréquents
- Lire seulement code libre et oublier checkpoints recherche uniquement : l'erreur classique
- Planifier une série client sur 43 minutes de calcul pour 31 s sur V100
- Français supposé égal à l'anglais sans test
- Installation sur environnement récent sans épinglage

## Critères qualité avant livraison
- Pose de tête stable, pas de rotation parasite
- Synchro comparable aux briques de production sur le même test
- Décision licence écrite dans le dossier du projet

## Limites honnêtes
Valeur surtout comparative et pédagogique en 2026. Pour un présentateur commercial gratuit, MuseTalk (MIT) et EchoMimic V3 (Apache-2.0) passent devant.

## Contexte utilisateur
- Public francophone, souvent mobile : tester en 720p, son du téléphone, connexion réelle.
- Sans filigrane et gratuit ou open source de préférence ; signaler tout GPU, compte ou crédit requis avant de commencer.
- Ne jamais inventer prix, promesse, témoignage ou droit d'usage ; vérifier avant script.
- Présentateur synthétique toujours divulgué selon la plateforme ; aucun contournement d'étiquette.

## Sources et vérification
- https://github.com/tencent-ailab/V-Express (README : modèles recherche non commerciale, 7956 MiB/2617 s, vérifié déc. 2026)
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
