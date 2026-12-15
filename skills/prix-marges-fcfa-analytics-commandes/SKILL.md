# Prix / marges FCFA + analytics commandes — local

Outil : `~/workspace/tools/ecommerce/ecom.py prix|analytics`. Preuves 14 déc. 2026 : marge 1 700 FCFA (34 %) sur prix 5 000 ; analytics 3 commandes test, CA validé 22 500 FCFA, export CSV.

## Marge
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py prix --prix 5000 --achat 2800 --transport 300 \
  --emballage 100 --frais-pct 2 --marge-cible 35
```
Sortie : coût total, frais de vente, marge FCFA et %, coefficient, prix pour marge cible.
Inclure tous les coûts réels : achat, transport, emballage, frais passerelle/livraison offerte.
Ne jamais fixer un prix sur le seul prix d'achat.

## Analytics commandes
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py analytics --commandes commandes.csv --export-csv ca-par-produit.csv
```
Colonnes : `produit,quantite,prix_unitaire,statut` (statut payee/livree comptés, annulee exclue).
Sortie : commandes, taux de validation, CA, panier moyen, top produits.
Pour aller plus loin : pandas 2.1.4 (python système) et duckdb CLI déjà installés.

## Règles
1. Chiffres issus des vraies commandes ; étiqueter toute donnée de test.
2. Marge cible réaliste selon la catégorie, vérifier le prix marché avant d'augmenter.
3. Suivre le taux d'annulation : un CA brut sans validation trompe.
4. Recalculer après chaque changement de coût transport ou de frais.

## Dépannage
- Numéro WhatsApp refusé : vérifier le format international et le préfixe 01 béninois.
- PDF illisible ou prix faux : régénérer depuis le CSV corrigé, ne pas retoucher le PDF.
- Photo absente du catalogue : vérifier le chemin d'image dans le CSV.
- Total incohérent : contrôler quantités et prix unitaires dans le fichier source.
- Caractères accentués : fichier source en UTF-8, tester avec é/è/ç avant envoi massif.
## Bonnes pratiques
- Garder les CSV sources versionnés par date, ce sont eux la vérité.
- Tester sur un exemple étiqueté avant la première vraie commande.
- Archiver les PDF envoyés avec leur numéro de référence.
- Ne jamais mélanger données de test et données clients réelles.
- Vérifier la taille des fichiers avant envoi WhatsApp (connexion mobile).
## Limites honnêtes
- Outil local : pas d'envoi automatique, pas d'encaissement, pas de synchronisation stock.
- L'envoi WhatsApp et le paiement restent des gestes séparés et validés.
- Pour l'automatisation complète, voir la skill choix-plateforme-ecommerce-benin.
## Vérification finale avant livraison
- Le fichier produit s'ouvre et se relit sans erreur.
- Les montants FCFA correspondent aux prix confirmés par le vendeur.
- Le numéro WhatsApp est celui du vendeur, testé par un lien wa.me.
- Aucune donnée de test ne subsiste dans le document client.
- Le nom de fichier porte la référence et la date.
- Une copie est archivée avec le CSV source correspondant.
- Le client reçoit le fichier par le canal convenu, pas en masse.
- Tout écart est corrigé à la source puis régénéré.
- La preuve (commande, sortie, taille) est notée si le travail est journalisé.
- En cas de doute sur un prix ou un stock, demander avant d'envoyer.
## Historique et suivi
- Noter la date de génération et la version du fichier source.
- Conserver les anciennes versions hors du dossier d'envoi.
- Signaler au vendeur tout changement de prix ou de numéro.
- Refaire la preuve complète après toute mise à jour de l'outil.
- Ne pas écraser un document déjà transmis au client.
- Ranger les sorties par mois pour retrouver une commande.
- Supprimer les fichiers temporaires contenant des données clients.
- Garder ce mode d'emploi avec l'outil, pas seulement en mémoire.
