# BlendFace identity encoder

## Quand l'utiliser
- améliorer le désenchevêtrement identité/attributs (coiffure, etc.) dans un modèle de swap de recherche, en remplaçant ArcFace.
## Quand ne pas l'utiliser
- un usage commercial ou un swap prêt à l'emploi: c'est un encodeur, licence du dépôt non identifiée clairement.
## Consentement et refus
- Consentement obligatoire: uniquement soi-même, personnages fictifs/IA, ou personnes avec consentement documenté; rejeter usurpation, contournement de détection et suppression de filigrane d'autrui.
- Refuser aussi: contenu intime non consenti, diffamation, fraude d'identité, élection trompeuse.
## Licence exacte (vérifiée, à re-vérifier à l'installation)
- Licence du dépôt mapooon/BlendFace non identifiée dans les sources consultées (aucun fichier de licence clair retrouvé): traiter comme non autorisé commercialement jusqu'à preuve écrite; blendswap_256 dans FaceFusion est classé non commercial.
## Prérequis réels
- Environnement de recherche PyTorch (ICCV 2023); aucun prérequis GPU/VRAM officiel retrouvé: ne pas promettre de chiffres.
- Aucun compte ni paiement requis par cette skill; ne rien exécuter sans accord de l'utilisateur.
## Étapes
1. Lire le papier (arXiv:2307.10854) et le dépôt officiel avant tout essai.
2. Principe: entraîner la reconnaissance sur des images mélangées dont les attributs viennent d'une autre personne, pour réduire les biais interpersonnels (coiffures).
3. Brancher BlendFace comme extracteur source et perte d'identité dans le générateur de swap.
4. Comparer à ArcFace sur les mêmes paires: identité vs attributs cible conservés.
5. Pour un simple essai, passer par blendswap_256 dans FaceFusion en assumant sa licence non commerciale.
## Paramètres réels
- Encodeur d'identité désenchevêtré alimentant le générateur (ADDGenerator dans le code).
- Perte d'identité guidée par BlendFace pendant l'entraînement du swapper.
- Aucun paramètre d'inférence grand public documenté: ne pas en inventer.
## Règles utilisateur (toujours)
- Sortie vidéo en 720p (720x1280 vertical ou 1280x720 horizontal), jamais HD imposée.
- Aucun filigrane ajouté par nous; ne jamais retirer le filigrane d'autrui.
- Personnage cohérent: même identité source sur tout le clip, vérifier les changements de plan.
- Tester d'abord sur 3-5 secondes représentatives (profil, occlusion, bouche ouverte) avant le rendu complet.
- Garder l'original intact; travailler sur une copie et nommer les sorties avec modèle + date.
## Critères qualité avant livraison
- Identité reconnaissable sans déformation des yeux, dents et ligne de mâchoire.
- Aucun scintillement temporel majeur, aucun bord de masque visible en pause image.
- Teinte de peau et éclairage raccordés au plan cible, cheveux et oreilles non mangés.
- Audio d'origine conservé tel quel sauf demande contraire; durée et fps inchangés.
- Si un plan échoue (profil extrême, main devant le visage), le signaler au lieu de le masquer.
## Pièges
- Confondre encodeur et outil complet: sans générateur, aucun swap.
- Licence floue = risque: pas de client, pas de redistribution des poids.
- Résultats papier sur benchmarks, pas une garantie sur vidéo réelle 720p.
## Limites honnêtes
- Recherche ICCV 2023, intégration manuelle requise.
- Licence à clarifier par écrit avant tout usage au-delà de l'étude.
## Source officielle consultée
- https://arxiv.org/abs/2307.10854 (code: github.com/mapooon/BlendFace).
- Revérifier licence et paramètres sur la source avant installation: les versions changent.

## Dossier de production à conserver
- Photo source et preuve de consentement, ou mention personnage fictif/IA.
- Nom exact du modèle, version de l'outil et page de licence consultée avec date.
- Réglages utilisés par plan et extraits tests validés avant rendu complet.
- Fichier original intact, rendu 720p livré et note des plans faibles éventuels.
- Étiquette de contenu synthétique appliquée à la publication quand requise.
