---
name: verification-fuite-donnees-reponse-compte
description: Vérifier si un email ou un mot de passe apparaît dans une fuite de données connue (Have I Been Pwned, Pwned Passwords) et mener la réponse post-fuite sans jamais exposer ses identifiants. Use when: « mon email a fuité ? », lien Have I Been Pwned reçu, alerte de fuite, mot de passe réutilisé sur beaucoup de comptes, sécuriser boutiques/réseaux sociaux/directories après une fuite. Not for: tester les identifiants d'autrui, credential stuffing, récupérer un compte déjà piraté (procédure de récupération du fournisseur), ni audit de sécurité d'un site (voir les skills sécurité web).
---

# Vérification de fuite de données et réponse post-fuite

## Règles non négociables
1. **Jamais de mot de passe complet sur un site tiers**, dans un chat, ou à un « vérificateur » inconnu. Seule exception : le vérificateur officiel Pwned Passwords (haveibeenpwned.com/Passwords), qui hache localement et n'envoie que les 5 premiers caractères du hachage SHA-1 (k-anonymité).
2. **Ne jamais soumettre l'email de quelqu'un d'autre** à sa place sans son accord, et ne jamais demander à l'utilisateur son mot de passe pour « vérifier pour lui ». Il tape lui-même, sur son appareil, sur le domaine officiel tapé à la main (pas un lien reçu par email/message : les copies phishing existent).
3. Un résultat « not pwned » ne prouve **pas** que le compte est sûr : seules les fuites connues et indexées sont cherchées. Fuites non publiques, vendues en privé, stealer logs non indexés ou récents peuvent exister sans apparaître.
4. Un résultat « pwned » prouve que l'adresse figurait dans telle fuite chargée, avec les classes de données indiquées (mot de passe haché, téléphone, etc.). Il ne prouve pas que le mot de passe actuel est compromis, ni qu'un compte précis a été piraté.

