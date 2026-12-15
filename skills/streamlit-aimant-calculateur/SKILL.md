---
name: streamlit-aimant-calculateur
description: Déployer un calculateur/outil gratuit sur Streamlit Community Cloud depuis GitHub, limites et sleep compris. Use when: Streamlit Community Cloud gratuit, calculateur public. Not for: dashboard interne (streamlit-dashboards).
---

# Streamlit aimant
## Limites officielles
Gratuit, apps publiques depuis repo GitHub (admin requis), ~0,078-2 CPU, 690 Mo-2,7 Go RAM, ≤50 Go, sleep après 12h sans trafic (visiteur réveille), 1 seule app privée, hébergement US, sous-domaine streamlit.app.
## Usage aimant
- Bon pour outil data: simulateur prix/marge multi-produits, analyse CSV ventes exporté, graphique partageable.
- Mauvais pour trafic froid mobile: réveil lent après sleep = perte. Réserver au trafic chaud (lien depuis produit/contenu), l'outil instantané reste en static.
- Repo public = code visible: ne jamais y mettre le contenu payant, seulement l'outil gratuit.
## Autonomie
A: app.py + requirements + repo. B: connexion GitHub à share.streamlit.io (1 geste). C: aucune.
