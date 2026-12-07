import numpy as np
import pandas as pd
from src.saisons import filtrer_de_saison

# Types de protéine acceptés dans le CSV (le porc est classé en viande_rouge)
TYPES_PROTEINE = {"poisson", "crustace", "volaille", "viande_rouge", "oeuf", "legumineuse", "fromage"}


# %% Chargement des recettes
def charger_recettes():
    return pd.read_csv("data/plats.csv")


# %% Générateur de menu hebdomadaire
def generer_semaine(recettes, nb_jours=5, temps_prep_max=15, saison=None, graine=None):
    """Menu de 5 jours : 2 plats végétariens, 1 volaille, 1 poisson ou crustacé et
    1 viande rouge (le porc est classé en viande rouge). Aucun plat répété.
    Seuls les plats dont la préparation dure au plus temps_prep_max minutes sont retenus.
    Graine : entier qui rend le tirage reproductible (même graine = même menu). None = tirage aléatoire"""

    rng = np.random.default_rng(graine)

    # Une cellule vide donnerait une erreur peu claire : on la signale avec le nom du plat
    vides = recettes[recettes["type_proteine"].isna()]
    if not vides.empty:
        raise ValueError(f"type_proteine vide pour : {list(vides['nom'])}")
    
    # Une faute dans type_proteine ferait disparaître un plat sans erreur : on la détecte
    inconnus = set(recettes["type_proteine"]) - TYPES_PROTEINE
    if inconnus:
        raise ValueError(f"Types de protéine inconnus dans le CSV : {sorted(inconnus)}")
    
    # Si une saison est donnée, on ne garde que les plats dont les légumes sont de saison
    if saison is not None:
        recettes = filtrer_de_saison(recettes, saison)
    rapides = recettes[recettes["temps_prep_min"] <= temps_prep_max]

    vegetariens = rapides[rapides["type_proteine"].isin(["legumineuse","oeuf","fromage"])]
    volailles = rapides[rapides["type_proteine"] == "volaille"]
    mer = rapides[rapides["type_proteine"].isin(["poisson", "crustace"])]
    viandes_rouges = rapides[rapides["type_proteine"] == "viande_rouge"]

    if len(vegetariens) < 2:
        raise ValueError("Il faut au moins 2 plats végétariens rapides (légumineuse, oeuf ou fromage).")
    if len(volailles) < 1:
        raise ValueError("Il faut au moins 1 plat de volaille rapide.")
    if len(mer) < 1:
        raise ValueError("Il faut au moins 1 plat de poisson ou crustacé rapide.")
    if len(viandes_rouges) < 1:
        raise ValueError("Il faut au moins 1 plat de viande rouge rapide.")

    menu = pd.concat([
        vegetariens.sample(2, random_state=rng),
        volailles.sample(1, random_state=rng),
        mer.sample(1, random_state=rng),
        viandes_rouges.sample(1, random_state=rng),
    ])
    # On mélange l'ordre des jours, sinon les légumineuses seraient toujours lundi et mardi
    return menu.sample(frac=1, random_state=rng).reset_index(drop=True)