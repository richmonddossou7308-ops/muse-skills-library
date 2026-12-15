---
name: migration-vercel-cloudflare-netlify-zero-downtime
description: "Use when: migrating a live Next.js site from Vercel Hobby to Cloudflare Pages or Netlify free for commercial-use compliance, without downtime, keeping the database and orders intact. Not for: blind redeploys, changing domain and host the same day without a rollback plan."
---

# Migration Vercel → Cloudflare Pages / Netlify sans coupure

Skill originale, vérifiée le 13 décembre 2026. Cas réel : site
commercial (boutique, inscriptions payantes) hébergé sur Vercel
Hobby, alors que les conditions Hobby réservent le plan à l'usage
personnel non commercial et permettent la désactivation sans préavis.
Cloudflare Pages et Netlify Free n'ont pas cette interdiction
(quotas durs à la place). Migrer = se mettre en conformité gratuitement.

## Quand l'utiliser / quand éviter

Use when: site en production à déplacer sans perdre commandes,
comptes ni référencement. Éviter de migrer la veille d'un lancement
ou en changeant aussi de domaine et de base le même jour.

## Étapes concrètes

1. **Inventaire** : routes serveur, API, cron, websockets, variables
   d'environnement, base (ex. Neon PostgreSQL : elle reste, seul
   l'hébergeur du code change), uploads, e-mails, paiements.
2. **Cible** : Cloudflare Pages si trafic statique/vidéos (bande
   passante statique non plafonnée annoncée, 500 builds/mois,
   fichier ≤ 25 Mio, Functions 100 000 req/jour partagées Workers) ;
   Netlify si besoin de formulaires intégrés et que 300 crédits/mois
   suffisent (~15 Go si tout part en bande passante).
3. **Adapter** : Next.js sur Cloudflare via l'adaptateur OpenNext
   (runtime Workers, pas Node complet : vérifier chaque API Node
   utilisée) ; sur Netlify via le runtime Next.js officiel.
   Tester les routes critiques en préproduction, pas en production.
4. **Double marche** : déployer la cible sur son URL temporaire,
   mêmes variables d'environnement de production, même base.
   Parcours complet testé : commande/inscription réelle de test,
   paiement, e-mail, admin, téléphone réel.
5. **TTL bas** : 24-48 h avant la bascule, baisser le TTL DNS du
   domaine à 300 s. Sans domaine propre (URL *.vercel.app), pas de
   bascule DNS possible : communiquer la nouvelle URL et garder
   l'ancienne en redirection/page d'annonce le temps de transition.
6. **Bascule** : pointer le DNS vers la cible, surveiller logs et
   erreurs, garder Vercel actif en repli au moins 7 jours.
7. **Après** : vérifier HTTPS, redirections www/apex, sitemap,
   Search Console, liens annuaires/QR mis à jour, quotas notés.

## Pièges

- Fichier vidéo > 25 Mio refusé sur Cloudflare Pages gratuit :
  compresser ou héberger les médias ailleurs avant de migrer.
- API Node non supportées sur Workers découvertes en production.
- Variables d'environnement oubliées (paiement, SMTP, secrets) :
  le site répond mais ne vend plus.
- Couper Vercel le jour même : aucun retour arrière si la cible casse.
- Croire Netlify « 100 Go gratuits » : les crédits couvrent tout.

## Critères testables

- Parcours argent testé de bout en bout sur la cible avant bascule.
- Zéro coupure mesurée pendant la bascule (ancien et nouveau répondent).
- Commandes/données intactes, comptées avant et après.
- Plan de retour arrière écrit et repli gardé 7 jours minimum.

## Prérequis, prix et limites du gratuit

- Cibles gratuites sans carte ; aucun compte créé sans accord explicite.
- Vercel Pro (payant, par siège) reste l'alternative si le runtime
  Node complet est indispensable : le chiffrer, ne pas le subir.
- Mobile-first : 360 px d'abord, fluidité du scroll mesurée.

## Livrable attendu

Site migré et conforme, mesures avant/après, limites restantes
écrites, repli et date de coupure de l'ancien hébergeur notés.

## Checklist de mise en production

- Inventaire et variables vérifiés, secrets hors dépôt.
- Préproduction testée sur téléphone réel, paiement prouvé.
- TTL baissé à l'avance, bascule surveillée, repli conservé.
- Quotas gratuits notés avec alerte à 70 %.
