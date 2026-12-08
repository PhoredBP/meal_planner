# Meal Planner

Une application Streamlit qui génère un menu de la semaine (du lundi au vendredi) à partir d'une liste de plats rapides à préparer, et qui suivra les statistiques nutritionnelles au fil du temps.

> **Statut:** projet en cours. Connexion, navigation, générateur de menu avec saisons, échange de jours, menu stable par semaine, sauvegarde des menus et tests automatiques terminés. Prochaine étape: accompagnements, options de modification du menu, puis historique.

## Fonctionnalités
- [x] Connexion et gestion de session
- [x] Navigation dans la barre latérale
- [x] Menu de la semaine avec quotas par type de protéine, filtre sur le temps de préparation et filtre de saison
- [x] Menu stable toute la semaine, qui change automatiquement à la semaine suivante
- [x] Échange manuel de deux jours après la génération
- [x] Sauvegarde du menu par utilisateur et par semaine
- [x] Tests automatiques (pytest)
- [ ] Aperçu mensuel (statistiques et historique des menus)
- [ ] Explorer les recettes (végétarien / viande / poisson)
- [ ] Favoris
- [ ] Profil utilisateur et paramètres

## Technologies
Python, pandas, NumPy, SQL (SQLite), scikit-learn, Streamlit, Jupyter, pytest,

## Lancer en local
```bash
git clone https://github.com/PhoredBP/meal_planner
cd meal_planner
python -m venv venv_meal_planner
venv_meal_planner\Scripts\activate        # Windows
pip install -r requirements.txt
python -m pytest                          # lancer les tests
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
│   ├── generateur_semaine.py   # logique de génération du menu
│   ├── saisons.py              # saison du jour et filtre de saison
│   ├── salades.py              # 
│   └── sauvegarde_menus.py     # sauvegarde et chargement des menus
├── tests/                      # tests pytest (générateur, saisons, sauvegarde, salades)
├── notebooks/                  # nettoyage et exploration des données
└── data/                       # CSV (accounts.csv et menus_sauvegardes.csv ne sont pas versionnés)
```

## Données
Les valeurs nutritionnelles viendront de la table Ciqual (ANSES, table française de composition des aliments). Pour la V1, chaque ligne du fichier de plats est un plat complet avec sa protéine, son féculent et son légume principaux, ainsi que son temps de préparation et son temps de cuisson.

## Choix de conception
- **Un plat complet par ligne en V1:** le générateur tire des plats cohérents au lieu de mélanger des ingrédients au hasard, ce qui évite des assiettes sans logique. Les échanges de composants (par exemple riz contre quinoa) sont prévus en V2.
- **Pensé pour la pause déjeuner:** seuls les plats dont la préparation dure au plus 15 minutes sont retenus (seuil réglable). Le temps de cuisson est séparé du temps de préparation: un plat peut cuire longtemps au four pendant qu'on travaille.
- **Quotas par semaine:** 2 plats végétariens (légumineuse, oeuf ou fromage), 1 plat de volaille, 1 plat de la mer (poisson ou crustacé) et 1 viande rouge (le porc est classé en viande rouge). Aucun plat n'est répété dans la semaine.
- **Séparation logique / affichage:** le générateur ne contient aucun code Streamlit, ce qui permet de le tester dans un notebook.
- **Données sobres:** `plats.csv` ne contient que les colonnes utiles au générateur, aux filtres et aux statistiques. Les détails de recette (ingrédients en grammes, étapes) iront dans des tables séparées, liées par l'identifiant du plat.
- **Recommandation par saison:** la saison est déduite de la date. Un plat est proposé si tous ses légumes sont de saison, d'après des tables de légumes et de fruits par saison.
- **Une ligne = une version du plat:** les variantes (par exemple un bourguignon aux champignons ou aux carottes) sont des lignes distinctes.
- **Recommandation par saison:** la saison est déduite de la date. Un plat est proposé si tous ses légumes sont de saison, d'après des tables de légumes et de fruits par saison (`legumes_saison.csv`, `fruits_saison.csv`).
- **Menu modifiable et sauvegardé:** les jours peuvent être échangés, et le menu final est enregistré comme une copie figée : modifier la liste des plats ne change pas les anciens menus. Un menu par utilisateur et par semaine.
- **Menu stable par semaine:** le tirage utilise une graine liée à la semaine ISO, donc le menu ne change pas à chaque rafraîchissement, et change tout seul la semaine suivante.
- **Tests automatiques:** quotas, absence de doublons, filtre de saison, reproductibilité de la graine et sauvegarde sont vérifiés par pytest.