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

## 2026-12-03

**Fait**
- Préparation d'un fichier de 8 vrais plats au format de `dish_examples.csv`, avec de nouvelles colonnes : `legume_secondaire`, quatre booléens de saison (`printemps`, `ete`, `automne`, `hiver`) et `est_vegetarien` en dernier.
- Ids des vrais plats à partir de 1.
- Colonne `sauce` retirée de `plats.csv` : elle ira dans la table des ingrédients.
- Grace au changement des viande_rouge on aurait toujous 1 viande rouge et 1 poisson par semaine.

**Décisions**
- Le porc est classé en `viande_rouge`. Les deux plats libres de la semaine sont donc toujours 1 poisson + 1 viande rouge. Les stats se font par `type_proteine`, et `proteine_principale` garde le détail.
- Une colonne dans `plats.csv` doit servir au générateur, aux filtres ou aux stats. Le reste va dans les tables de recette.
- Saison : quatre colonnes booléennes. Une ligne = une version du plat (par exemple, bourguignon aux champignons et bourguignon aux carottes seraient deux lignes).
- Mode "rapide" : calculé par le générateur (`temps_prep_min <= 15`), sans colonne. Mode "préparé à l'avance" : choix de la personne pour un jour donné, donc dans l'app. Une colonne booléenne sur le plat ne sera ajoutée que le jour où ce mode sera codé.
- Accompagnement : une salade est ajoutée automatiquement si `legume_principal` et `legume_secondaire` valent `aucun`, plus une case facultative par jour. Il est stocké dans le DataFrame du menu, pour suivre le plat lors des échanges de jours.
- Les recettes (ingrédients en grammes par portion, étapes) iront dans des tables séparées liées par `id`. Les sources seront décidées plus tard.

**Limites connues**
- Le générateur n'a pas encore été adapté : il tire encore parmi `poisson`, `viande_rouge` et `porc`. Dans les exemples, `porc` doit devenir `viande_rouge`, sinon ces plats ne sortent jamais.
- Les exemples n'ont pas les colonnes de saison.
- La shakshuka (`oeuf`) ne sort pas dans les menus, car les quotas n'ont pas de type `oeuf`.
- Les échanges de jours sont perdus quand on régénère le menu.

## 2026-12-04

**Decisions**
- Abandon de dish_examples.csv et creacion plats.csv des 20 plats qu'on mange habituellement.
- Creneau mer pour incluire des crustaces avec les poissons et vegetariens pour inclure legumineuses, oeufs et fromages.
- Type_repas vaut maintenant plat_composee / plat_unique et elimination de la colonne sustituable a cause d'etre redundante.
- Un seul `plats.csv`, filtré par `type_proteine`, plutôt qu'un fichier par type. Le passage à SQLite remplacera le CSV, pas l'inverse.
- `crustace` est une valeur de `type_proteine`, et le poulpe est classé en `poisson`. Le créneau « mer » accepte les deux.
- Créneau végétarien en version simple : un menu peut n'avoir aucune légumineuse (par exemple shakshuka + cake). Une règle plus stricte reste possible.

## 2026-12-06

**Fait**
- Nouveau fichier `src/saisons.py` : `saison_du_jour()`, `charger_saisons()`, `filtrer_de_saison()`. `generer_semaine()` accepte un paramètre `saison`.
- Tables `data/legumes_saison.csv` et `data/fruits_saison.csv` (source : balicco.fr).
- La page du menu affiche la saison (icône + nom) et la date.
- Test des 1000 menus validé pour le créneau « mer ».

**Décisions**
- Une colonne de `plats.csv` doit servir au générateur, aux filtres ou aux stats. La sauce va dans les ingrédients. `substituable` est redondante avec `type_repas` (`plat_composee` = substituable) et est retirée.
- Saison : tables de légumes et de fruits à la place de quatre booléens par plat. Une saison vaut `True` si le produit est disponible au moins un mois de cette saison, ce qui gère les transitions.
- Saison du jour à dates fixes : printemps le 21/03, été le 21/06, automne le 22/09, hiver le 21/12. Un plat est de saison si tous ses légumes (principal et secondaire) le sont. Un plat sans légume (`aucun`) est de saison toute l'année.
- Une ligne = une version du plat (par exemple « Risotto aux gambas » sera une ligne à part).
- Mode « rapide » calculé par le générateur (`temps_prep_min <= 15`). Le mode « préparé à l'avance » sera un choix par jour dans l'app, avec une colonne seulement quand il sera codé.
- Recettes : tables `plats_ingredients.csv` (grammes par portion) et `plats_etapes.csv`, liées par `id`. Les sources et le droit d'auteur seront décidés plus tard.
- Accompagnement : salade automatique si le plat n'a aucun légume, case facultative sinon, stockée dans le DataFrame du menu pour suivre le plat lors des échanges.

