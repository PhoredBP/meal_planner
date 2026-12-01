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
- Téléchargé la table Ciqual des valeurs nutritionels 2025.