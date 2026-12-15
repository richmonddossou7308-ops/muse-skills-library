# Étiquettes de livraison PDF — local

Outil : `~/workspace/tools/ecommerce/ecom.py etiquettes` (reportlab + segno). Preuve 14 déc. 2026 : 3 étiquettes test avec QR et montant à encaisser, PDF relu.

## Entrée
CSV/JSON : `ref,client,telephone,adresse,ville,total` (total = à encaisser en livraison, optionnel).
Données réelles de la commande uniquement, jamais de client inventé.

## Commande
```bash
~/workspace/tools/ecommerce/venv/bin/python ~/workspace/tools/ecommerce/ecom.py etiquettes --commandes commandes.csv --out etiquettes.pdf
```
Chaque étiquette : référence, nom, téléphone, adresse, ville, montant à encaisser, QR interne `ref|client|téléphone`.

## Règles terrain
1. Téléphone en gros caractères : c'est lui que le livreur appelle.
2. Montant à encaisser seulement si paiement à la livraison confirmé.
3. Une étiquette par colis ; référence unique, jamais réutilisée.
4. Relire avant impression : ville, téléphone, montant.
5. Le QR est interne (pas un suivi transporteur) : ne pas promettre de tracking client dessus.
6. Protéger les données : ne pas partager le PDF d'étiquettes hors livreur concerné.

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
