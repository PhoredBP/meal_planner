import datetime

import pandas as pd

from src.sauvegarde_menus import sauvegarder_menu
from src.statistiques import statistiques_du_mois

AUJOURDHUI = datetime.date(2026, 12, 12)  # semaine 50

PRODUITS = """element,categorie,produit
proteine,poisson,saumon
proteine,volaille,poulet
feculent,pates,spaghetti
feculent,riz,riz
legume,racines,carotte
"""


def _menu(proteines, feculents, **colonnes):
    return pd.DataFrame({
        "nom": ["Plat A", "Plat B"],
        "proteine_principale": proteines,
        "feculent_principal": feculents,
        "legume_principal": ["carotte", "aucun"],
        "legume_secondaire": ["aucun", "aucun"],
        **colonnes,
    })


def _preparer(tmp_path):
    chemin_produits = tmp_path / "produits.csv"
    chemin_produits.write_text(PRODUITS, encoding="utf-8")
    return tmp_path / "menus.csv", chemin_produits


def test_compte_par_categorie_sans_futur_ni_autre_mois(tmp_path):
    chemin, produits = _preparer(tmp_path)
    sauvegarder_menu("ana", 2026, 49, _menu(["saumon", "poulet"], ["spaghetti", "riz"]), chemin)
    sauvegarder_menu("ana", 2026, 50, _menu(["saumon", "saumon"], ["spaghetti", "spaghetti"]), chemin)
    sauvegarder_menu("ana", 2026, 48, _menu(["poulet", "poulet"], ["riz", "riz"]), chemin)  # novembre
    sauvegarder_menu("ana", 2026, 51, _menu(["poulet", "poulet"], ["riz", "riz"]), chemin)  # futur

    decembre = statistiques_du_mois("ana", 2026, 12, chemin, produits, AUJOURDHUI)
    assert (decembre["nb_semaines"], decembre["nb_jours"]) == (2, 4)
    assert decembre["proteines"].to_dict() == {"poisson": 3, "volaille": 1}
    assert decembre["feculents"].to_dict() == {"pates": 3, "riz": 1}
    assert decembre["legumes"].to_dict() == {"racines": 2}
    assert decembre["pct_jours_avec_legume"] == 50.0

    novembre = statistiques_du_mois("ana", 2026, 11, chemin, produits, AUJOURDHUI)
    assert novembre["nb_semaines"] == 1


def test_le_remplacement_compte_a_la_place_de_l_original(tmp_path):
    chemin, produits = _preparer(tmp_path)
    menu = _menu(["poulet", "poulet"], ["riz", "riz"], proteine_choisie=[None, "saumon"])
    sauvegarder_menu("ana", 2026, 49, menu, chemin)
    stats = statistiques_du_mois("ana", 2026, 12, chemin, produits, AUJOURDHUI)
    assert stats["proteines"].to_dict() == {"volaille": 1, "poisson": 1}


def test_produit_inconnu_va_dans_autre(tmp_path):
    chemin, produits = _preparer(tmp_path)
    sauvegarder_menu("ana", 2026, 49, _menu(["tempeh", "poulet"], ["riz", "riz"]), chemin)
    stats = statistiques_du_mois("ana", 2026, 12, chemin, produits, AUJOURDHUI)
    assert stats["proteines"].to_dict() == {"autre": 1, "volaille": 1}


def test_mois_sans_menu(tmp_path):
    chemin, produits = _preparer(tmp_path)
    stats = statistiques_du_mois("ana", 2026, 12, chemin, produits, AUJOURDHUI)
    assert stats["nb_jours"] == 0
    assert stats["pct_jours_avec_legume"] == 0.0
    assert stats["proteines"].empty