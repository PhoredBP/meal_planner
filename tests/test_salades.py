import pandas as pd
import pytest

from src.saisons import charger_saisons, filtrer_de_saison
from src.salades import COLONNES_SAISON, charger_salades, salades_de_saison
from src.salades import COLONNES_SAISON, ajouter_salades, charger_salades, salades_de_saison, ajouter_salade_au_jour, retirer_salade_au_jour


def test_vrai_csv_salades_est_valide():
    # Détecte une faute de frappe dans salades.csv (nom absent des tables de saisons)
    salades = charger_salades()
    assert salades["id"].is_unique
    produits = set(salades[COLONNES_SAISON].stack()) - {"aucun"}
    assert produits <= set(charger_saisons().index)


def test_salades_de_saison_ne_plante_pas_pour_chaque_saison():
    for saison in ["printemps", "ete", "automne", "hiver"]:
        salades_de_saison(charger_salades(), saison)


def test_filtre_accepte_d_autres_colonnes():
    table = charger_saisons()
    bon = table.index[table["hiver"] == True][0]  # noqa: E712
    mauvais = table.index[table["hiver"] == False][0]  # noqa: E712
    salades = pd.DataFrame({"produit_principal": [bon, mauvais], "produit_secondaire": ["aucun", "aucun"]})
    resultat = filtrer_de_saison(salades, "hiver", colonnes=COLONNES_SAISON)
    assert list(resultat["produit_principal"]) == [bon]
    
def _menu_test(legumes):
    return pd.DataFrame({
        "nom": [f"p{i}" for i in range(len(legumes))],
        "legume_principal": legumes,
        "legume_secondaire": "aucun",
    })


def _salades_test(n):
    return pd.DataFrame({"nom": [f"s{i}" for i in range(n)]})


def test_salade_seulement_pour_les_plats_sans_legume():
    menu = ajouter_salades(_menu_test(["aucun", "carotte", "aucun"]), _salades_test(3), graine=1)
    assert pd.notna(menu.loc[0, "salade"]) and pd.notna(menu.loc[2, "salade"])
    assert pd.isna(menu.loc[1, "salade"])


def test_pas_de_salade_repetee_si_assez_de_salades():
    menu = ajouter_salades(_menu_test(["aucun"] * 3), _salades_test(3), graine=1)
    assert menu["salade"].is_unique


def test_sans_salade_disponible_la_colonne_reste_vide():
    menu = ajouter_salades(_menu_test(["aucun"]), _salades_test(0))
    assert menu["salade"].isna().all()


def test_meme_graine_memes_salades():
    a = ajouter_salades(_menu_test(["aucun"] * 3), _salades_test(5), graine=7)
    b = ajouter_salades(_menu_test(["aucun"] * 3), _salades_test(5), graine=7)
    assert list(a["salade"]) == list(b["salade"])

def test_ajouter_salade_au_jour_ne_touche_que_ce_jour():
    menu = _menu_test(["aucun"] * 3)
    menu["salade"] = None
    resultat = ajouter_salade_au_jour(menu, 1, _salades_test(3), graine=1)
    assert pd.notna(resultat.loc[1, "salade"])
    assert pd.isna(resultat.loc[0, "salade"]) and pd.isna(resultat.loc[2, "salade"])


def test_ajouter_salade_evite_celles_deja_dans_le_menu():
    menu = _menu_test(["aucun"] * 2)
    menu["salade"] = ["s0", None]
    for graine in range(20):
        resultat = ajouter_salade_au_jour(menu, 1, _salades_test(2), graine=graine)
        assert resultat.loc[1, "salade"] == "s1"


def test_ajouter_salade_sans_salade_disponible_leve_une_erreur():
    menu = _menu_test(["aucun"])
    menu["salade"] = None
    with pytest.raises(ValueError, match="Aucune salade"):
        ajouter_salade_au_jour(menu, 0, _salades_test(0))


def test_retirer_salade_au_jour():
    menu = _menu_test(["aucun"] * 2)
    menu["salade"] = ["s0", "s1"]
    resultat = retirer_salade_au_jour(menu, 0)
    assert pd.isna(resultat.loc[0, "salade"]) and resultat.loc[1, "salade"] == "s1"