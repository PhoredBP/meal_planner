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
- [x] Pages restantes du menu en version vide (aperçu mensuel, explorer, favoris)

### Phase 2: Générateur de menus
- [x] Fichier de plats de test (`dish_examples.csv`)
- [x] Générateur aléatoire
- [x] Compléter à environ 30 plats, avec assez de poisson, de volaille et de végétarien
- [x] Règle : plats rapides pour la pause déjeuner (filtre sur temps_prep_min, seuil réglable)
- [x] Menu modifiable : échanger deux jours manuellement après la génération
- [x] Règle des quotas : 2 légumineuses, 1 volaille, 2 plats libres de types différents (poisson, viande rouge, porc)
- [x] Séparer temps de préparation et temps de cuisson
- [x] Recommandation par saison : table `legumes_saison.csv` (un légume peut avoir plusieurs saisons à True, ce qui gère les transitions).   Un plat est de saison si tous ses légumes le sont à la saison du jour ; plats sans légume = toute l'année
- [ ] Creer un .csv avec des plats saisonals, comme raclette l'hiver, tataki thon l'ete...

### Phase 3: Plats, recettes et amélioration du menu
- [x] Séparer temps de préparation et temps de cuisson (`temps_prep_min`, `temps_cuisson_min`)
- [x] Remplacer les plats d'exemple par mes vrais plats et recettes
- [x] Varier les plats: plusieurs viandes, poissons et légumineuses (plat végétarien)
- [x] Tests automatiques du générateur (pytest): 2 vegetariens, 1 volaille, 1 mer et 1 viande rouge
- [x] Dans le generateur configurer les plats rapides sont les plats de prep <= 15min prep.
- [x] Sauvegarder les menus comme des copies figées (un menu par utilisateur et par semaine)
- [x] Sauvegarder le menu final, après les échanges de jours (bouton « Sauvegarder ce menu »)
- [ ] Bouton « Sauvegarder » à côté de « Générer un nouveau menu », une fois toutes les options de modification en place
- [ ] Autosauvagarde du menu generé par le graine
- [ ] `supprimer_menu(utilisateur, annee_iso, semaine)` et bouton de suppression dans l'historique
- [ ] Page d'historique des menus
- [ ] Plats à base + garnitures (ex. risotto) : table de garnitures, protéine modifiable par la personne
- [ ] Suggérer un accompagnement (salade composée) quand un plat n'a pas de légume (`legume_principal = aucun & legume_secondaire = aucun`), à partir d'une table `accompagnements.csv`
- [ ] Colonne `peut_cuire_en_autonomie` ou `preparer_a_l'avance` 
- [ ] Substituables: changer l'accompagnement d'un plat (riz, légumineuses...) ou les légumes
- [ ] Menu scrollable (à préciser)
- [ ] Rendre l'échange de jours plus moderne


### Phase 4: Sauvegarde et historique
- [ ] Sauvegarder les menus comme des copies figées (copier les éléments, ne pas seulement référencer)
- [ ] Sauvegarder le menu final, après les échanges de jours (aujourd'hui, les échanges sont perdus quand on régénère)
- [ ] Page d'historique des menus
- [ ] Favoris: recettes et menus sauvegardés
- [ ] Explorer: recettes filtrées par végétarien / viande / poisson

### Phase 5: Statistiques et nutrition
- [ ] Aperçu mensuel: statistiques simples (types de protéines, types de féculents, % de légumes)
- [ ] Table `ingredients`, environ 30 lignes, valeurs de la table Ciqual
- [ ] Table de liaison plats / ingrédients avec les grammes
- [ ] Charger les données dans SQLite
- [ ] Requête: calculer les calories et macros d'un plat
- [ ] Statistiques mensuelles sous forme d'agrégations SQL (dont la nutrition)

### Phase 6: Finitions
- [ ] Ciquals 2025 téléchargée
- [ ] Remplir l'accueil (Menu, Aperçu mensuel, Explorer... etc.)
- [ ] Profil utilisateur
- [ ] Mots de passe hachés (bcrypt), à faire avant tout déploiement
- [ ] Renommer les fichiers de données en français (`comptes.csv`, `exemples_plats.csv`)
- [ ] Captures d'écran dans le README
- [ ] Déployer l'app (Streamlit Community Cloud)
- [ ] Option de changer la composition du menu. (EX.: 1 viande rouge toutes les deux semaines, pas de poisson, min 3 plats vege...)
- [ ] Plats à base + garnitures (ex. risotto) : table de garnitures par saison et type de protéine, protéine modifiable par la personne

### Phase 7: +++
- [ ] Une fois les recettes ont des quantités et ingredients ajouter une option liste d'achats et l'ajoute automatique des ingredients qu'on aurait besoin pour le menu de la semaine
- [ ] Different themes selon saisson, possible de les retirer si ça peut bouger les pcs ou phones (ex.: neige qui tombe)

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