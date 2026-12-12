# Objectifs

Document de suivi: ce que je veux construire et dans quel ordre.
(Pour ce que j'ai réellement fait chaque jour, voir `log.md`.)

## Vision
Une app qui génère un menu de la semaine en combinant des plats, et qui affiche des statistiques sur ce que je mange au fil du temps.

## Périmètre de la version 1
1. **Menu de la semaine:** menu généré pour la semaine en cours (lundi au vendredi), modifiable (échanges, salades, changement d'un élément)
2. **Historique:** menus sauvegardés par année, mois et semaine, avec recherche
3. **Aperçu mensuel:** statistiques (types de protéines, % de légumes, types de féculents)
4. **Explorer:** liste des recettes filtrées par végétarien / viande / poisson
5. **Favoris:** menus et recettes favoris
6. **Utilisateur / paramètres:** profil (sexe, âge, origine), à construire plus tard
7. **Déconnexion**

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
- [x] Recommandation par saison : table `legumes_saison.csv` (un légume peut avoir plusieurs saisons à True, ce qui gère les transitions). Un plat est de saison si tous ses légumes le sont à la saison du jour ; plats sans légume = toute l'année
- [ ] Créer un .csv avec des plats saisonniers, comme la raclette l'hiver, le tataki de thon l'été...

### Phase 3: Plats, recettes et amélioration du menu
- [x] Séparer temps de préparation et temps de cuisson (`temps_prep_min`, `temps_cuisson_min`)
- [x] Remplacer les plats d'exemple par mes vrais plats et recettes
- [x] Varier les plats: plusieurs viandes, poissons et légumineuses (plat végétarien)
- [x] Tests automatiques du générateur (pytest): 2 végétariens, 1 volaille, 1 mer et 1 viande rouge
- [x] Dans le générateur, configurer les plats rapides: plats de préparation <= 15 min
- [x] Sauvegarder les menus comme des copies figées (un menu par utilisateur et par semaine)
- [x] Sauvegarder le menu final, après les échanges de jours (bouton « Sauvegarder ce menu »)
- [x] Bouton « Sauvegarder » à la fin des options de modification
- [x] Sauvegarde automatique du menu de base tiré avec la graine
- [x] Page d'historique des menus
- [x] Option pour ajouter une salade composée à un jour
- [x] Table `produits.csv` (féculents, protéines, légumes, fruits par catégorie)
- [x] « Changer un élément » d'un jour (protéine, féculent, légumes) en choisissant la catégorie puis le produit
- [ ] Colonne `elements_modifiables` dans `plats.csv` (une raclette ne propose rien à changer)
- [ ] `type_proteine` et `est_vegetarien` qui suivent la protéine remplacée (catégorie de `produits.csv`)
- [ ] « Annuler mes modifications » avec confirmation, et « Revenir au menu de base » (régénéré avec la graine)
- [ ] Bouton « Ajouter un produit » quand il manque dans `produits.csv`
- [ ] `supprimer_menu(utilisateur, annee_iso, semaine)` et bouton de suppression dans l'historique
- [ ] Plats à base + garnitures (ex. risotto) : table de garnitures, protéine modifiable par la personne
- [ ] Colonne `peut_cuire_en_autonomie` ou `preparer_a_l'avance`
- [ ] Menu scrollable (à préciser)
- [ ] Rendre l'échange de jours plus moderne
- [ ] Salades d'été et colonne `salade_auto` si certains plats doivent toujours en avoir une
- [ ] Remplacer les valeurs estimées de `plats.csv` par celles de Paprika

### Phase 4: Sauvegarde, historique et favoris
- [x] Sauvegarder les menus comme des copies figées (copier les éléments, ne pas seulement référencer)
- [x] Sauvegarder le menu final, après les échanges de jours
- [x] Page d'historique des menus (année, mois, semaine)
- [x] Cœur sur un menu de l'historique, et page Favoris avec liens vers l'historique
- [x] « Utiliser ce menu pour la semaine actuelle » avec confirmation
- [x] Barre de recherche: « quand ai-je mangé du saumon pour la dernière fois ? »
- [ ] Recettes favorites
- [ ] Planifier les semaines à venir (menu existant chargé, saison de la semaine planifiée, section « À venir »)
- [ ] Explorer: recettes filtrées par végétarien / viande / poisson

### Phase 5: Statistiques et nutrition
- [ ] Aperçu mensuel: statistiques simples (types de protéines, types de féculents, % de légumes), calculées sur ce qui a été réellement mangé (`element_du_jour`)
- [ ] Table `ingredients`, environ 30 lignes, valeurs de la table Ciqual
- [ ] Table de liaison plats / ingrédients avec les grammes
- [ ] Charger les données dans SQLite
- [ ] Requête: calculer les calories et macros d'un plat
- [ ] Statistiques mensuelles sous forme d'agrégations SQL (dont la nutrition)

### Phase 6: Finitions
- [x] Ciqual 2025 téléchargée
- [ ] Remplir l'accueil (Menu, Aperçu mensuel, Explorer... etc.)
- [ ] Profil utilisateur
- [ ] Option pour désactiver les confirmations
- [ ] Mots de passe hachés (bcrypt), à faire avant tout déploiement
- [ ] Renommer les fichiers de données en français (`comptes.csv`, `exemples_plats.csv`)
- [ ] Nettoyer les données de test (semaine 49, utilisateur « admin␣ » avec une espace)
- [ ] Captures d'écran dans le README
- [ ] Déployer l'app (Streamlit Community Cloud)
- [ ] Option de changer la composition du menu. (EX.: 1 viande rouge toutes les deux semaines, pas de poisson, min 3 plats végé...)
- [ ] Plats à base + garnitures (ex. risotto) : table de garnitures par saison et type de protéine, protéine modifiable par la personne

### Phase 7: +++
- [ ] Une fois les recettes avec quantités et ingrédients, ajouter une liste de courses automatique pour le menu de la semaine
- [ ] Différents thèmes selon la saison, avec possibilité de les retirer si ça ralentit les PC ou les téléphones (ex.: neige qui tombe)

## Décisions
- Code, colonnes, notes et documentation en français, identifiants sans accents.
- Un plat complet par ligne, tirage au hasard sous contraintes. Le changement d'un élément (protéine, féculent, légume) se fait ensuite depuis le menu, avec des produits rangés par catégorie.
- Les menus de l'historique ne se modifient pas: réutiliser un menu en fait une copie pour la semaine actuelle.
- Un favori est un lien vers une semaine de l'historique, pas une copie.
- Confirmation seulement pour les actions qui détruisent quelque chose.

## Questions ouvertes
- Garder des recettes complètes comme modèles, avec les composants en dessous pour les stats et les échanges?
- Quand ajouter les sauces comme quatrième rôle?
- Utilisateurs dans un CSV ou dans la base de données?
- Inclure le week-end dans le menu?
- Un favori doit-il garder une copie figée du menu, au lieu d'un lien vers la semaine?

## Idées pour plus tard
- Couche de similarité par ML pour les accords (scikit-learn), comparée aux règles
- Enrichir les données avec une API (TheMealDB, Spoonacular)
- Liste de courses de la semaine
- Proposer des produits à partir de la table des ingrédients (Ciqual)
- Évaluer les suggestions en demandant à des amis de les noter