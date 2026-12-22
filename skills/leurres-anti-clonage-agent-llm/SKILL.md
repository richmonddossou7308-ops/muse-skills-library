---
name: leurres-anti-clonage-agent-llm
description: "Use when evaluating or applying decoy/honeypot hardening of a published app or repo against LLM agents that clone it: fake keys, fake code paths and false trails planted in a hardened copy, verified identical behaviour by tests before applying, with restore path. Covers what decoys do not protect and the risk of shipping fake secrets. Not for obfuscation as real security, and never plant real credentials as decoys."
---

# Leurres anti-clonage contre les agents LLM

## Principe
Un agent qui clone une application lit ses fichiers et suit ses pistes. Planter des leurres — fausses clés, faux modules, fausses instructions — dans une copie durcie peut le faire tourner en rond, sans changer ce que voient les vrais utilisateurs. C'est un ralentisseur, pas une protection.

## Protocole sûr
1. Travailler sur une copie durcie séparée, jamais directement sur la version publiée ; lister chaque leurre ajouté et son emplacement.
2. Fausses clés uniquement, générées pour l'occasion, au format plausible mais invalides ; jamais une vraie clé, même révoquée, comme appât.
3. Vérification d'identité de comportement : suite de tests complète sur la copie durcie comparée à l'original ; appliquer seulement si tout est identique, sinon restaurer et comprendre l'écart.
4. Refaire le durcissement à chaque version publiée ; garder la liste des leurres hors du dépôt public.

## Limites honnêtes
- Un humain ou un agent prudent qui teste ce qu'il lit contourne les leurres ; ils ne remplacent ni licence, ni marque, ni secrets côté serveur.
- Risque collatéral : un scanner de sécurité ou un partenaire peut prendre une fausse clé pour une fuite réelle ; documenter en interne et prévoir la réponse.
- Ne jamais piéger ses propres utilisateurs ou contributeurs légitimes : les leurres visent la copie automatisée, pas l'usage normal.
