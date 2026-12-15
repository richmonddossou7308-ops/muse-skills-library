# Prompt image locale
## Deux grammaires différentes
- SD 1.5 / Dreamshaper 8 : tags courts, style, lumière, qualité, negative prompt utile.
- Z-Image Turbo : phrases naturelles détaillées, relations spatiales explicites.
- Copier un prompt SD 1.5 tel quel dans Z-Image donne rarement le meilleur résultat.
- Inversement, un long paragraphe peut diluer un petit modèle SD 1.5.
- Toujours tester à seed égale quand on change de grammaire.
## Structure SD 1.5
- Sujet précis, action ou pose, décor, lumière, style, cadrage.
- Termes qualité sobres ; empiler « masterpiece » ne répare pas une composition floue.
- Negative prompt ciblé : défauts réellement vus, pas liste copiée de 80 mots.
- Exemples de cibles : mains déformées, doigts en trop, texte illisible, flou, doublons.
- Poids de mots seulement si l'interface le documente, sinon s'abstenir.
## Structure Z-Image
- Décrire la scène comme à un photographe : qui, où, lumière, objectif, ambiance.
- Texte dans l'image : le citer exactement, court, et vérifier lettre par lettre.
- Composition : premier plan, arrière-plan, place du sujet dans le cadre.
- Negative prompt à tester avec/sans ; son effet diffère des modèles SD 1.5.
- CFG et steps selon la doc turbo, pas selon les habitudes SD 1.5.
## Défauts fréquents et réponses
- Mains ratées : simplifier pose, cacher partiellement, régénérer, retoucher localement.
- Texte raté : générer sans texte, ajouter la typographie au montage.
- Visage incohérent d'une image à l'autre : image de référence si l'outil le permet.
- Décor inventé faux : partir d'une vraie photo quand le lieu doit être réel.
- Couleurs ternes : lumière et palette dans le prompt avant les filtres.
## Discipline de test
- Une variable à la fois : prompt, seed, steps, résolution.
- Garder les prompts gagnants avec modèle et réglages dans une note.
- Résolution native puis upscaling local Real-ESRGAN si besoin.
- Aucun filigrane, génération locale gratuite sans compte.
- Ne pas promettre un paramètre d'interface non vérifié dans la version installée.
## Sources
- README Open Generative AI : familles SD 1.5 et Z-Image, steps documentés.
- Pratique originale de prompt, aucun paramètre inventé attribué aux outils.

## Checklist avant de conclure
- Machine cible nommée : système, RAM, GPU et VRAM si pertinent.
- Modèle exact et version ou fichier identifiés, pas seulement la famille.
- Licence du modèle vérifiée séparément de celle de l'outil.
- Taille de téléchargement et espace disque annoncés avant lancement.
- Coût écrit noir sur blanc : 0 € local, ou payant nommé avec accord.
- Aucune clé, aucun compte demandé pour la voie locale gratuite.
- Premier test petit et chronométré avant toute série.
- Seed, prompt et réglages notés pour reproduire le résultat.
- Fichier produit inspecté : dimensions, durée si vidéo, filigrane absent.
- Résolution finale conforme à la cible 720p maximum côté vidéo.
- Défauts visuels cherchés : mains, visages, texte, cohérence temporelle.
- Limites dites honnêtement : natif ou upscalé, mesuré ou estimé.
- Source officielle relue si une étape diffère de cette skill.
- Aucun paramètre inventé : absent de la doc installée, absent du plan.
- Plan B nommé si la machine ne tient pas le modèle choisi.
- Validation utilisateur demandée avant publication ou dépense.
- Téléchargements tiers évités : dépôt officiel ou carte modèle officielle.
- Conclusion limitée à ce qui a été réellement vérifié.
