# Choix plateforme e-commerce — Bénin, budget réel

## Verdict mesuré le 14 déc. 2026 (machine Muse : 7,8 Go RAM, ~0,8-1,1 Go libre, aucun Docker/PHP/MySQL/Postgres/Redis)
- **Medusa v2 (MIT, Node)** : Postgres obligatoire (pas de SQLite en v2), Redis en production, recommandation officielle ≥2 Go RAM par instance, build admin gourmand. Ici : **non installé, blocage prouvé** (RAM libre < minimum, pas de Postgres). Sur VPS dédié 2 vCPU/4 Go : viable, headless = storefront à construire.
- **Saleor (BSD-3, Python/Django/GraphQL)** : API + worker Celery + dashboard + Postgres + Redis, 4 Go RAM minimum pratique, 6-8 Go confortable. Ici : **non installé**. Plus lourd que Medusa, GraphQL puissant mais surdimensionné pour une boutique locale.
- **WooCommerce (GPL, WordPress)** : PHP 8.3+, MySQL 8.0+/MariaDB 10.6+, limite mémoire WP ≥256 Mo. Le plus léger des trois en RAM (~512 Mo-1 Go pour petite boutique), hébergement mutualisé bon marché, extensions Mobile Money locales à vérifier une par une. Ici : PHP/MySQL absents, pas d'installation locale sans stack.
- **Shopify (SaaS payant)** : Basic 39 $/mois (29 $ en annuel), aucun palier gratuit durable, Shopify Payments indisponible au Bénin → passerelle tierce + **2 % de frais Shopify** sur Basic en plus des frais de la passerelle. Compte + carte requis : jamais sans accord explicite.

## Règle de décision pour [boulangerie] / ClientPlus
1. Vente WhatsApp + catalogue PDF + Mobile Money manuel/partenaire (SASPay déjà en place) : **zéro plateforme**, coût 0, voir les skills outils locales dans ~/workspace/tools/ecommerce.
2. Vraie boutique web petit budget : WooCommerce sur hébergement PHP/MySQL, ou site Next.js existant + SASPay (déjà prouvé).
3. Produit SaaS multi-boutiques sur mesure : Medusa sur VPS 4 Go dédié, jamais sur cette VM partagée.
4. Saleor seulement si GraphQL multi-canal est un besoin prouvé.
5. Shopify seulement si le client paie l'abonnement et accepte les 2 % + passerelle.

## Avant toute installation
- Mesurer RAM libre (`free -m`), vérifier présence Postgres/Redis/PHP/MySQL/Docker.
- Comparer au minimum officiel du jour (docs de la plateforme), pas aux blogs.
- Ne jamais lancer un scaffold/build qui exige plus que la RAM libre : swap/OOM garantis.
- Épingler les versions, auditer les scripts d'installation, aucun compte sans accord.
- Chiffrer le coût total 12 mois : hébergement + domaine + passerelle + frais plateforme.
- Vérifier le paiement réellement utilisable au Bénin (Mobile Money) avant le design.

## Coûts 12 mois à comparer (ordre de grandeur, revérifier avant décision)
- WhatsApp + outils locaux : 0 FCFA de plateforme, temps de gestion manuel.
- WooCommerce : hébergement PHP/MySQL + domaine, extensions parfois payantes.
- Medusa VPS 4 Go : location serveur + domaine + sauvegardes, maintenance par soi-même.
- Saleor VPS 6-8 Go : serveur plus gros, maintenance Django/Celery.
- Shopify Basic : 39 $/mois + passerelle tierce + 2 % Shopify, en devises.
## Questions avant de choisir
1. Combien de commandes par jour, réellement, aujourd'hui ?
2. Le paiement Mobile Money est-il encaissable par la voie envisagée ?
3. Qui maintient le serveur, les sauvegardes, les mises à jour de sécurité ?
4. Le catalogue tient-il dans WhatsApp Business + PDF ?
5. Que se passe-t-il si la plateforme ferme le compte ou augmente ses prix ?
## Pièges
- Installer une plateforme lourde sur une machine partagée déjà saturée.
- Confondre « gratuit » (licence) et « sans coût » (serveur, temps, frais).
- Choisir Shopify sans vérifier Shopify Payments dans le pays du vendeur.
- Promettre un checkout Mobile Money non testé de bout en bout.
- Migrer sans exporter produits, clients et commandes dans un format ouvert.
## Sortie attendue
Verdict en une page : option retenue, coût 12 mois, RAM/serveur requis,
voie de paiement prouvée, risques, et ce qui déclencherait un changement.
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
