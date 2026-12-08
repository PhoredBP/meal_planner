from datetime import datetime

from src.favoris import ajouter_favori, est_favori, lister_favoris, retirer_favori


def test_ajouter_puis_retirer(tmp_path):
    chemin = tmp_path / "favoris.csv"
    assert not est_favori("ana", 2026, 50, chemin)
    ajouter_favori("ana", 2026, 50, chemin)
    assert est_favori("ana", 2026, 50, chemin)
    retirer_favori("ana", 2026, 50, chemin)
    assert not est_favori("ana", 2026, 50, chemin)


def test_annee_et_utilisateur_distincts(tmp_path):
    chemin = tmp_path / "favoris.csv"
    ajouter_favori("ana", 2026, 50, chemin)
    assert not est_favori("ana", 2025, 50, chemin)
    assert not est_favori("bob", 2026, 50, chemin)


def test_pas_de_doublon_et_tri_par_date_ajout(tmp_path):
    chemin = tmp_path / "favoris.csv"
    ajouter_favori("ana", 2026, 50, chemin, datetime(2026, 12, 1))
    ajouter_favori("ana", 2026, 49, chemin, datetime(2026, 12, 5))
    ajouter_favori("ana", 2026, 50, chemin, datetime(2026, 12, 8))
    assert lister_favoris("ana", chemin)["semaine"].tolist() == [49, 50]