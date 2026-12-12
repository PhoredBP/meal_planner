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

## 2026-12-08

**Fait**
- `data/salades.csv` (3 salades d'exemple : 2 produits de saison + 3 garnitures). « chou rouge » ajouté à `legumes_saison.csv`.
- `src/salades.py` : `charger_salades`, `salades_de_saison`, `ajouter_salade_au_jour`, `retirer_salade_au_jour`, et `ajouter_salades` (règle automatique, gardée mais plus utilisée).
- `filtrer_de_saison` accepte un paramètre `colonnes` (valeur par défaut inchangée pour les plats).
- Page « Menu de la semaine » : section « Modifier le menu » en bas (Générer un nouveau menu, Échanger deux jours, Ajouter une salade), puis « Sauvegarder ce menu » à la fin.
- Notebook `02_test_generateur.ipynb` : test de la règle automatique des salades sur 1000 menus d'hiver. Nombre de salades par menu : 0 (87), 1 (292), 2 (397), 3 (200), 4 (24). Moyenne d'environ 1,8 : raison de plus pour garder les salades manuelles.
- `lister_menus()` dans `src/sauvegarde_menus.py`.
- Nouvelle page « Historique » : année, puis mois, puis semaine cliquable qui ouvre le menu sauvegardé. Nouveaux fichiers `src/historique.py` (logique), `src/page_historique.py` et `src/affichage_menu.py` (affichage du menu partagé avec la page de la semaine).
- Nouveaux tests : `test_salades.py` et `test_historique.py`. Tous les tests passent.

**Décisions**
- Salade 100 % manuelle : la règle automatique ne sait pas qu'une carbonara appelle une salade et qu'un curry ou des nouilles se mangent autrement. Si certains plats doivent toujours en avoir une, ce sera une colonne `salade_auto` dans `plats.csv`.
- Salade : nom affiché + 2 produits qui décident la saison + 3 garnitures libres. Les sauces et les détails vont dans les recettes.
- Fichier nommé `salades.csv` pour permettre `soupes.csv` ou `entrees.csv` ensuite.
- Après chaque modification du menu : `st.session_state` puis `st.rerun()`.
- L'historique est une page à part : l'Aperçu mensuel garde les statistiques. Une semaine ISO est rangée dans le mois de son jeudi.

**Limites connues**
- Un menu sauvegardé avant les salades n'a pas la colonne `salade` (gérée à l'affichage).
- `ajouter_salades` (automatique) n'est plus utilisée dans la page.
- Un échange ou une salade non sauvegardés sont perdus au F5. Pas de suppression de menu dans l'app.

## 2026-12-11

