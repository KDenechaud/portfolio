# Portfolio E5 — Kilian Denechaud

Portfolio pour l'épreuve E5 du BTS SIO (option SLAM). Site statique en HTML/CSS, sans framework ni build obligatoire, hébergé sur GitHub Pages.

## Structure

```
portfolio-e5/
├── index.html, parcours.html, realisations.html, competences.html,
│   veille.html, projet.html, contact.html, mentions-legales.html
├── realisations/          une page par réalisation (neodesk, bookkeeper-ai, veille-ia, wifi-invite)
├── documents/             PDF de preuves + tableau-de-synthese-e5.xlsx  ← À DÉPOSER
├── assets/style.css       design (couleurs dans :root)
├── assets/nav.js          menu mobile uniquement (le site marche sans JS)
├── pages/                 sources des pages (contenu seul, sans menu)
└── build.py               assemble pages/ → HTML final avec le menu commun
```

## Modifier du contenu

1. Édite le fichier dans `pages/` (ou `pages/realisations/`).
2. Lance `python build.py` à la racine : il régénère les `.html` avec le menu commun.
3. Les `.html` générés sont ce que GitHub Pages sert. Commit les deux (sources + générés).

Pour **ajouter une réalisation** : copie `pages/realisations/neodesk.html`, garde le même plan
(contexte, besoin, démarche, erreurs et corrections, résultat, compétences, preuves, bilan),
puis ajoute une carte dans `pages/realisations.html` et une colonne dans `pages/competences.html`.

Tu peux aussi éditer directement les `.html` finaux à la main sans `build.py` : le script n'est qu'une commodité.

## Avant le dépôt (checklist E5)

- [ ] Déposer dans `documents/` : CV, tableau de synthèse **au format .xlsx officiel de la circulaire**, PDF de preuves.
- [ ] Remplacer chaque mention `[À COMPLÉTER]` / `[à déposer]` (chercher `class="todo"`).
- [ ] Obtenir l'accord du maître d'apprentissage pour ce qui concerne SCC France.
- [ ] Vérifier qu'aucun secret, mot de passe ou identifiant ne figure dans le dépôt.
- [ ] Tester en navigation privée, sur un autre PC et sur téléphone en 4G : tout doit s'ouvrir **sans compte**.
- [ ] Cliquer tous les liens, y compris les PDF.
- [ ] Ne plus changer l'URL après l'avoir inscrite dans le tableau de synthèse.

## Déploiement GitHub Pages

```bash
git init
git add .
git commit -m "Portfolio E5: initial version"
git branch -M main
git remote add origin https://github.com/KDenechaud/portfolio.git
git push -u origin main
```
Puis Settings → Pages → Source : branch `main`, dossier `/ (root)`.
Adresse : `https://kdenechaud.github.io/portfolio/`

## Tester en local

```bash
python -m http.server 5500
```
Puis ouvrir http://localhost:5500
