# LivePortrait — clone + venv + poids prêts, NON exécuté (2,3 Go local, rien d'inclus ici)

- Clone officiel KlingAIResearch (commit 9b294b3), licence MIT ; détecteur
  InsightFace buffalo_l bundlé = **non commercial** (réserve usage client).
- Venv dédié torch 2.5.1+cpu : versions épinglées dans `requirements-venv.txt`.
- Poids humains ~629 Mo téléchargés localement, **non inclus** dans ce dépôt.
- État 13 déc. 2026 : test CPU reporté (RAM disponible mesurée 143–485 Mio,
  risque OOM) et confirmation renouvelée requise après signalement de risque
  d'exécution avant tout lancement/import du code du dépôt. Aucun fichier du
  dépôt amont n'est copié ici.
- Détail : `../REGISTRE-OUTILS.md` §17 et §24 ; variante lot B (warping TPS
  maison testé) : `../lotb-portrait-cpu/README-LOTB.md`.
- Consentement documenté requis pour visage/voix de personnes réelles.
