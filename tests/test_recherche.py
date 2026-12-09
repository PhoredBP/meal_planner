import datetime

import pandas as pd

from src.recherche import derniere_fois
from src.sauvegarde_menus import sauvegarder_menu

AUJOURDHUI = datetime.date(2026, 12, 8)  # semaine 50


def _preparer(tmp_path):
    chemin = tmp_path / "menus.csv"
    menu = pd.DataFrame([{"nom": "Pavé de saumon", "proteine_principale": "saumon",
                          "est_vegetarien": False, "salade": None}])
    for semaine in (48, 49, 51):
        sauvegarder_menu("ana", 2026, semaine, menu, chemin)
    return chemin


def test_plus_recent_en_premier_sans_le_futur(tmp_path):
    resultats = derniere_fois("ana", "saumon", _preparer(tmp_path), AUJOURDHUI)
    assert [r["semaine"] for r in resultats] == [49, 48]
    assert resultats[0]["il_y_a"] == 1


def test_sans_accents_ni_majuscules(tmp_path):
    assert len(derniere_fois("ana", "PAVE", _preparer(tmp_path), AUJOURDHUI)) == 2


def test_aucun_resultat(tmp_path):
    chemin = _preparer(tmp_path)
    assert derniere_fois("ana", "tofu", chemin, AUJOURDHUI) == []
    assert derniere_fois("ana", "vegetarien", chemin, AUJOURDHUI) == []
    assert derniere_fois("ana", "  ", chemin, AUJOURDHUI) == []