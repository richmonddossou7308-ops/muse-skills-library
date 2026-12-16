---
name: client-vpn-windows-configs-tierces-prudent
description: Évaluer et utiliser prudemment un client VPN/proxy Windows multi-protocoles type Ninety ou sing-box avec configurations et abonnements tiers. Use when: importer VLESS, VMess, Trojan, Shadowsocks, Hysteria, TUIC, WireGuard, AmneziaWG ou WARP, choisir Proxy/System Proxy/TUN, vérifier signature, fuites DNS/IP/IPv6, kill switch et routage. Not for: vérifier une offre VPN premium gratuite (securite-vpn-offres-gratuites-verification), monter son propre serveur WireGuard (homelab-wireguard-vpn, vpn-setup), ni contourner une politique d'entreprise ou la loi.
---

# Client VPN Windows et configurations tierces — usage prudent

## Principe
Un client VPN n'est pas un service VPN et ne rend pas son serveur digne de confiance. La confidentialité dépend du fournisseur du serveur, de la configuration, du routage, du DNS et de Windows. Ne jamais promettre l'anonymat.

## Avant installation
1. Partir uniquement du dépôt ou du site officiel du projet ; refuser miroirs, raccourcisseurs et « versions premium » repackagées.
2. Vérifier licence du client et licences des moteurs embarqués : elles peuvent différer.
3. Distinguer signature Authenticode Windows, signature du mécanisme de mise à jour et sommes SHA-256. L'une ne remplace pas les autres.
4. Si le projet annonce une candidature à un programme de signature sans acceptation publiée, traiter les binaires comme non prouvés signés Authenticode : alerte SmartScreen possible, contrôle renforcé, jamais désactivation de Defender ou SmartScreen.
5. Prendre la dernière version supportée, pas un ancien lien direct circulant sur les réseaux. Lire les notes de sécurité récentes.
6. Sauvegarder l'état réseau utile et savoir restaurer proxy système, routes et DNS avant les modes TUN, kill switch ou anti-DPI.

## Choisir le mode
- **Proxy local** : périmètre le plus étroit ; seules les applications configurées passent par le tunnel. Bon premier test.
- **Proxy système** : couvre les applications qui respectent le réglage Windows ; celles qui l'ignorent fuient hors tunnel.
- **VPN/TUN** : couverture la plus large, mais droits administrateur, routes, DNS, pare-feu et conflits avec d'autres VPN. À activer délibérément après test.
- **Kill switch / tunnel strict** : utile seulement après preuve qu'il bloque réellement le trafic quand le tunnel tombe, sans couper durablement le réseau au redémarrage.
- **Outils anti-DPI** : ils modifient le comportement réseau et peuvent envoyer des sondes hors tunnel ; les activer séparément, jamais en lot avec TUN et kill switch au premier essai.

## Configurations et abonnements tiers
- Une URL d'abonnement, un UUID, un mot de passe, un token ou une clé privée sont des identifiants : jamais dans un chat public, une issue, une capture ou un journal partagé.
- Le fournisseur du serveur voit au minimum l'adresse IP réelle à la connexion et les métadonnées de destination non chiffrées de bout en bout. Une configuration gratuite inconnue peut journaliser, injecter du DNS menteur ou disparaître.
- Ne pas importer de configuration dont la provenance, le propriétaire et la politique de journalisation sont inconnus pour des comptes sensibles.
- Se méfier des réponses d'abonnement qui demandent d'exécuter des fichiers, d'ajouter des règles locales, d'envoyer un identifiant d'appareil ou de désactiver des protections. L'identifiant d'appareil reste désactivé sauf nécessité comprise.
- Actualiser un abonnement peut révéler l'IP réelle au fournisseur si la requête part hors tunnel. Refuser tout repli direct silencieux ; confirmer explicitement avant une actualisation directe.
- Les exports et dossiers portables peuvent contenir profils et clés en clair. Préférer le stockage protégé du système ; sinon chiffrer le dossier portable avec un mot de passe fort et le traiter comme un coffre.

## Test de fuite, dans cet ordre
1. Noter IP publique, résolveur DNS et IPv6 avant connexion.
2. Connecter en mode Proxy, vérifier une application configurée et une non configurée : la différence doit être comprise, pas découverte plus tard.
3. Passer en Proxy système puis TUN seulement si nécessaire ; retester IP, DNS et IPv6 à chaque mode.
4. Couper le tunnel brutalement et vérifier le comportement réel : blocage, repli direct ou perte réseau.
5. Redémarrer Windows et vérifier restauration du proxy, des routes et du DNS, puis déconnexion propre.
6. Tester les exceptions LAN et les règles par domaine, IP et programme une par une ; une règle large peut vider le tunnel de son sens.
7. Consigner version, mode, résultats et anomalies sans aucun secret.

## Signaux d'arrêt
- Binaire venu d'ailleurs que la source officielle, signature incohérente, demande de désactiver l'antivirus.
- Configuration qui exige des droits ou des fichiers locaux sans rapport avec la connexion.
- Fuites DNS/IPv6 persistantes, repli direct silencieux, proxy système non restauré.
- Promesse d'anonymat total, de premium gratuit illimité ou de serveurs inconnus « sans journaux » non prouvée.

## Voisines
- `securite-vpn-offres-gratuites-verification` pour une clé ou un premium offert par un tiers.
- `homelab-wireguard-vpn` et `vpn-setup` pour son propre serveur.
- `optimisation-windows-prudente` pour les changements système Windows en lots mesurés.

## Requêtes annexes et diagnostics
- Un client sans télémétrie peut quand même contacter mises à jour, listes de règles, services d'adresse IP publique, tests de débit et endpoints de diagnostic.
- Ces services voient l'adresse IP utilisée pour la requête ; vérifier si elle part dans le tunnel ou directement.
- Les sondes anti-DPI peuvent devoir contourner le tunnel pour tester l'interface réelle : les lancer manuellement, en connaissance de cause.
- Désactiver les recherches géographiques externes si elles ne servent pas au diagnostic.
- Un formulaire de retour intégré peut envoyer message, versions et identifiant haché hors tunnel ; ne pas y joindre de configuration.
- Les journaux détaillés peuvent contenir domaines, adresses et chemins locaux : niveau sobre par défaut, expurgation avant partage.

## Cas Ninety vérifié le 15 décembre 2026
- Client Windows 10/11 x64, Tauri 2 et Rust, moteur sing-box et composants auxiliaires ; licence du client MIT.
- Il ne vend pas de serveurs : l'utilisateur apporte abonnement ou configuration.
- Version annoncée par le site officiel ce jour-là : v0.23.0 ; un lien v0.13.0 circulant est donc ancien.
- Politique de signature : candidature SignPath Foundation en cours, releases non présentées comme signées SignPath avant acceptation et activation du workflow.
- La signature vérifiée par le mécanisme de mise à jour ne prouve pas une signature Authenticode Windows.
- Version installée : données sensibles protégées par DPAPI selon la documentation ; version portable : texte clair par défaut, chiffrement optionnel Argon2id et XChaCha20-Poly1305.
- Actualisation d'abonnement et tunnel strict : refuser le repli direct silencieux, car il expose l'IP réelle au fournisseur.
- Seule la dernière version publique est activement supportée pour les correctifs de sécurité selon la politique du projet.
