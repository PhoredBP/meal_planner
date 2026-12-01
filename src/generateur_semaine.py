import pandas as pd
import random

# %% Chargement des recettes
def charger_recettes():
    return pd.read_csv("data/dish_examples.csv")


# %% Générateur de menu hebdomadaire
def generer_semaine(recettes, nb_jours=5, temps_prep_max=15):
    """Menu de 5 jours : 2 plats de légumineuses, 1 volaille, 2 plats libres
    de types de protéine différents (poisson, viande rouge ou porc). Aucun plat répété.
    Seuls les plats dont la préparation dure au plus temps_prep_max minutes sont retenus."""
    rapides = recettes[recettes["temps_prep_min"] <= temps_prep_max]

    legumineuses = rapides[rapides["type_proteine"] == "legumineuse"]
    volailles = rapides[rapides["type_proteine"] == "volaille"]

    if len(legumineuses) < 2 or len(volailles) < 1:
        raise ValueError("Pas assez de plats rapides pour respecter les quotas du menu.")

    # Types libres qui ont au moins un plat rapide disponible
    types_libres = [
        type_proteine
        for type_proteine in ["poisson", "viande_rouge", "porc"]
        if (rapides["type_proteine"] == type_proteine).any()
    ]
    if len(types_libres) < 2:
        raise ValueError("Il faut au moins 2 types de protéine différents parmi poisson, viande rouge et porc.")

    # On tire 2 types différents, puis 1 plat dans chaque type
    deux_types = random.sample(types_libres, 2)
    plats_libres = [
        rapides[rapides["type_proteine"] == type_proteine].sample(1)
        for type_proteine in deux_types
    ]

    menu = pd.concat([legumineuses.sample(2), volailles.sample(1), *plats_libres])
    # On mélange l'ordre des jours, sinon les légumineuses seraient toujours lundi et mardi
    return menu.sample(frac=1).reset_index(drop=True)