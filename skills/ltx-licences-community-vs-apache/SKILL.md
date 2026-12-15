# Licences LTX — le piège « open source Apache »
## Faits officiels vérifiés le 12 déc. 2026
- Code LTX-2 et LTX-Video : Apache-2.0. Poids : JAMAIS Apache-2.0, licence propre par génération, à lire sur la carte du checkpoint exact téléchargé.
- LTX-Video 0.9 à 0.9.5 : OpenRAIL-M. Depuis 0.9.6 (15 avr. 2025) : LTXV Open Weights License.
- LTX-2 et LTX-2.3 : LTX-2 Community License. LTX-2.5 : LTX-2.x Community License (11 août 2026).
- Point commun des licences bespoke : usage commercial et production gratuits pour les entités sous 10 000 000 $ de revenus annuels (affiliés inclus) ; au-delà, licence commerciale payante Lightricks obligatoire.
- LTX-2.5 gated sur Hugging Face : compte + acceptation des termes + token avant téléchargement ; l'encodeur Gemma 4 bundlé reste sous conditions Google, Gemma 3 de LTX-2.3 aussi.
- Redistribution des poids : propager les termes ; ne pas présenter un pack re-uploadé comme « Apache ».
## Application au contexte utilisateur (Bénin, pubs clients)
- Revenus très inférieurs au seuil : usage commercial des sorties permis sans payer, y compris pubs [boulangerie] et clients, tant que les autres clauses (contenu, redistribution) sont respectées.
- Aucun filigrane imposé par la licence sur les sorties locales ; vérifier quand même l'export du pipeline utilisé.
- Le blocage réel n'est pas la licence mais le matériel et le compte gated : aucun compte créé sans accord explicite.
## Contraste Wan 2.2
- Wan 2.2 : Apache-2.0 code ET poids, aucun seuil de revenus, aucun gating, aucun droit revendiqué sur les sorties. Licence plus simple, mais vidéo muette et 24-80 Go VRAM selon variante.
## Procédure avant tout usage client
1. Identifier le checkpoint exact (nom de fichier) et sa licence datée.
2. Vérifier seuil de revenus de l'entité qui publie, pas seulement du créateur.
3. Conserver capture de la licence et date de lecture dans le dossier du projet.
4. Ne jamais écrire « Apache-2.0 » pour des poids LTX dans un devis ou une fiche.
## Sources officielles
- https://github.com/Lightricks/LTX-2 (tableau licences par modèle)
- https://github.com/Lightricks/LTX-Video (section License)

## Règles non négociables (utilisateur)
- Sortie 720p par défaut (720x1280 vertical), jamais 1080p/HD sauf demande explicite.
- Aucun filigrane visible livré ; un outil gratuit filigrané est écarté.
- Long montage = clips de 5 s enchaînés, pas un clip long unique.
- Aucun paiement, compte ou clé sans accord explicite ; prix/quotas annoncés honnêtement.
- Consentement réel pour visage/voix d'une vraie personne ; voix off jamais découpée mot à mot.
- Machine Muse de référence : 4 cœurs partagés, 7,8 Go RAM (~0,6-2 Go libres mesurés), aucun GPU, ~110 Go disque.
- Ne jamais annoncer « gratuit illimité » ni « coût nul » : licence gratuite, mais GPU, électricité et minutes de calcul restent à charge.

## Procédure de validation avant livraison
1. Écrire le livrable en une phrase : sujet, action unique, durée 5 s, format vertical 720p.
2. Vérifier la machine réelle visée : VRAM, RAM système, disque libre, version CUDA/PyTorch.
3. Relire la licence du checkpoint exact et noter sa date dans le dossier projet.
4. Télécharger depuis la source officielle uniquement, vérifier la taille du pack avant lancement.
5. Générer un clip test court avec seed fixe et prompt noté, jamais une série d'emblée.
6. Mesurer temps réel, pic VRAM et RAM du clip test ; extrapoler la série avec ces chiffres.
7. Contrôler image par image : identité, mains, texte parasite, filigrane, débordement.
8. Contrôler l'audio s'il existe : langue, synchro, niveau ; sinon ajouter la voix au montage.
9. Comparer au brief : produit entier visible, action lisible sans le son, sous-titres au montage.
10. Si le clip échoue deux fois au même endroit, changer d'angle ou de modèle, pas seulement de seed.
11. Exporter en 720p H.264, vérifier durée et résolution avec ffprobe avant envoi.
12. Archiver prompt, seed, modèle, quantification et temps de calcul avec le fichier livré.
13. Annoncer honnêtement ce qui est natif, upscalé, quantifié ou hébergé dans le compte rendu.
14. Ne jamais promettre un délai de série sans le temps mesuré du clip test.
15. En cas d'OOM : réduire résolution ou frames, activer offload, puis seulement changer de quantification.
16. Garder un plan B motion design local si le GPU ou le quota tombe pendant la production.
17. Noter la version exacte du dépôt cloné (commit) pour reproduire le résultat.
18. Séparer poids, cache et sorties sur le disque pour ne pas saturer le système.
19. Tester la lecture du fichier final sur téléphone avant de le déclarer livrable.
20. Si un chiffre matériel vient d'un comparatif, le revérifier sur la source officielle.
21. Conserver les clips ratés utiles comme contre-exemples de prompt, pas comme livrables.
22. Clore par un compte rendu chiffré : modèle, licence, temps, résolution, réserves.
