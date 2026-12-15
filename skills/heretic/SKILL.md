# Heretic — L'outil qui retire les refus d'un modèle open source

Source : p-e-w/heretic sur GitHub, gratuit et open source, licence **AGPL-3.0**. Guide en français : guides.0xloucash.xyz (Heretic - l'IA qui ne te dit plus non).

## Ce que c'est — et ce que ce n'est pas

- **Ce n'est pas une IA.** C'est un outil qui modifie un modèle open source que tu as téléchargé : Qwen, Gemma, Llama, gpt-oss…
- **Il retire le « non ».** Il repère dans le modèle ce qui déclenche les refus et le retire, sans le réentraîner (ablitération). Sur Gemma 3 12B, le modèle de Google, on passe de 97 refus sur 100 à 3, selon le README.
- **Ce qu'il ne fait pas** : l'IA n'en sait pas plus qu'avant, et elle peut perdre un peu en précision.

## L'histoire (PewDiePie)

D'après Decrypt (3 octobre 2026) : PewDiePie a créé son IA Ajax à partir de Qwen 3.5 (modèle open source d'Alibaba, 9 milliards de paramètres), réentraîné pour son appli Odysseus, gratuite et à héberger chez soi. OpenAI l'a banni deux fois — pour avoir distillé GPT-5.6 Sol (faire apprendre son IA à partir des réponses d'OpenAI, jusqu'à son raisonnement caché), ce que les conditions d'OpenAI interdisent. Il s'est ensuite servi de Heretic pour retirer les refus d'Ajax. Les deux bannissements viennent donc de la distillation, pas de Heretic. Il a quand même gardé une limite : rien qui fasse du mal aux autres ou à soi.

## Ce qu'il faut

- **La voie simple** : essayer une IA déjà passée dans Heretic, dans LM Studio (lmstudio.ai, gratuit pour faire tourner une IA en local). Un Mac récent ou un PC avec 16 Go de mémoire suffit pour un petit modèle. Modèles publiés par l'auteur de Heretic, par exemple `bartowski/p-e-w_Qwen3-4B-Instruct-2507-heretic-GGUF`.
- **La voie Heretic** : passer soi-même un modèle dans Heretic. Il faut Python 3.10 ou plus, et surtout une carte graphique Nvidia. Compte 20 à 30 minutes pour un petit modèle sur une carte puissante. L'option de quantification 4 bits réduit la mémoire nécessaire.
- **Ce qui est payant** : rien. Heretic est gratuit, les modèles aussi, LM Studio est gratuit en local (ses offres payantes ne servent qu'aux modèles en ligne). La seule limite, c'est la puissance de la machine.
- **Sur Mac** : Heretic est pensé pour les cartes graphiques Nvidia — prendre la voie simple, LM Studio fait très bien tourner les modèles sur les puces Apple.

## Où trouver la marche à suivre

Le guide complet (avec son prompt d'installation pas à pas) est sur guides.0xloucash.xyz, et les commandes exactes sont dans le README officiel de Heretic — toujours vérifier les commandes dans le README plutôt que de se fier à la mémoire. Cette skill ne reproduit pas le prompt d'installation : elle décrit l'outil et renvoie aux sources officielles.

## Règles et limites — à connaître

- **Heretic est légal et public. Ce que tu fais du modèle reste encadré par la loi, et tu en es responsable.** Une IA qui ne refuse plus peut aussi se tromper avec aplomb : vérifie ce qu'elle te dit.
- Pour tester, le guide propose une demande anodine qu'une IA classique refuse souvent par excès de prudence (par exemple le monologue d'un méchant pour un roman), jamais une demande dangereuse.
- Si tu proposes Heretic, même modifié, dans un service en ligne, la licence AGPL t'oblige à publier ton code.
- « Mémoire insuffisante » : prendre un modèle plus petit, ou l'option 4 bits sur une carte Nvidia.
