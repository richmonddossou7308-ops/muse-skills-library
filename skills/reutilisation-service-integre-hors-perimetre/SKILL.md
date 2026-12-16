---
name: reutilisation-service-integre-hors-perimetre
description: Évaluer un outil tiers qui étend un service gratuit intégré à une application (VPN de navigateur, proxy, stockage, IA) hors de son périmètre prévu, en réutilisant session ou jetons du compte. Use when: projet open source promettant le VPN gratuit du navigateur pour tout le système, extraction de jeton, proxy local branché sur un compte gratuit, quota gratuit détourné vers d'autres apps. Not for: vérifier une offre VPN premium gratuite (securite-vpn-offres-gratuites-verification), client VPN avec configurations tierces (client-vpn-windows-configs-tierces-prudent), ni monter son propre serveur (homelab-wireguard-vpn).
---

# Réutilisation d'un service intégré hors périmètre — évaluation

## Principe
Un service gratuit intégré (VPN de navigateur, proxy, IA, stockage) est offert pour un périmètre précis : une application, un quota, des pays, un usage personnel. Un outil tiers qui l'étend à tout le système ne crée pas un droit nouveau ; il déplace le risque sur le compte de l'utilisateur. La licence open source de l'outil ne vaut pas autorisation du fournisseur du service.

## Identifier le service exact
1. Nommer le produit réel derrière l'annonce : fonction intégrée gratuite, produit payant séparé, extension, relais. Les noms voisins entretiennent la confusion.
2. Lire la page officielle : périmètre couvert (navigateur seul ou appareil entier), quota mensuel, pays éligibles, compte requis, partenaire technique qui voit les destinations.
3. Vérifier si le pays de l'utilisateur figure dans la liste officielle actuelle, et si le déploiement est progressif : éligible sur le papier ne veut pas dire disponible sur son compte.
4. Noter ce que le fournisseur vend à côté : si l'extension hors périmètre remplace exactement le produit payant, l'incitation à fermer le robinet est forte.

## Mécanisme de l'outil tiers
- D'où vient l'accès : lecture de la session locale de l'application, jeton demandé au serveur du compte, connexion dans une fenêtre de l'outil, transfert de session entre appareils. Chaque voie expose un identifiant de compte.
- Où le jeton est stocké, chiffré ou en clair, et qui d'autre peut le lire (autres programmes du même utilisateur, sauvegarde, synchronisation).
- Périmètre ajouté : proxy local pour les apps configurées, ou routage système complet type TUN avec droits administrateur, routes, DNS et pare-feu modifiés.
- Composants téléchargés au vol (moteur de tunnel, listes, proxys de secours du développeur) : provenance, signature, et tiers supplémentaire qui voit le trafic.
- Fonctions annexes qui élargissent la surface : partage sur le réseau local, DNS intelligent pour d'autres appareils, filtrage avec certificat local, relais par scripts tiers.

## Conformité et risque compte
1. Lire les conditions du fournisseur : usage personnel, interdiction de revente ou d'exploitation commerciale, suspension possible en cas de violation ou de risque.
2. Si le projet lui-même avertit que l'usage est probablement hors de l'usage prévu, le traiter comme un aveu de risque, pas comme une garantie.
3. Conséquences possibles : quota épuisé par le trafic système, fonction désactivée, compte restreint ou fermé, perte des services liés au même compte.
4. Ne jamais fournir de méthode pour contourner une limite de pays, de quota ou de périmètre quand les conditions l'interdisent ; proposer la voie officielle ou une alternative propre.

## Sécurité locale
- Binaires non signés et alertes du système contournées manuellement : confiance aveugle dans un jeune projet, à réserver à une machine de test.
- Aide réseau privilégiée persistante (tâche planifiée, règle sudo, helper root) : savoir la retirer et vérifier sa disparition.
- Kill switch et protection des fuites DNS/IPv6 annoncés ne valent que prouvés par test de coupure réelle.
- Proxy local partagé sur le réseau : d'autres appareils consomment le quota et engagent la responsabilité du compte.
- Mises à jour automatiques d'un outil qui détient session et droits réseau : chaque version est un nouveau tiers de confiance.

## Décision
- Usage officiel dans le périmètre : oui, c'est la voie gratuite légitime.
- Extension hors périmètre sur le compte principal : non, le gain ne vaut pas le compte.
- Besoin système entier réel : produit officiel payant si disponible dans le pays, serveur personnel WireGuard, ou client neutre avec une configuration de confiance.
- Ne jamais utiliser ce type d'outil pour simuler une localisation dans une démarche qui exige la vraie position (vérification d'éligibilité, essai régional, partage de localisation).

## Grille de vérification datée
Consigner, avec la date de lecture des sources officielles :
- nom exact du service intégré et du produit payant voisin ;
- quota gratuit et date de remise à zéro ;
- liste officielle des pays et présence du pays de l'utilisateur ;
- compte requis ou non, et partenaire technique nommé ;
- âge du projet tiers, étoiles, commits, nombre de releases ;
- licence de l'outil et mention d'affiliation ou non ;
- avertissements du projet sur l'usage prévu par le fournisseur ;
- droits demandés par le mode système complet ;
- signature des binaires de chaque plateforme ;
- composants téléchargés pendant l'exécution ;
- lieu de stockage des jetons et chiffrement annoncé ;
- fonctions de partage réseau et de transfert de session ;
- procédure de retrait de l'aide privilégiée ;
- alternatives officielles et leur prix public ;
- ce qui n'a pas été téléchargé, installé ni connecté.

## Signaux d'arrêt immédiat
- L'outil demande le mot de passe du compte dans sa propre interface.
- Le jeton de session part vers un serveur du développeur.
- Le quota gratuit est présenté comme illimité ou contournable.
- Plusieurs comptes sont proposés pour multiplier le quota.
- Le binaire vient d'un miroir ou d'un raccourcisseur.
- L'antivirus ou l'alerte système doit être désactivé durablement.
- Aucune procédure de désinstallation de l'aide réseau n'existe.
- Le projet promet l'anonymat total ou l'absence de journaux non prouvée.

## Voisines
- `securite-vpn-offres-gratuites-verification` pour une offre premium gratuite ou une clé partagée.
- `client-vpn-windows-configs-tierces-prudent` pour les modes proxy/TUN et les configurations tierces.
- `homelab-wireguard-vpn` et `vpn-setup` pour son propre serveur.