**Limites connues**
- Un plat sans légume saisonnier est recommandé toute l'année (une tartiflette d'été, par exemple).
- Valeurs de la source à revoir : champignon (toute l'année), tomate (printemps), avocat (printemps et automne), citron (à passer toute l'année).
- Le risotto (25 min de préparation) ne sort jamais.
- Les échanges de jours sont perdus quand on régénère le menu. `nb_jours` est inutilisé.

**Suite**
- Tests `pytest` du générateur (quotas, doublons, filtre de saison) et mise à jour des tests du notebook.
- Plus de plats, surtout d'été et avec des crustacés, pour que chaque saison ait des choix.
- Accompagnements automatiques et facultatifs.
- Sauvegarde des menus (Phase 4), recettes et page Explorer.
- Accompagnements (automatiques et facultatifs) et échange des accompagnements.

## 2026-12-07

**Fait**
- Tests `pytest` (dossier `tests/`, lancés avec `python -m pytest`) : `test_saisons.py`, `test_generateur.py` et `test_sauvegarde_menus.py`, 42 tests au vert. `pytest==9.2.0` ajouté à `requirements.txt`.
- Corrections dans `page_semaine.py` : les recettes sont chargées dans la fonction, la saison est passée au générateur, l'échange de jours sauvegarde le menu échangé au lieu de tirer un nouveau menu.
- Menu stable par semaine : `generer_semaine()` accepte une `graine` (générateur `np.random.default_rng`), et la page utilise `annee_iso * 100 + semaine`. Le menu change donc tout seul à chaque semaine ISO. Le bouton « Générer un nouveau menu » reste un tirage libre.
- Nouveau fichier `src/sauvegarde_menus.py` (`charger_menu`, `sauvegarder_menu`) et bouton « Sauvegarder ce menu ». Les menus sont écrits dans `data/menus_sauvegardes.csv` (ligne ajoutée au `.gitignore`).
- La déconnexion vide aussi le menu en mémoire, pour qu'une autre personne ne voie pas le menu de la précédente.
- Bugs corrigés : `random_state=rng` oublié sur quatre `.sample()` (le test de graine l'a détecté), fautes de frappe (`reset_ex`, `sauvagarde_menus.py`).

**Décisions**
- Un menu sauvegardé par (utilisateur, année ISO, semaine) : la nouvelle sauvegarde écrase l'ancienne.
- Copie figée : toutes les colonnes du plat sont enregistrées, pas seulement l'`id`. Modifier `plats.csv` ne change pas les anciens menus.
- Le menu affiché est un brouillon tant qu'on n'a pas cliqué sur « Sauvegarder ce menu ». Au chargement : menu sauvegardé s'il existe, sinon tirage avec la graine de la semaine.
- Les tests de sauvegarde utilisent un fichier temporaire (`tmp_path`) pour ne jamais toucher aux vraies données.
- Après une modification dans `src/`, relancer `streamlit run app.py` si le comportement ne change pas (Streamlit garde les anciens modules en mémoire).

**Limites connues**
- Si `plats.csv` change en cours de semaine, le menu tiré avec la graine peut changer.
- Un échange de jours non sauvegardé est perdu au F5.
- Pas de suppression de menu dans l'app : à la main dans le CSV, 5 lignes par menu.
- Une seule sauvegarde par semaine : pas d'historique des essais.
- Le notebook `02_test_generateur.ipynb` est maintenant en partie redondant avec les tests.

**Suite**
- Accompagnement salade (automatique si les deux légumes valent `aucun`, case facultative sinon).
- Autres options de modification du menu (changer un plat, un élément), puis placement définitif du bouton « Sauvegarder ».
- `supprimer_menu()` et page d'historique.
- Mettre à jour le notebook et la docstring de `generer_semaine()`.