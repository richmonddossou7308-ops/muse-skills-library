# Triage des générations vidéo : garder, corriger, régénérer
## Critères de rejet immédiat
- Visage devenu une autre personne, pilosité/tenue changée, mains déformées visibles.
- Texte/logo fondu à l'écran, filigrane visible, produit muté ou étiquette illisible.
- Action inverse ou incompréhensible sans le son ; caméra qui part en vrille.
## Défauts corrigeables au montage
- Tête/queue molle : couper. Légère dérive de couleur : étalonnage. Audio natif faux : retirer.
- Petit logo d'outil dans une zone morte : signaler, recadrer proprement si le cadrage le permet, sinon régénérer.
- Clip un peu court : ralenti léger (0,9×) ou prolongation motion design.
## Dépenser les rerolls
1. Classer les plans par importance : ouverture, produit, visage, finale d'abord.
2. Budget reroll ~30 % du nombre de clips ; le réserver aux plans importants.
3. Changer une variable par reroll : prompt, image de départ, seed ou modèle — jamais tout à la fois.
4. Deux échecs identiques = changer d'approche (plan plus simple, autre outil) plutôt que payer un troisième tirage.
5. Garder les clips rejetés dans un dossier `rejets/` avec motif : ils documentent ce que le modèle ne sait pas faire.
## Journal de production
- Par clip : plan, outil/modèle, prompt, image de départ, verdict, motif, coût/quota consommé.
- Ce journal évite de régénérer un plan déjà validé et prouve l'état réel d'avancement.
## Pièges
- Garder un clip « beau mais faux » (mauvais produit, mauvais visage) : il casse la confiance.
- Reroller indéfiniment un plan impossible en 5 s : le redécouper en deux plans simples.
- Annoncer « terminé » sur les clips sources sans QA du montage final.

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720×1280 en vertical), jamais HD/1080p sauf demande explicite.
- Long montage = clips image-to-video de 5 s enchaînés, pas un clip long unique.
- Aucun filigrane visible livré : un outil gratuit filigrané est écarté, on passe au suivant.
- Consentement réel : visage, voix et produit d'une vraie personne seulement avec son accord.
- Voix off gardée entière : jamais découpée mot à mot pour forcer la synchro (ça bégaie).
- Aucun paiement, compte ou clé sans accord explicite ; quotas et prix annoncés honnêtement.
- Machine locale CPU sans GPU (7,8 Go RAM) : la génération lourde est hébergée, le montage est local.

## Déroulé pas à pas
1. Classer les plans par importance : ouverture, produit, visage, finale.
2. Appliquer les critères de rejet immédiat sans exception esthétique.
3. Séparer défauts corrigeables au montage et défauts de régénération.
4. Dépenser le budget reroll sur les plans importants d'abord.
5. Changer une seule variable par reroll et noter le résultat.
6. Archiver les rejets avec motif pour documenter les limites du modèle.
## Critères d'acceptation
- Le résultat est vérifié sur pièces (frames, mesures ou écoute), pas annoncé sur intention.
- Toute limite réelle (quota, filigrane, file, modèle) est dite avant la livraison, avec l'alternative.
- Le journal de production permet de reproduire ou reprendre le travail sans repartir de zéro.
## Renvois voisins
- Voir aussi : ai-video-qc-frames-contact-sheet, video-gen-model-router-budget.
- Lip-sync, avatar parlant et face swap relèvent des skills de la vague 24 : ne pas les dupliquer ici.

## Journal à tenir
- Date, projet, plan concerné et objectif du clip en une ligne.
- Outil et modèle exacts, palier utilisé (gratuit ou payant) et quota consommé.
- Image de départ ou référence utilisée, avec son nom de fichier versionné.
- Prompt exact envoyé, sans retouche après coup dans le journal.
- Verdict : retenu, corrigé au montage ou rejeté, avec le motif en clair.
- Fichier livré : nom, durée, résolution, poids et loudness mesurés.
## Sources et vérification
- Prix, quotas, filigranes et prérequis matériels changent vite : relire la page officielle le jour même.
- Dater toute affirmation chiffrée et indiquer où elle a été lue.
- Ne jamais transformer une estimation de blog en promesse faite à l'utilisateur.
- En cas de contradiction entre sources, annoncer la fourchette et le test qui tranche.
