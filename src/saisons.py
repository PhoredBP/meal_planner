import datetime
import pandas as pd

# Nom interne -> (icône, nom affiché)
AFFICHAGE_SAISON = {
    "printemps": ("🌳", "Printemps"),
    "ete": ("☀️", "Été"),
    "automne": ("🍁", "Automne"),
    "hiver": ("❄️", "Hiver"),
}

# %% Saison d'une date
def saison_du_jour(date=None):
    """Saison d'une date (aujourd'hui par défaut), avec des dates fixes :
    printemps le 21/03, été le 21/06, automne le 22/09, hiver le 21/12."""
    if date is None:
        date = datetime.date.today()
    mois_jour = (date.month, date.day)
    if mois_jour >= (12, 21) or mois_jour < (3, 21):
        return "hiver"
    if mois_jour < (6, 21):
        return "printemps"
    if mois_jour < (9, 22):
        return "ete"
    return "automne"

# %% Saisons des légumes et des fruits
def charger_saisons():
    legumes = pd.read_csv("data/legumes_saison.csv").rename(columns={"legume": "produit"})
    fruits = pd.read_csv("data/fruits_saison.csv").rename(columns={"fruit": "produit"})
    return pd.concat([legumes, fruits]).set_index("produit")

# %% Plats de saison
def filtrer_de_saison(recettes, saison, colonnes=("legume_principal", "legume_secondaire")):
    """Garde les lignes dont tous les produits des `colonnes` sont de saison.
    Par défaut, ce sont les légumes d'un plat. Un 'aucun' est de saison toute l'année."""
    table = charger_saisons()
    if saison not in table.columns:
        raise ValueError(f"Saison inconnue : {saison}")

    colonnes = list(colonnes)

    # stack() ignore les cellules vides ; on signale les noms absents des tables de saisons
    produits = set(recettes[colonnes].stack()) - {"aucun"}
    inconnus = produits - set(table.index)
    if inconnus:
        raise ValueError(f"Produits absents des tables de saisons : {sorted(inconnus)}")

    def est_de_saison(ligne):
        return all(table.loc[produit, saison] for produit in ligne.dropna() if produit != "aucun")

    return recettes[recettes[colonnes].apply(est_de_saison, axis=1)]