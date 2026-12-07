import datetime

import pandas as pd
import pytest

from src.saisons import charger_saisons, filtrer_de_saison, saison_du_jour


# %% saison_du_jour : les dates frontières
# Chaque tuple = (date testée, saison attendue). Le jour d'avant et le jour même
# de chaque changement de saison sont les cas où un "<" écrit à la place d'un "<=" se verrait.
@pytest.mark.parametrize(
    "date, attendue",
    [
        (datetime.date(2026, 3, 20), "hiver"),
        (datetime.date(2026, 3, 21), "printemps"),
        (datetime.date(2026, 6, 20), "printemps"),
        (datetime.date(2026, 6, 21), "ete"),
        (datetime.date(2026, 9, 21), "ete"),
        (datetime.date(2026, 9, 22), "automne"),
        (datetime.date(2026, 12, 20), "automne"),
        (datetime.date(2026, 12, 21), "hiver"),
        (datetime.date(2026, 1, 15), "hiver"),  # début d'année : la saison "hiver" traverse le 1er janvier
    ],
)
def test_saison_du_jour_dates_frontieres(date, attendue):
    assert saison_du_jour(date) == attendue


# %% filtrer_de_saison
def _faire_recettes(*couples):
    """Petit DataFrame de test : chaque couple = (legume_principal, legume_secondaire)."""
    return pd.DataFrame(
        {
            "nom": [f"plat_{i}" for i in range(len(couples))],
            "legume_principal": [c[0] for c in couples],
            "legume_secondaire": [c[1] for c in couples],
        }
    )


def _legume_de_saison(saison, de_saison=True):
    """Prend un produit de la vraie table qui est (ou n'est pas) de saison.
    On lit la table au lieu d'écrire 'tomate' en dur : si tu corriges une valeur
    dans le CSV, le test ne casse pas pour une mauvaise raison."""
    table = charger_saisons()
    return table.index[table[saison] == de_saison][0]


@pytest.mark.parametrize("saison", ["printemps", "ete", "automne", "hiver"])
def test_plat_sans_legume_garde_toute_annee(saison):
    recettes = _faire_recettes(("aucun", "aucun"))
    assert len(filtrer_de_saison(recettes, saison)) == 1


def test_plat_de_saison_est_garde():
    produit = _legume_de_saison("ete", de_saison=True)
    recettes = _faire_recettes((produit, "aucun"))
    assert len(filtrer_de_saison(recettes, "ete")) == 1


def test_plat_hors_saison_est_exclu():
    produit = _legume_de_saison("hiver", de_saison=False)
    recettes = _faire_recettes((produit, "aucun"))
    assert len(filtrer_de_saison(recettes, "hiver")) == 0


def test_un_seul_legume_hors_saison_suffit_a_exclure_le_plat():
    # Règle : TOUS les légumes doivent être de saison
    bon = _legume_de_saison("hiver", de_saison=True)
    mauvais = _legume_de_saison("hiver", de_saison=False)
    recettes = _faire_recettes((bon, mauvais))
    assert len(filtrer_de_saison(recettes, "hiver")) == 0


def test_saison_inconnue_leve_une_erreur():
    recettes = _faire_recettes(("aucun", "aucun"))
    with pytest.raises(ValueError, match="Saison inconnue"):
        filtrer_de_saison(recettes, "mousson")


def test_produit_absent_des_tables_leve_une_erreur():
    recettes = _faire_recettes(("legume_qui_nexiste_pas", "aucun"))
    with pytest.raises(ValueError, match="absents des tables"):
        filtrer_de_saison(recettes, "ete")