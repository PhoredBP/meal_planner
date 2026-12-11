import pandas as pd

from src.produits import categories, charger_produits, produits_de_categorie


def test_categories_et_produits():
    assert "pates" in categories("feculent")
    assert {"echine", "chorizo"} <= set(produits_de_categorie("proteine", "porc"))


def test_legume_et_fruit_ensemble():
    # Le légume secondaire peut être un fruit (mangue)
    assert "mangue" in produits_de_categorie(["legume", "fruit"], "exotiques")


def test_pas_de_doublon():
    produits = charger_produits()
    assert not produits.duplicated(["element", "produit"]).any()


def test_legumes_et_fruits_existent_dans_les_tables_de_saison():
    # Un nom absent des tables serait refusé par le filtre de saison
    produits = charger_produits()
    legumes = set(pd.read_csv("data/legumes_saison.csv")["legume"])
    fruits = set(pd.read_csv("data/fruits_saison.csv")["fruit"])
    assert set(produits.loc[produits["element"] == "legume", "produit"]) - {"aucun"} <= legumes
    assert set(produits.loc[produits["element"] == "fruit", "produit"]) <= fruits


def test_les_plats_utilisent_des_produits_connus():
    plats = pd.read_csv("data/plats.csv")
    produits = charger_produits()

    def connus(*elements):
        return set(produits.loc[produits["element"].isin(elements), "produit"])

    assert set(plats["feculent_principal"].dropna()) <= connus("feculent")
    assert set(plats["proteine_principale"].dropna()) <= connus("proteine")
    for colonne in ["legume_principal", "legume_secondaire"]:
        valeurs = set(plats[colonne].dropna()) - {"aucun"}
        assert valeurs <= connus("legume", "fruit")