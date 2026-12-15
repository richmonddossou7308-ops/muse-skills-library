Note d'installation (Dec 10, 2026) : en amont, cette skill vit dans un plugin dont la racine
est deux niveaux au-dessus du dossier de la skill, et le SKILL.md parle de scripts/ à
`<racine-plugin>/scripts/`. Ici, les dossiers scripts/, references/ et templates/ ont été
copiés DANS le dossier de la skill : les scripts sont donc à `<skill>/scripts/<nom>.py`
(et non `<skill>/../../scripts/`). Le dossier docs/ (16 Mo) n'a pas été copié.
Aucun script n'a été exécuté à l'installation ; FFmpeg 6.1+ et Python 3.10+ sont requis à l'usage.
