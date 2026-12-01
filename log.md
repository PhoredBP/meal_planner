# Journal de bord

Notes brutes, entrée la plus récente en bas. Chaque entrée: ce que j'ai fait, ce que j'ai décidé et pourquoi, la suite.

## 2026-11-29

**Fait**
- Connexion dans Streamlit: comptes dans un CSV, `st.session_state`, déconnexion, menu latéral avec `streamlit_option_menu`.
- Bug corrigé: faute de frappe dans la clé de session (`"logged in"` au lieu de `"logged_in"`), qui réinitialisait la connexion à chaque rerun.
- Problème de données périmées corrigé: `@st.cache_data` gardait l'ancien CSV en mémoire, cache vidé.
- Nouveau dépôt GitHub (`meal_planner`), `.gitignore` (`venv*/`, `data/accounts.csv`), `requirements.txt`.
- Rédaction du README, de `goals.md` et de ce journal.

**Décisions**
- Notebooks (`.ipynb`) pour explorer et nettoyer les données, `.py` pour tout ce que l'app exécute.
- Mots de passe en clair pour l'instant, à remplacer par des mots de passe hachés avant de montrer le projet.

## 2026-11-30

**Fait**
- Dossier `notebooks/` déplacé hors de `data/`, à la racine du projet.
- Installation de `ipykernel`, `xlrd` et `openpyxl`, `requirements.txt` mis à jour avec `pip freeze`.
- Création du fichier de plats de test (`dish_examples.csv`), un plat complet par ligne.
- App découpée en fichiers: `app.py` (point d'entrée), `src/access_securite.py` (connexion), `src/page_semaine.py` (écran) et `src/generateur_semaine.py` (logique).
- Premier générateur de menu aléatoire, du lundi au vendredi, avec des règles (pas deux fois la même protéine de suite, au moins deux poissons, au moins un plat végétarien).
- Règle de mot de passe: aucun espace autorisé.
- Bugs corrigés pendant le renommage: clé de session qui ne correspondait pas, `==` au lieu de `=` à la déconnexion, noms de colonnes et de fonctions incohérents entre les fichiers.

**Décisions**
- Convention de langue: code, colonnes, notes et documentation en français, identifiants sans accents. Les noms de bibliothèques restent en anglais.
- V1: premier générateur de menu aléatoire, du lundi au vendredi: 5 plats différents tirés complètement au hasard.. Les échanges de composants (riz contre quinoa) viennent en V2, grâce à la colonne `substituable`.
- Pas de sauvegarde des menus pour l'instant, le menu vit dans `st.session_state` le temps de la session.
- Les chemins dans les notebooks utilisent `../data/`, ceux de l'app utilisent `data/` car Streamlit s'exécute depuis la racine.

**Suite**
- Compléter `dish_examples.csv` jusqu'à environ 30 plats, avec assez de plats de poisson pour la règle.
- Tester le générateur une vingtaine de fois dans `notebooks/02_generateur_menu.ipynb` et ajuster les règles.
- Ajouter les pages vides (aperçu mensuel, explorer, favoris).

## 2026-12-01

**Fait**
- Téléchargé la table Ciqual des valeurs nutritionnelles 2025 (`data/raw/`, non versionnée), pas encore utilisée.
- Renommé `semaine_generateur.py` en `generateur_semaine.py`.
- Complété `dish_examples.csv` à 30 plats: 6 poissons, 7 volailles, 4 viandes rouges, 3 porcs, 3 œufs, 7 légumineuses. Vérifié avec `value_counts()` dans un notebook.
- Ajouté les pages vides (Aperçu mensuel, Explorer, Favoris) et branchées dans `app.py`.
- Séparé le temps de préparation et le temps de cuisson: nouvelle colonne `temps_cuisson_min`, `temps_prep_min` ne contient plus que la préparation.
- Ajouté le filtre `temps_prep_max=15` dans `generer_semaine`: aucun plat de plus de 15 min de préparation (28 plats sur 30 passent, seuls le bourguignon et les falafels sont exclus).
- Ajouté l'échange de deux jours (deux `selectbox` et un bouton) dans `page_semaine.py`, et corrigé l'affichage de la valeur `aucun` (carbonara).
- Testé le tirage aléatoire sur 1000 menus: 289 menus sans poisson (29 %), ce qui correspond au hasard attendu (environ 27 %).
- Remplacé le tirage aléatoire par des quotas: 2 légumineuses, 1 volaille, 2 plats libres de types différents. Vérifié sur 1000 menus: 2000 légumineuses, 1000 volailles, 0 menu avec deux plats libres du même type.
- Mis à jour le README et `goals.md` (nouvel ordre des phases 3 à 6).

**Décisions**
- Le but de départ est de cuisiner pendant la pause déjeuner, donc la règle de temps porte sur la **préparation** seulement. Un plat peut cuire longtemps (bourguignon, four) pendant qu'on travaille.
- Les 2 plats « végétariens » sont des plats de **légumineuses**, pas d'œufs: sinon on pouvait tomber sur deux omelettes, ce qui est moins intéressant pour la santé.
- Pour les plats libres, on tire d'abord le **type** de protéine puis le plat, afin que les deux types soient différents. Effet: chaque type a environ un tiers de chances, même si le porc a moins de plats que le poisson.
- Les légumineuses en accompagnement d'une viande sont reportées en V2, avec `substituable`.
- Ordre de travail: vraies recettes, puis amélioration et sauvegarde du menu, puis statistiques et nutrition.

**Limites connues**
- Les échanges de jours sont perdus quand on clique sur « Générer un nouveau menu ».
- Les 2 plats libres peuvent ne contenir aucun poisson (environ 1 menu sur 3).
- `nb_jours` n'est plus utilisé dans `generer_semaine` (les quotas supposent 5 jours), il reste pour ne pas casser `page_semaine.py`.

**Suite**
- Remplacer les plats d'exemple par mes vrais plats et recettes (avec leurs temps de préparation et de cuisson).
- Ajouter `peut_cuire_en_autonomie` et des modes par jour (rapide / préparé à l'avance).
- Menu scrollable, accompagnements échangeables, sauvegarde des menus.