# Meal Planner

Une application Streamlit qui génère un menu de la semaine (du lundi au vendredi) à partir d'une liste de plats rapides à préparer, et qui suivra les statistiques nutritionnelles au fil du temps.

> **Statut:** projet en cours. Connexion, navigation, générateur de menu avec règles et échange de jours terminés. Prochaine étape: vraies recettes, puis sauvegarde des menus.

## Fonctionnalités
- [x] Connexion et gestion de session
- [x] Navigation dans la barre latérale
- [x] Menu de la semaine avec règles de variété et filtre sur le temps de préparation (V1, sans sauvegarde)
- [x] Échange manuel de deux jours après la génération
- [ ] Aperçu mensuel (statistiques et historique des menus)
- [ ] Explorer les recettes (végétarien / viande / poisson)
- [ ] Favoris
- [ ] Profil utilisateur et paramètres

## Technologies
Python, pandas, NumPy, SQL (SQLite), scikit-learn, Streamlit, Jupyter

## Lancer en local
```bash
git clone https://github.com/PhoredBP/meal_planner
cd meal_planner
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
streamlit run app.py
```
Créer `data/accounts.csv` avec les colonnes `nom,mot_de_passe`
(voir `data/accounts_example.csv` pour le format).

## Structure du projet
```
meal_planner/
├── app.py                      # point d'entrée Streamlit + navigation
├── src/
│   ├── access_securite.py      # connexion et déconnexion
│   ├── page_semaine.py         # écran du menu de la semaine
│   ├── page_apercu_mensuel.py  # page vide pour l'instant
│   ├── page_explorer.py        # page vide pour l'instant
│   ├── page_favoris.py         # page vide pour l'instant
│   └── generateur_semaine.py   # logique de génération du menu
├── notebooks/                  # nettoyage et exploration des données
└── data/                       # fichiers CSV (accounts.csv n'est pas versionné)
```

## Données
Les valeurs nutritionnelles viendront de la table Ciqual (ANSES, table française de composition des aliments). Pour la V1, chaque ligne du fichier de plats est un plat complet avec sa protéine, son féculent et son légume principaux, ainsi que son temps de préparation et son temps de cuisson.

## Choix de conception
- **Un plat complet par ligne en V1:** le générateur tire des plats cohérents au lieu de mélanger des ingrédients au hasard, ce qui évite des assiettes sans logique. Les échanges de composants (par exemple riz contre quinoa) sont prévus en V2.
- **Pensé pour la pause déjeuner:** seuls les plats dont la préparation dure au plus 15 minutes sont retenus (seuil réglable). Le temps de cuisson est séparé du temps de préparation: un plat peut cuire longtemps au four pendant qu'on travaille.
- **Quotas par semaine:** 2 plats de légumineuses (le volet végétarien), 1 plat de volaille et 2 plats libres, de types de protéine différents (poisson, viande rouge ou porc). Aucun plat n'est répété dans la semaine.
- **Menu modifiable:** les jours peuvent être échangés à la main après la génération.
- **Séparation logique / affichage:** le générateur ne contient aucun code Streamlit, ce qui permet de le tester dans un notebook.