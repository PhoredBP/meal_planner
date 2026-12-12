import datetime

import pandas as pd

from src.modification_menu import element_du_jour
from src.produits import CHEMIN_PRODUITS, charger_produits
from src.sauvegarde_menus import CHEMIN_MENUS, charger_menu, lister_menus

# Types de produits de produits.csv qui correspondent à chaque élément du menu
TYPES_PRODUITS = {
    "proteine": ["proteine"],
    "feculent": ["feculent"],
    "legume_principal": ["legume", "fruit"],
    "legume_secondaire": ["legume", "fruit"],
}


# %% Semaines d'un mois : rangées selon leur jeudi, sans les semaines futures
def semaines_du_mois(utilisateur, annee, mois, chemin=CHEMIN_MENUS, aujourdhui=None):
    aujourdhui = aujourdhui or datetime.date.today()
    semaines = []
    for ligne in lister_menus(utilisateur, chemin).itertuples():
        annee_iso, semaine = int(ligne.annee_iso), int(ligne.semaine)
        jeudi = datetime.date.fromisocalendar(annee_iso, semaine, 4)
        lundi = datetime.date.fromisocalendar(annee_iso, semaine, 1)
        if (jeudi.year, jeudi.month) == (annee, mois) and lundi <= aujourdhui:
            semaines.append((annee_iso, semaine))
    return semaines


# %% Produit -> catégorie, pour un élément du menu
def _categories(produits, element):
    garde = produits[produits["element"].isin(TYPES_PRODUITS[element])]
    return dict(zip(garde["produit"], garde["categorie"]))


# %% Un élément est « vide » s'il manque ou vaut "aucun"
def _est_vide(valeur):
    return pd.isna(valeur) or valeur == "aucun"


# %% Compter les jours par catégorie (produit inconnu = "autre")
def _compter(valeurs, categories):
    comptes = {}
    for valeur in valeurs:
        if _est_vide(valeur):
            continue
        categorie = categories.get(valeur, "autre")
        comptes[categorie] = comptes.get(categorie, 0) + 1
    return pd.Series(comptes, dtype=int).sort_values(ascending=False)


# %% Statistiques d'un mois, sur ce qui a été réellement mangé
def statistiques_du_mois(utilisateur, annee, mois, chemin_menus=CHEMIN_MENUS,
                         chemin_produits=CHEMIN_PRODUITS, aujourdhui=None):
    produits = charger_produits(chemin_produits)
    semaines = semaines_du_mois(utilisateur, annee, mois, chemin_menus, aujourdhui)

    valeurs = {element: [] for element in TYPES_PRODUITS}
    nb_jours = 0
    jours_avec_legume = 0
    for annee_iso, semaine in semaines:
        menu = charger_menu(utilisateur, annee_iso, semaine, chemin_menus)
        for _, jour in menu.iterrows():
            nb_jours += 1
            for element in valeurs:
                valeurs[element].append(element_du_jour(jour, element))
            legumes_du_jour = [valeurs["legume_principal"][-1], valeurs["legume_secondaire"][-1]]
            if not all(_est_vide(v) for v in legumes_du_jour):
                jours_avec_legume += 1

    categories_legumes = _categories(produits, "legume_principal")
    return {
        "nb_semaines": len(semaines),
        "nb_jours": nb_jours,
        "proteines": _compter(valeurs["proteine"], _categories(produits, "proteine")),
        "feculents": _compter(valeurs["feculent"], _categories(produits, "feculent")),
        # Principal et secondaire comptés ensemble
        "legumes": _compter(valeurs["legume_principal"] + valeurs["legume_secondaire"], categories_legumes),
        "pct_jours_avec_legume": 100 * jours_avec_legume / nb_jours if nb_jours else 0.0,
    }