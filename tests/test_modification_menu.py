import pandas as pd
import pytest

from src.modification_menu import changer_element, element_du_jour, retablir_element


def _menu():
    return pd.DataFrame({"nom": ["Carbonara", "Curry"],
                         "feculent_principal": ["pates", "riz"]})


def test_changer_garde_l_original_et_nettoie_la_saisie():
    menu = _menu()
    nouveau = changer_element(menu, 0, "feculent", "  Orge   Perlé ")
    assert nouveau.loc[0, "feculent_choisi"] == "orge perlé"
    assert nouveau.loc[0, "feculent_principal"] == "pates"
    assert "feculent_choisi" not in menu.columns  # le menu d'origine n'a pas bougé


def test_element_du_jour_prend_le_remplacement_sinon_l_original():
    nouveau = changer_element(_menu(), 0, "feculent", "spaghetti")
    assert element_du_jour(nouveau.iloc[0], "feculent") == "spaghetti"
    assert element_du_jour(nouveau.iloc[1], "feculent") == "riz"  # jour non modifié
    assert element_du_jour(_menu().iloc[0], "feculent") == "pates"  # colonne absente


def test_retablir_revient_a_l_original():
    nouveau = changer_element(_menu(), 0, "feculent", "spaghetti")
    retabli = retablir_element(nouveau, 0, "feculent")
    assert element_du_jour(retabli.iloc[0], "feculent") == "pates"


def test_erreurs():
    with pytest.raises(ValueError):
        changer_element(_menu(), 0, "feculent", "   ")
    with pytest.raises(ValueError):
        changer_element(_menu(), 5, "feculent", "riz")
    with pytest.raises(ValueError):
        changer_element(_menu(), 0, "dessert", "riz")

       
@pytest.mark.parametrize("element, origine, valeur", [
    ("proteine", "proteine_principale", "poulet"),
    ("feculent", "feculent_principal", "riz"),
    ("legume_principal", "legume_principal", "courgette"),
    ("legume_secondaire", "legume_secondaire", "poivron"),
])
def test_tous_les_elements_modifiables(element, origine, valeur):
    menu = pd.DataFrame({"nom": ["Plat"], origine: ["x"]})
    nouveau = changer_element(menu, 0, element, valeur)
    assert element_du_jour(nouveau.iloc[0], element) == valeur
    assert nouveau.loc[0, origine] == "x"  # l'original est conservé