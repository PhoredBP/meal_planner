# Meal Planner

Une application Streamlit qui génère un menu de la semaine (du lundi au vendredi) à partir d'une liste de plats rapides à préparer, et qui suivra les statistiques nutritionnelles au fil du temps.

> **Statut:** projet en cours. Connexion, générateur de menu avec saisons, menu stable par semaine, modification du menu (échanges, salades, changement d'un élément), sauvegarde automatique, historique avec recherche, favoris et tests automatiques terminés. Prochaine étape: recettes et page Explorer, puis statistiques et nutrition.

## Fonctionnalités
- [x] Connexion et gestion de session
- [x] Navigation dans la barre latérale
- [x] Menu de la semaine avec quotas par type de protéine, filtre sur le temps de préparation et filtre de saison
- [x] Menu stable toute la semaine, qui change automatiquement à la semaine suivante
- [x] Échange de deux jours, ajout d'une salade et changement d'un élément (protéine, féculent, légumes) après la génération
- [x] Sauvegarde du menu par utilisateur et par semaine, avec le menu de base sauvegardé automatiquement
- [x] Historique des menus (année, mois, semaine), avec barre de recherche
- [x] Réutiliser un ancien menu pour la semaine actuelle
- [x] Menus favoris
- [x] Tests automatiques (pytest)
- [ ] Aperçu mensuel (statistiques)
- [ ] Explorer les recettes (végétarien / viande / poisson)
- [ ] Recettes favorites
- [ ] Profil utilisateur et paramètres

## Technologies
Python, pandas, NumPy, SQL (SQLite), scikit-learn, Streamlit, Jupyter, pytest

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
│   ├── page_semaine.py         # menu de la semaine et « Modifier le menu »
│   ├── page_historique.py      # recherche, historique, cœur, réutilisation d'un menu
│   ├── page_favoris.py         # menus favoris (liens vers l'historique)
│   ├── page_apercu_mensuel.py  # page vide pour l'instant
│   ├── page_explorer.py        # page vide pour l'instant
│   ├── affichage_menu.py       # affichage d'un menu (semaine et historique)
│   ├── generateur_semaine.py   # logique de génération du menu
│   ├── saisons.py              # saison du jour et filtre de saison
│   ├── salades.py              # choix et ajout des salades
│   ├── sauvegarde_menus.py     # sauvegarde et chargement des menus
│   ├── historique.py           # rangement des semaines par année et par mois
│   ├── favoris.py              # menus favoris
│   ├── recherche.py            # « dernière fois que j'ai mangé... »
│   ├── produits.py             # catégories et produits proposés
│   └── modification_menu.py    # changer un élément d'un jour
├── tests/                      # tests pytest (un fichier par module de src/)
├── notebooks/                  # nettoyage et exploration des données
└── data/                       # CSV (plats, salades, produits, saisons)
```
Fichiers de `data/` non versionnés: `accounts.csv`, `menus_sauvegardes.csv` et `menus_favoris.csv`.

## Données
Les valeurs nutritionnelles viendront de la table Ciqual (ANSES, table française de composition des aliments). Pour la V1, chaque ligne du fichier de plats est un plat complet avec sa protéine, son féculent et son légume principaux, ainsi que son temps de préparation et son temps de cuisson. `produits.csv` range les protéines, féculents, légumes et fruits par catégorie, pour pouvoir en changer dans un menu.

## Choix de conception
- **Un plat complet par ligne en V1:** le générateur tire des plats cohérents au lieu de mélanger des ingrédients au hasard, ce qui évite des assiettes sans logique. On peut ensuite changer un élément (par exemple le féculent) depuis le menu.
- **Pensé pour la pause déjeuner:** seuls les plats dont la préparation dure au plus 15 minutes sont retenus (seuil réglable). Le temps de cuisson est séparé du temps de préparation: un plat peut cuire longtemps au four pendant qu'on travaille.
- **Quotas par semaine:** 2 plats végétariens (légumineuse, oeuf ou fromage), 1 plat de volaille, 1 plat de la mer (poisson ou crustacé) et 1 viande rouge (le porc est classé en viande rouge). Aucun plat n'est répété dans la semaine.
- **Séparation logique / affichage:** la logique (générateur, favoris, recherche, modification) ne contient aucun code Streamlit, ce qui permet de la tester avec pytest.
- **Données sobres:** `plats.csv` ne contient que les colonnes utiles au générateur, aux filtres et aux statistiques. Les détails de recette (ingrédients en grammes, étapes) iront dans des tables séparées, liées par l'identifiant du plat.
- **Une ligne = une version du plat:** les variantes (par exemple un bourguignon aux champignons ou aux carottes) sont des lignes distinctes.
- **Recommandation par saison:** la saison est déduite de la date. Un plat est proposé si tous ses légumes sont de saison, d'après des tables de légumes et de fruits par saison (`legumes_saison.csv`, `fruits_saison.csv`).
- **Menu stable par semaine:** le tirage utilise une graine liée à la semaine ISO, donc le menu ne change pas à chaque rafraîchissement, et change tout seul la semaine suivante.
- **Menu de base sauvegardé automatiquement:** à la première ouverture de la semaine, le menu tiré avec la graine est sauvegardé et apparaît dans l'historique. « Sauvegarder ce menu » l'écrase ensuite. Les modifications restent un brouillon jusque-là.
- **Copies figées, historique en lecture seule:** un menu sauvegardé garde toutes les colonnes du plat, donc modifier la liste des plats ne change pas les anciens menus. Seul le menu de la semaine actuelle se modifie. Réutiliser un ancien menu en fait une copie, avec confirmation.
- **Favoris = liens:** un favori pointe vers une semaine de l'historique, sans copie du menu.
- **Produits par catégorie plutôt que texte libre:** changer un élément se fait en choisissant une catégorie puis un produit, pour qu'une faute de frappe ne fausse pas les statistiques. L'élément d'origine est conservé et le remplacement est stocké à côté (colonnes `*_choisi`).
- **Tests automatiques:** quotas, absence de doublons, filtre de saison, graine, sauvegarde, favoris, recherche, produits, modification d'un élément et connexion sont vérifiés par pytest.