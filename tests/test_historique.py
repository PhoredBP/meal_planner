import datetime

import pandas as pd
import pytest

from src.historique import dates_de_la_semaine, grouper_par_annee_et_mois, mois_de_la_semaine


@pytest.mark.parametrize(
    "annee, semaine, attendu",
    [
        (2026, 50, 12),
        (2026, 1, 1),   # commence le 29/12/2025, mais son jeudi est le 01/01/2026
        (2026, 14, 4),  # lundi 30/03, jeudi 02/04 : la semaine va en avril
        (2026, 53, 12), # 28/12 au 03/01 : son jeudi est le 31/12
    ],
)
def test_mois_de_la_semaine_suit_le_jeudi(annee, semaine, attendu):
    assert mois_de_la_semaine(annee, semaine) == attendu


def test_dates_de_la_semaine():
    assert dates_de_la_semaine(2026, 50) == (datetime.date(2026, 12, 7), datetime.date(2026, 12, 11))


def test_grouper_par_annee_et_mois():
    liste = pd.DataFrame({"annee_iso": [2025, 2026, 2026, 2026], "semaine": [52, 14, 49, 50]})
    groupes = grouper_par_annee_et_mois(liste)
    assert groupes == {2026: {12: [50, 49], 4: [14]}, 2025: {12: [52]}}
    assert list(groupes) == [2026, 2025]        # années : la plus récente d'abord
    assert list(groupes[2026]) == [12, 4]       # mois : le plus récent d'abord


def test_grouper_liste_vide():
    assert grouper_par_annee_et_mois(pd.DataFrame(columns=["annee_iso", "semaine"])) == {}