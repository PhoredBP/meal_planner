import pandas as pd


# %% Chargement des recettes
def charger_recettes():
    return pd.read_csv("data/dish_examples.csv")


# %% Générateur de menu hebdomadaire
def generer_semaine(recettes, nb_jours=5, essais_max=1000):
    """Tire des semaines au hasard jusqu'à en trouver une qui respecte les règles."""
    for _ in range(essais_max):
        semaine = recettes.sample(nb_jours)
        types = semaine["type_proteine"].tolist()
        pas_de_repetition = all(a != b for a, b in zip(types, types[1:]))
        assez_de_poisson = types.count("poisson") >= 2
        a_vegetarien = semaine["est_vegetarien"].any()
        if pas_de_repetition and assez_de_poisson and a_vegetarien:
            return semaine.reset_index(drop=True)
    raise ValueError("Aucune semaine valide trouvée: assouplir les règles ou ajouter des recettes")