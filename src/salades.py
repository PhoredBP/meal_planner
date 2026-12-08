import numpy as np
import pandas as pd

from src.saisons import filtrer_de_saison

# Seuls ces deux produits décident de la saison ; les garnitures ne sont pas vérifiées
COLONNES_SAISON = ["produit_principal", "produit_secondaire"]


# %% Chargement
def charger_salades():
    return pd.read_csv("data/salades.csv")


# %% Salades de saison
def salades_de_saison(salades, saison):
    return filtrer_de_saison(salades, saison, colonnes=COLONNES_SAISON)

# %% Salade automatique pour les plats sans légume
def ajouter_salades(menu, salades, graine=None):
    """Ajoute la colonne 'salade' : un nom de salade pour chaque plat dont les deux
    légumes valent 'aucun', vide sinon. Pas de répétition tant qu'il y a assez de salades.
    Si aucune salade n'est disponible (saison), la colonne reste vide.
    
    Non utilisée par la page pour l'instant (salades manuelles) : gardée pour une
    future colonne salade_auto dans plats.csv."""
    rng = np.random.default_rng(graine)
    menu = menu.copy()
    menu["salade"] = None
    if salades.empty:
        return menu

    sans_legume = (
        (menu["legume_principal"].fillna("aucun") == "aucun")
        & (menu["legume_secondaire"].fillna("aucun") == "aucun")
    )
    noms = list(salades["nom"])
    ordre = rng.permutation(len(noms))
    for k, position in enumerate(menu.index[sans_legume]):
        menu.loc[position, "salade"] = noms[ordre[k % len(noms)]]
    return menu

# %% Salade choisie à la main pour un jour
def ajouter_salade_au_jour(menu, position, salades, graine=None):
    """Met une salade de saison au jour `position` (0 = lundi).
    Évite celles déjà dans le menu tant qu'il en reste. Rappeler la fonction change la salade."""
    if salades.empty:
        raise ValueError("Aucune salade de saison disponible.")
    menu = menu.copy()
    deja = set(menu["salade"].dropna())
    candidates = [nom for nom in salades["nom"] if nom not in deja]
    if not candidates:
        candidates = list(salades["nom"])
    rng = np.random.default_rng(graine)
    menu.loc[menu.index[position], "salade"] = candidates[rng.integers(len(candidates))]
    return menu


def retirer_salade_au_jour(menu, position):
    menu = menu.copy()
    menu.loc[menu.index[position], "salade"] = None
    return menu