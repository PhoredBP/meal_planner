# Meal Planner

Une application Streamlit qui génère un menu de la semaine (du lundi au vendredi) à partir d'une liste de plats, et qui suivra les statistiques nutritionnelles au fil du temps.

> **Statut:** projet en cours. Connexion, navigation et générateur de menu aléatoire terminés, données nutritionnelles en cours.

## Fonctionnalités
- [x] Connexion et gestion de session
- [x] Navigation dans la barre latérale
- [x] Menu de la semaine aléatoire, avec règles de variété (V1, sans sauvegarde)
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
│   └── semaine_generateur.py   # logique de génération du menu
├── notebooks/                  # nettoyage et exploration des données
└── data/                       # fichiers CSV (accounts.csv n'est pas versionné)
```

## Données
Les valeurs nutritionnelles viendront de la table Ciqual (ANSES, table française de composition des aliments). Pour la V1, chaque ligne du fichier de plats est un plat complet avec sa protéine, son féculent et son légume principaux.

## Choix de conception
- **Un plat complet par ligne en V1:** le générateur tire des plats cohérents au lieu de mélanger des ingrédients au hasard, ce qui évite des assiettes sans logique. Les échanges de composants (par exemple riz contre quinoa) sont prévus en V2.
- **Règles de variété:** pas deux fois la même protéine de suite, au moins deux plats de poisson et un plat végétarien par semaine.
- **Séparation logique / affichage:** le générateur ne contient aucun code Streamlit, ce qui permet de le tester dans un notebook.