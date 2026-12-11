import pandas as pd

CHEMIN_PRODUITS = "data/produits.csv"


# %% Lecture de la table des produits (element, categorie, produit)
def charger_produits(chemin=CHEMIN_PRODUITS):
    return pd.read_csv(chemin)


# %% Éléments : un nom ("feculent") ou plusieurs (["legume", "fruit"])
def _en_liste(elements):
    return [elements] if isinstance(elements, str) else list(elements)


# %% Catégories proposées pour un ou plusieurs éléments
def categories(elements, chemin=CHEMIN_PRODUITS):
    produits = charger_produits(chemin)
    garde = produits[produits["element"].isin(_en_liste(elements))]
    return sorted(garde["categorie"].unique(), key=lambda c: (c == "aucun", c))

# %% Produits d'une catégorie
def produits_de_categorie(elements, categorie, chemin=CHEMIN_PRODUITS):
    produits = charger_produits(chemin)
    garde = produits[
        produits["element"].isin(_en_liste(elements)) & (produits["categorie"] == categorie)
    ]
    return sorted(garde["produit"].unique())