**Fait**
- Sauvegarde automatique du menu de base : à la première ouverture de la semaine, si aucun menu n'est sauvegardé, le menu tiré avec la graine est sauvegardé tout de suite et apparaît dans l'historique. « Sauvegarder ce menu » l'écrase ensuite. Ordre de chargement : mémoire, menu sauvegardé, graine.
- Favoris : `src/favoris.py` (`charger_favoris`, `est_favori`, `ajouter_favori`, `retirer_favori`, `lister_favoris`) et `data/menus_favoris.csv` (colonnes `utilisateur`, `annee_iso`, `semaine`, `date_ajout`, ligne ajoutée au `.gitignore`). Cœur cliquable à côté du titre de la semaine dans l'historique, cœur rouge sur le bouton de la semaine, page Favoris (menus du plus récent au plus ancien, avec les dates et « Ajouté le »). Un clic sur un favori ouvre la semaine dans l'historique.
- « Utiliser ce menu pour la semaine actuelle » dans l'historique, avec confirmation (Confirmer / Annuler) : le menu est copié, sauvegardé et remplace celui de la semaine. Bouton masqué pour la semaine actuelle, avertissement si cette semaine est en favori.
- Barre de recherche dans l'historique (`src/recherche.py`) : « dernière fois il y a N semaines », résultat le plus récent visible, les autres dans un volet, semaines futures ignorées, recherche sans accents ni majuscules.
- `data/produits.csv` (`element`, `categorie`, `produit`) et `src/produits.py` : féculents, protéines, légumes et fruits rangés par catégorie. Les noms de légumes et de fruits sont ceux de `legumes_saison.csv` et `fruits_saison.csv`.
- « Changer un élément » dans « Modifier le menu » (`src/modification_menu.py`) : protéine, féculent, légume principal et légume secondaire, par jour, avec choix de la catégorie puis du produit. L'original est conservé, le remplacement va dans une colonne `*_choisi`. « Revenir à l'original » agit sur un élément d'un jour. L'affichage montre maintenant aussi le légume secondaire.
- Connexion corrigée : comparaison exacte du nom (« admin » et « admin␣ » étaient deux utilisateurs), et le nom gardé en session est celui du fichier des comptes.
- Bugs corrigés : `semaine_du_menu` n'était plus mémorisée, donc chaque clic rechargeait le menu sauvegardé et effaçait le brouillon (échange, salade et changement d'élément touchés) ; `groupes` utilisé avant sa création ; colonne vide relue comme nombre, convertie en texte avant d'y écrire ; confirmation qui restait affichée après « Confirmer » (popover remplacé).
- 86 tests au vert : favoris, recherche, produits, modification d'un élément et connexion.

**Décisions**
- Les menus de l'historique et des favoris ne se modifient pas. Seul le menu de la semaine actuelle est modifiable. Réutiliser un menu en fait une copie.
- Un favori est un lien vers la semaine dans l'historique, sans copie : si la semaine est écrasée, le cœur désigne le nouveau menu (la confirmation le dit). Une copie figée reste possible plus tard.
- Produits choisis dans des listes par catégorie plutôt qu'en texte libre : une faute de frappe fausserait les statistiques et le lien futur avec Ciqual. Un produit manquant s'ajoute dans `produits.csv`.
- Le remplacement ne touche pas la colonne d'origine : l'affichage, la recherche et les statistiques lisent la valeur « mangée » (`element_du_jour`). Le nom du plat ne change pas.
- Confirmation seulement pour les actions qui détruisent quelque chose (réutiliser un menu), pas pour sauvegarder.
- « Revenir à l'original » reste dans le volet « Changer un élément ».
- Planifier des semaines à venir : même règle (un menu existant est chargé, sinon graine), saison de la semaine planifiée, section « À venir » dans l'historique.

**Limites connues**
- La recherche lit encore le nom du plat d'origine : « thon » trouve une salade au thon dont le thon a été remplacé par du poulet.
- `type_proteine` et `est_vegetarien` ne suivent pas une protéine remplacée : chercher « poisson » ou « vegetarien » utilise le plat d'origine.
- « Changer un élément » propose tous les éléments pour tous les plats, même une raclette où l'on ne change presque rien.
- Après « Sauvegarder ce menu », le menu de base est écrasé et ne se retrouve plus.
- Une semaine où l'application n'est pas ouverte n'a pas de menu. Remplacer le menu d'une semaine en favori fait perdre l'ancienne version.
- Les données contiennent des essais : semaine 49 générée pour les tests, semaine 50 avec les plats de la 49, et des menus et favoris restés sous l'utilisateur « admin␣ » (avec une espace).

**Suite**
- Colonne `elements_modifiables` dans `plats.csv` (une raclette ne propose rien à changer).
- Faire suivre `type_proteine` et `est_vegetarien` à la protéine remplacée, grâce à la catégorie de `produits.csv`.
- « Annuler mes modifications » (avec confirmation) et « Revenir au menu de base » (régénéré avec la graine).
- Planifier les semaines à venir.
- Statistiques dans l'Aperçu mensuel avec les éléments réellement mangés.
- `supprimer_menu`, recettes favorites, salades d'été, `salade_auto`, valeurs réelles de Paprika dans `plats.csv`.