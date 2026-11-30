# Objectifs

Document de suivi: ce que je veux construire et dans quel ordre.
(Pour ce que j'ai réellement fait chaque jour, voir `log.md`.)

## Vision
Une app qui génère un menu de la semaine en combinant des plats, et qui affiche des statistiques sur ce que je mange au fil du temps.

## Périmètre de la version 1
1. **Menu de la semaine:** menu généré pour la semaine en cours (lundi au vendredi)
2. **Aperçu mensuel:** statistiques (types de protéines, % de légumes, types de féculents) et historique des menus
3. **Explorer:** liste des recettes filtrées par végétarien / viande / poisson
4. **Favoris:** recettes et menus sauvegardés
5. **Utilisateur / paramètres:** profil (sexe, âge, origine), à construire plus tard
6. **Déconnexion**

## Feuille de route
### Phase 1: Squelette de l'app
- [x] Connexion avec état de session
- [x] Barre latérale avec message de bienvenue et déconnexion
- [x] Menu de navigation (Accueil, Menu de la semaine)
- [x] Dépôt GitHub, `.gitignore`, `requirements.txt`
- [x] Fichiers README, objectifs et journal
- [x] Numéro de semaine dans le titre du menu
- [x] Code découpé en fichiers (connexion, page, générateur)
- [ ] Pages restantes du menu en version vide (aperçu mensuel, explorer, favoris)

### Phase 2: Générateur de menus
- [x] Fichier de plats de test (`dish_examples.csv`)
- [x] Générateur aléatoire avec règles simples
- [ ] Compléter à environ 30 plats, avec assez de poisson, de volaille et de végétarien
- [ ] Tester et ajuster les règles (notebook de test)
- [ ] Ajouter d'autres règles (cuisine, temps de préparation, viande rouge)

### Phase 3: Données nutritionnelles
- [x] Notebook `01_ingredients` créé, tableau provisoire chargé
- [ ] Table `ingredients`, environ 30 lignes, valeurs de la table Ciqual
- [ ] Table de liaison plats / ingrédients avec les grammes
- [ ] Charger les données dans SQLite
- [ ] Requête: calculer les calories et macros d'un plat

### Phase 4: Historique et statistiques
- [ ] Sauvegarder les menus générés comme des copies figées (copier les éléments, ne pas seulement référencer)
- [ ] Statistiques mensuelles sous forme d'agrégations SQL
- [ ] Page d'historique des menus

### Phase 5: Finitions
- [ ] Explorer et Favoris
- [ ] Profil utilisateur
- [ ] Mots de passe hachés (bcrypt)
- [ ] Captures d'écran dans le README
- [ ] Renommer les fichiers de données en français (`comptes.csv`, `exemples_plats.csv`)

## Décisions
- Code, colonnes, notes et documentation en français, identifiants sans accents.
- V1: un plat complet par ligne, tirage au hasard sous contraintes. Les échanges de composants viennent en V2 (colonne `substituable`).

## Questions ouvertes
- Garder des recettes complètes comme modèles, avec les composants en dessous pour les stats et les échanges?
- Quand ajouter les sauces comme quatrième rôle?
- Utilisateurs dans un CSV ou dans la base de données?
- Inclure le week-end dans le menu?

## Idées pour plus tard
- Couche de similarité par ML pour les accords (scikit-learn), comparée aux règles
- Enrichir les données avec une API (TheMealDB, Spoonacular)
- Liste de courses de la semaine
- Refaire un ancien menu depuis l'historique
- Évaluer les suggestions en demandant à des amis de les noter