## Ce que Have I Been Pwned vérifie exactement
- Service de Troy Hunt (depuis 2013, Superlative Enterprises, Australie) : index de fuites déjà survenues et circulantes, chargées après vérification. Il ne pirate rien et ne cherche pas de nouvelles fuites en direct.
- Recherche email (gratuite, sans compte) : liste des fuites indexées contenant l'adresse, dates et classes de données exposées. Les mots de passe correspondants ne sont **pas** chargés avec les emails et ne sont jamais renvoyés.
- Fuites « sensibles » (ex. sites adultes) : invisibles en recherche publique, visibles seulement par le propriétaire vérifié via le tableau de bord (lien envoyé à l'adresse).
- Pastes : apparitions dans des dumps publics. Stealer logs : identifiants capturés par malware sur machines infectées ; HIBP indexe les domaines des sites concernés (détail réservé aux abonnements Pro via API ; l'apparition personnelle reste visible sans payer).
- Notifications gratuites : inscription vérifiée par lien email, alerte quand l'adresse apparaît dans une nouvelle fuite chargée.
- Payant : API de recherche par email/domaine et monitoring de domaine au-delà de 10 adresses fuitées (Core dès 4,39 $/mois facturé annuellement au 15 déc. 2026, Pro dès 379 $/mois avec stealer logs et k-anonymité email). Un particulier n'a pas besoin de payer.
- Confidentialité : selon la FAQ et la politique de confidentialité officielles, les recherches ne sont pas journalisées comme contenu ; seuls des logs serveur minimaux (jusqu'à 31 jours) servent au fonctionnement et à l'anti-abus. La recherche email envoie forcément l'adresse complète au serveur (différence avec le mot de passe, qui ne part jamais en clair ni en hachage complet).

## Pwned Passwords (k-anonymité)
1. L'appareil calcule le SHA-1 du mot de passe localement.
2. Seuls les 5 premiers caractères hexadécimaux du hachage partent vers l'API (gratuite, sans clé).
3. Le serveur renvoie tous les suffixes commençant par ce préfixe, avec leur nombre d'occurrences.
4. La comparaison se fait localement. Le service ne connaît ni le mot de passe, ni son hachage complet, ni à qui il appartient.
- Un mot de passe trouvé, même une seule fois, est à abandonner partout : les attaquants testent ces listes en premier (credential stuffing).
- Préférer le vérificateur intégré du gestionnaire de mots de passe ou du navigateur quand il existe (même principe), plutôt que taper ses mots de passe actuels un par un sur un site.

## Procédure pour l'utilisateur (sur son téléphone)
1. Taper soi-même `haveibeenpwned.com` dans le navigateur, vérifier le domaine exact et le cadenas HTTPS.
2. Rechercher chaque adresse email utilisée pour des comptes importants, une par une.
3. Noter les fuites trouvées : service, date, classes de données (surtout « passwords »).
4. Activer les notifications gratuites pour chaque adresse principale (vérification par lien reçu).
5. Ne rien payer, ne créer aucun compte payant : inutile pour un particulier.

## Réponse si une adresse apparaît (ordre de priorité)
1. **Comptes à mot de passe réutilisé d'abord** : si le mot de passe de la fuite (ou un proche) sert ailleurs, le changer partout où il est réutilisé — c'est le risque n°1, avant même le compte fuité lui-même.
2. **Comptes critiques ensuite** : email principal (il réinitialise tout le reste), boutiques/paiement, réseaux sociaux, directories, hébergeurs. Mot de passe unique et long par compte, généré et stocké dans un gestionnaire de mots de passe.
3. **2FA partout où c'est proposé** : application d'authentification ou passkey plutôt que SMS quand le choix existe ; passkeys en priorité sur Google, réseaux sociaux et boutiques qui les acceptent.
4. **Sessions et accès** : déconnecter les sessions inconnues, vérifier les règles de transfert/redirection de la boîte email, les applications tierces autorisées, les numéros/emails de récupération.
5. **Vigilance phishing renforcée** : les données fuitées (nom, téléphone, services utilisés) servent à des messages ciblés crédibles. Ne jamais se connecter via un lien reçu ; passer par l'application ou le site tapé à la main. Aucun service légitime ne demande le mot de passe ou un code 2FA par message.
6. **Données financières** : si une fuite expose des données de paiement, surveiller les transactions et contacter l'émetteur au moindre doute.
7. Ne pas paniquer ni tout changer dans le désordre : traiter par lots (critiques, réutilisés, puis le reste), noter ce qui est fait.

## Limites honnêtes à dire
- Index incomplet par nature : fuites jamais rendues publiques, vendues en privé, ou pas encore chargées n'apparaissent pas.
- Délai fréquent entre la fuite réelle et son chargement dans HIBP (parfois des années).
- « Pwned » sur une vieille fuite avec mot de passe déjà changé et unique = risque faible ; le danger vient de la réutilisation et des données personnelles pour le phishing.
- HIBP ne dit pas si un compte est actuellement piraté, ne nettoie rien, et ne remplace ni gestionnaire de mots de passe, ni 2FA, ni vigilance.

## Pièges
- Faux sites « check your password » qui récoltent les mots de passe en clair : ne jamais y taper quoi que ce soit.
- Emails d'alerte imitant HIBP pour faire cliquer : vérifier l'expéditeur, aller sur le site à la main.
- Payer un « service de suppression de vos données des fuites » : impossible de retirer une donnée déjà copiée partout ; l'argent est perdu.
- Tester l'email ou le mot de passe d'un tiers : hors périmètre, sans consentement c'est une intrusion dans sa vie privée.

## Cas particulier : beaucoup de comptes (directories, boutiques, réseaux)
- Dresser la liste des comptes par adresse email utilisée, sans jamais écrire les mots de passe dans la liste.
- Prioriser : email principal, paiement/boutiques, réseaux sociaux publics, hébergeurs et registrars, puis directories et comptes secondaires.
- Un mot de passe par compte, généré par le gestionnaire ; les comptes secondaires oubliés sont la porte d'entrée classique.
- Activer les notifications HIBP sur chaque adresse principale, pas sur les alias jetables.
- Refaire la vérification après chaque alerte reçue, et une fois par trimestre en routine.
- Garder les codes de récupération 2FA hors ligne (papier ou gestionnaire), jamais en capture d'écran dans la galerie.
